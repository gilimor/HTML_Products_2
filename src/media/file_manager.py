#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
File Manager Module
===================

Manage media files and file operations.
"""

import os
import shutil
import hashlib
from pathlib import Path
from typing import Dict, List, Optional, Any, Tuple
from datetime import datetime
from core.config import ConfigManager
from utils.logger import Logger
from utils.helpers import Helpers


class FileManager:
    """Manage media files and file operations"""
    
    def __init__(self, config_manager: Optional[ConfigManager] = None):
        self.config = config_manager or ConfigManager()
        self.logger = Logger.get_logger(__name__)
        self.helpers = Helpers()
        
        # Set up paths
        self.base_dir = Path(self.config.get('media.base_dir', '.'))
        self.media_dir = self.base_dir / "dist" / "media"
        self.images_dir = self.media_dir / "images"
        self.videos_dir = self.media_dir / "videos"
        self.documents_dir = self.media_dir / "documents"
        self.temp_dir = self.media_dir / "temp"
        
        # Ensure directories exist
        self.media_dir.mkdir(parents=True, exist_ok=True)
        self.images_dir.mkdir(parents=True, exist_ok=True)
        self.videos_dir.mkdir(parents=True, exist_ok=True)
        self.documents_dir.mkdir(parents=True, exist_ok=True)
        self.temp_dir.mkdir(parents=True, exist_ok=True)
        
        # Configuration
        self.max_file_size = self.config.get('media.max_file_size', 52428800)  # 50MB
        self.allowed_formats = self.config.get('media.allowed_formats', ['jpg', 'jpeg', 'png', 'gif', 'mp4', 'webm'])
    
    def upload_file(self, file_path: str, category: str = 'images', 
                   custom_name: Optional[str] = None) -> Tuple[bool, str, Dict[str, Any]]:
        """
        Upload a file to the media directory
        
        Args:
            file_path: Path to the file to upload
            category: File category (images, videos, documents)
            custom_name: Custom name for the file
            
        Returns:
            Tuple of (success, message, file_info)
        """
        try:
            source_path = Path(file_path)
            if not source_path.exists():
                return False, "File not found", {}
            
            # Check file size
            file_size = source_path.stat().st_size
            if file_size > self.max_file_size:
                return False, f"File too large. Maximum size: {self.helpers.format_file_size(self.max_file_size)}", {}
            
            # Check file format
            file_extension = self.helpers.get_file_extension(source_path)
            if file_extension not in self.allowed_formats:
                return False, f"File format not allowed. Allowed formats: {', '.join(self.allowed_formats)}", {}
            
            # Determine destination directory
            if category == 'images':
                dest_dir = self.images_dir
            elif category == 'videos':
                dest_dir = self.videos_dir
            elif category == 'documents':
                dest_dir = self.documents_dir
            else:
                dest_dir = self.media_dir
            
            # Generate filename
            if custom_name:
                filename = self.helpers.clean_filename(custom_name)
                if not filename.endswith(f'.{file_extension}'):
                    filename += f'.{file_extension}'
            else:
                timestamp = int(datetime.now().timestamp())
                filename = f"{timestamp}_{source_path.name}"
            
            dest_path = dest_dir / filename
            
            # Handle duplicate filenames
            counter = 1
            original_dest_path = dest_path
            while dest_path.exists():
                name_parts = original_dest_path.stem, counter, original_dest_path.suffix
                dest_path = dest_dir / f"{name_parts[0]}_{name_parts[1]}{name_parts[2]}"
                counter += 1
            
            # Copy file
            shutil.copy2(source_path, dest_path)
            
            # Generate file info
            file_info = {
                'original_name': source_path.name,
                'filename': dest_path.name,
                'file_path': str(dest_path.relative_to(self.base_dir)),
                'file_size': file_size,
                'file_type': file_extension,
                'category': category,
                'uploaded_at': datetime.now().isoformat(),
                'file_hash': self.helpers.get_file_hash(dest_path)
            }
            
            self.logger.info(f"Uploaded file: {source_path.name} -> {dest_path}")
            return True, "File uploaded successfully", file_info
            
        except Exception as e:
            self.logger.error(f"Failed to upload file {file_path}: {e}")
            return False, f"Upload failed: {str(e)}", {}
    
    def delete_file(self, file_path: str) -> Tuple[bool, str]:
        """
        Delete a file from the media directory
        
        Args:
            file_path: Path to the file to delete
            
        Returns:
            Tuple of (success, message)
        """
        try:
            full_path = self.base_dir / file_path
            if not full_path.exists():
                return False, "File not found"
            
            # Check if file is in media directory
            if not str(full_path).startswith(str(self.media_dir)):
                return False, "File is not in media directory"
            
            full_path.unlink()
            self.logger.info(f"Deleted file: {file_path}")
            return True, "File deleted successfully"
            
        except Exception as e:
            self.logger.error(f"Failed to delete file {file_path}: {e}")
            return False, f"Delete failed: {str(e)}"
    
    def get_file_info(self, file_path: str) -> Optional[Dict[str, Any]]:
        """
        Get information about a file
        
        Args:
            file_path: Path to the file
            
        Returns:
            File information dictionary or None if not found
        """
        try:
            full_path = self.base_dir / file_path
            if not full_path.exists():
                return None
            
            stat = full_path.stat()
            return {
                'filename': full_path.name,
                'file_path': str(full_path.relative_to(self.base_dir)),
                'file_size': stat.st_size,
                'file_type': self.helpers.get_file_extension(full_path),
                'created_at': datetime.fromtimestamp(stat.st_ctime).isoformat(),
                'modified_at': datetime.fromtimestamp(stat.st_mtime).isoformat(),
                'file_hash': self.helpers.get_file_hash(full_path)
            }
            
        except Exception as e:
            self.logger.error(f"Failed to get file info for {file_path}: {e}")
            return None
    
    def list_files(self, category: Optional[str] = None, 
                   file_type: Optional[str] = None) -> List[Dict[str, Any]]:
        """
        List files in the media directory
        
        Args:
            category: Filter by category (images, videos, documents)
            file_type: Filter by file type
            
        Returns:
            List of file information dictionaries
        """
        files = []
        
        try:
            # Determine search directory
            if category:
                if category == 'images':
                    search_dir = self.images_dir
                elif category == 'videos':
                    search_dir = self.videos_dir
                elif category == 'documents':
                    search_dir = self.documents_dir
                else:
                    search_dir = self.media_dir
            else:
                search_dir = self.media_dir
            
            # Search for files
            for file_path in search_dir.rglob('*'):
                if file_path.is_file():
                    file_info = self.get_file_info(str(file_path.relative_to(self.base_dir)))
                    if file_info:
                        # Apply file type filter
                        if file_type and file_info['file_type'] != file_type:
                            continue
                        files.append(file_info)
            
            # Sort by modification time (newest first)
            files.sort(key=lambda x: x['modified_at'], reverse=True)
            
        except Exception as e:
            self.logger.error(f"Failed to list files: {e}")
        
        return files
    
    def search_files(self, query: str) -> List[Dict[str, Any]]:
        """
        Search for files by name
        
        Args:
            query: Search query
            
        Returns:
            List of matching file information dictionaries
        """
        files = []
        query_lower = query.lower()
        
        try:
            for file_path in self.media_dir.rglob('*'):
                if file_path.is_file() and query_lower in file_path.name.lower():
                    file_info = self.get_file_info(str(file_path.relative_to(self.base_dir)))
                    if file_info:
                        files.append(file_info)
            
            # Sort by modification time (newest first)
            files.sort(key=lambda x: x['modified_at'], reverse=True)
            
        except Exception as e:
            self.logger.error(f"Failed to search files: {e}")
        
        return files
    
    def get_file_stats(self) -> Dict[str, Any]:
        """
        Get file statistics
        
        Returns:
            Dictionary with file statistics
        """
        stats = {
            'total_files': 0,
            'total_size': 0,
            'by_category': {
                'images': {'count': 0, 'size': 0},
                'videos': {'count': 0, 'size': 0},
                'documents': {'count': 0, 'size': 0},
                'other': {'count': 0, 'size': 0}
            },
            'by_type': {},
            'largest_file': None,
            'newest_file': None
        }
        
        try:
            all_files = self.list_files()
            stats['total_files'] = len(all_files)
            
            if all_files:
                # Calculate total size
                stats['total_size'] = sum(file['file_size'] for file in all_files)
                
                # Find largest file
                largest_file = max(all_files, key=lambda x: x['file_size'])
                stats['largest_file'] = {
                    'filename': largest_file['filename'],
                    'size': largest_file['file_size'],
                    'size_formatted': self.helpers.format_file_size(largest_file['file_size'])
                }
                
                # Find newest file
                newest_file = max(all_files, key=lambda x: x['modified_at'])
                stats['newest_file'] = {
                    'filename': newest_file['filename'],
                    'modified_at': newest_file['modified_at']
                }
                
                # Categorize files
                for file_info in all_files:
                    file_type = file_info['file_type']
                    file_size = file_info['file_size']
                    
                    # Update by type
                    if file_type not in stats['by_type']:
                        stats['by_type'][file_type] = {'count': 0, 'size': 0}
                    stats['by_type'][file_type]['count'] += 1
                    stats['by_type'][file_type]['size'] += file_size
                    
                    # Update by category
                    if self.helpers.is_image_file(file_info['file_path']):
                        category = 'images'
                    elif self.helpers.is_video_file(file_info['file_path']):
                        category = 'videos'
                    elif file_type in ['pdf', 'doc', 'docx', 'txt']:
                        category = 'documents'
                    else:
                        category = 'other'
                    
                    stats['by_category'][category]['count'] += 1
                    stats['by_category'][category]['size'] += file_size
                
                # Format sizes
                stats['total_size_formatted'] = self.helpers.format_file_size(stats['total_size'])
                for category in stats['by_category']:
                    size = stats['by_category'][category]['size']
                    stats['by_category'][category]['size_formatted'] = self.helpers.format_file_size(size)
                
                for file_type in stats['by_type']:
                    size = stats['by_type'][file_type]['size']
                    stats['by_type'][file_type]['size_formatted'] = self.helpers.format_file_size(size)
            
        except Exception as e:
            self.logger.error(f"Failed to get file stats: {e}")
        
        return stats
    
    def cleanup_temp_files(self) -> int:
        """
        Clean up temporary files
        
        Returns:
            Number of files cleaned up
        """
        cleaned_count = 0
        
        try:
            for file_path in self.temp_dir.iterdir():
                if file_path.is_file():
                    file_path.unlink()
                    cleaned_count += 1
            
            self.logger.info(f"Cleaned up {cleaned_count} temporary files")
            
        except Exception as e:
            self.logger.error(f"Failed to cleanup temp files: {e}")
        
        return cleaned_count
    
    def backup_media(self, backup_path: str) -> bool:
        """
        Backup media directory
        
        Args:
            backup_path: Path to save backup
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            shutil.make_archive(backup_path, 'zip', self.media_dir)
            self.logger.info(f"Backed up media directory to {backup_path}.zip")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to backup media: {e}")
            return False
    
    def restore_media(self, backup_path: str) -> bool:
        """
        Restore media directory from backup
        
        Args:
            backup_path: Path to backup file
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            # Extract backup
            shutil.unpack_archive(backup_path, self.media_dir.parent)
            self.logger.info(f"Restored media directory from {backup_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to restore media: {e}")
            return False


def main():
    """Test file manager"""
    manager = FileManager()
    
    # Test file stats
    stats = manager.get_file_stats()
    print(f"File stats: {stats}")
    
    # Test listing files
    files = manager.list_files()
    print(f"Found {len(files)} files")
    
    # Test cleanup
    cleaned = manager.cleanup_temp_files()
    print(f"Cleaned up {cleaned} temp files")


if __name__ == "__main__":
    main()
