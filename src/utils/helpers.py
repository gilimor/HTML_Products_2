#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Helper Functions Module
=======================

Common utility functions for the Limor Shaked system.
"""

import os
import json
import hashlib
import shutil
from pathlib import Path
from typing import Any, Dict, List, Optional, Union, Tuple
from datetime import datetime, timedelta
from utils.logger import Logger


class Helpers:
    """Collection of helper utility functions"""
    
    def __init__(self):
        self.logger = Logger.get_logger(__name__)
    
    @staticmethod
    def ensure_directory(path: Union[str, Path]) -> bool:
        """
        Ensure directory exists, create if it doesn't
        
        Args:
            path: Directory path
            
        Returns:
            bool: True if directory exists or was created, False otherwise
        """
        try:
            Path(path).mkdir(parents=True, exist_ok=True)
            return True
        except Exception as e:
            Logger.get_logger(__name__).error(f"Failed to create directory {path}: {e}")
            return False
    
    @staticmethod
    def safe_json_load(file_path: Union[str, Path], default: Any = None) -> Any:
        """
        Safely load JSON file with error handling
        
        Args:
            file_path: Path to JSON file
            default: Default value if file doesn't exist or is invalid
            
        Returns:
            Loaded JSON data or default value
        """
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (FileNotFoundError, json.JSONDecodeError, UnicodeDecodeError) as e:
            Logger.get_logger(__name__).warning(f"Failed to load JSON from {file_path}: {e}")
            return default
    
    @staticmethod
    def safe_json_save(data: Any, file_path: Union[str, Path], indent: int = 2) -> bool:
        """
        Safely save data to JSON file with error handling
        
        Args:
            data: Data to save
            file_path: Path to save file
            indent: JSON indentation
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            # Ensure directory exists
            Helpers.ensure_directory(Path(file_path).parent)
            
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=indent, ensure_ascii=False)
            return True
        except Exception as e:
            Logger.get_logger(__name__).error(f"Failed to save JSON to {file_path}: {e}")
            return False
    
    @staticmethod
    def get_file_hash(file_path: Union[str, Path], algorithm: str = 'md5') -> Optional[str]:
        """
        Calculate file hash
        
        Args:
            file_path: Path to file
            algorithm: Hash algorithm (md5, sha1, sha256)
            
        Returns:
            File hash or None if error
        """
        try:
            hash_func = getattr(hashlib, algorithm)()
            with open(file_path, 'rb') as f:
                for chunk in iter(lambda: f.read(4096), b""):
                    hash_func.update(chunk)
            return hash_func.hexdigest()
        except Exception as e:
            Logger.get_logger(__name__).error(f"Failed to calculate hash for {file_path}: {e}")
            return None
    
    @staticmethod
    def format_file_size(size_bytes: int) -> str:
        """
        Format file size in human readable format
        
        Args:
            size_bytes: Size in bytes
            
        Returns:
            Formatted size string
        """
        if size_bytes == 0:
            return "0 B"
        
        size_names = ["B", "KB", "MB", "GB", "TB"]
        i = 0
        while size_bytes >= 1024 and i < len(size_names) - 1:
            size_bytes /= 1024.0
            i += 1
        
        return f"{size_bytes:.1f} {size_names[i]}"
    
    @staticmethod
    def clean_filename(filename: str) -> str:
        """
        Clean filename by removing invalid characters
        
        Args:
            filename: Original filename
            
        Returns:
            Cleaned filename
        """
        # Remove invalid characters for Windows/Linux
        invalid_chars = '<>:"/\\|?*'
        for char in invalid_chars:
            filename = filename.replace(char, '_')
        
        # Remove leading/trailing spaces and dots
        filename = filename.strip(' .')
        
        # Ensure filename is not empty
        if not filename:
            filename = 'unnamed'
        
        return filename
    
    @staticmethod
    def get_file_extension(file_path: Union[str, Path]) -> str:
        """
        Get file extension (without dot)
        
        Args:
            file_path: Path to file
            
        Returns:
            File extension in lowercase
        """
        return Path(file_path).suffix.lower().lstrip('.')
    
    @staticmethod
    def is_image_file(file_path: Union[str, Path]) -> bool:
        """
        Check if file is an image
        
        Args:
            file_path: Path to file
            
        Returns:
            bool: True if image file, False otherwise
        """
        image_extensions = {'jpg', 'jpeg', 'png', 'gif', 'bmp', 'tiff', 'webp', 'svg'}
        return Helpers.get_file_extension(file_path) in image_extensions
    
    @staticmethod
    def is_video_file(file_path: Union[str, Path]) -> bool:
        """
        Check if file is a video
        
        Args:
            file_path: Path to file
            
        Returns:
            bool: True if video file, False otherwise
        """
        video_extensions = {'mp4', 'avi', 'mov', 'wmv', 'flv', 'webm', 'mkv', 'm4v'}
        return Helpers.get_file_extension(file_path) in video_extensions
    
    @staticmethod
    def is_media_file(file_path: Union[str, Path]) -> bool:
        """
        Check if file is media (image or video)
        
        Args:
            file_path: Path to file
            
        Returns:
            bool: True if media file, False otherwise
        """
        return Helpers.is_image_file(file_path) or Helpers.is_video_file(file_path)
    
    @staticmethod
    def get_relative_path(file_path: Union[str, Path], base_path: Union[str, Path]) -> str:
        """
        Get relative path from base path
        
        Args:
            file_path: Target file path
            base_path: Base directory path
            
        Returns:
            Relative path string
        """
        try:
            return os.path.relpath(file_path, base_path)
        except ValueError:
            # If paths are on different drives, return absolute path
            return str(file_path)
    
    @staticmethod
    def timestamp_to_datetime(timestamp: Union[int, str]) -> Optional[datetime]:
        """
        Convert timestamp to datetime object
        
        Args:
            timestamp: Unix timestamp (milliseconds or seconds)
            
        Returns:
            Datetime object or None if invalid
        """
        try:
            if isinstance(timestamp, str):
                timestamp = int(timestamp)
            
            # Handle both seconds and milliseconds
            if timestamp > 1e10:  # Milliseconds
                timestamp = timestamp / 1000
            
            return datetime.fromtimestamp(timestamp)
        except (ValueError, TypeError, OSError):
            return None
    
    @staticmethod
    def datetime_to_timestamp(dt: datetime, milliseconds: bool = True) -> int:
        """
        Convert datetime to timestamp
        
        Args:
            dt: Datetime object
            milliseconds: Return milliseconds instead of seconds
            
        Returns:
            Timestamp (seconds or milliseconds)
        """
        timestamp = int(dt.timestamp())
        return timestamp * 1000 if milliseconds else timestamp
    
    @staticmethod
    def format_datetime(dt: datetime, format_str: str = '%Y-%m-%d %H:%M:%S') -> str:
        """
        Format datetime object
        
        Args:
            dt: Datetime object
            format_str: Format string
            
        Returns:
            Formatted datetime string
        """
        return dt.strftime(format_str)
    
    @staticmethod
    def parse_date_string(date_str: str, format_str: str = '%Y-%m-%d') -> Optional[datetime]:
        """
        Parse date string to datetime object
        
        Args:
            date_str: Date string
            format_str: Format string
            
        Returns:
            Datetime object or None if invalid
        """
        try:
            return datetime.strptime(date_str, format_str)
        except ValueError:
            return None
    
    @staticmethod
    def chunk_list(lst: List[Any], chunk_size: int) -> List[List[Any]]:
        """
        Split list into chunks of specified size
        
        Args:
            lst: List to chunk
            chunk_size: Size of each chunk
            
        Returns:
            List of chunks
        """
        return [lst[i:i + chunk_size] for i in range(0, len(lst), chunk_size)]
    
    @staticmethod
    def remove_duplicates(lst: List[Any]) -> List[Any]:
        """
        Remove duplicates from list while preserving order
        
        Args:
            lst: List to deduplicate
            
        Returns:
            List without duplicates
        """
        seen = set()
        result = []
        for item in lst:
            if item not in seen:
                seen.add(item)
                result.append(item)
        return result
    
    @staticmethod
    def safe_copy_file(src: Union[str, Path], dst: Union[str, Path]) -> bool:
        """
        Safely copy file with error handling
        
        Args:
            src: Source file path
            dst: Destination file path
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            # Ensure destination directory exists
            Helpers.ensure_directory(Path(dst).parent)
            
            shutil.copy2(src, dst)
            return True
        except Exception as e:
            Logger.get_logger(__name__).error(f"Failed to copy file {src} to {dst}: {e}")
            return False
    
    @staticmethod
    def safe_move_file(src: Union[str, Path], dst: Union[str, Path]) -> bool:
        """
        Safely move file with error handling
        
        Args:
            src: Source file path
            dst: Destination file path
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            # Ensure destination directory exists
            Helpers.ensure_directory(Path(dst).parent)
            
            shutil.move(src, dst)
            return True
        except Exception as e:
            Logger.get_logger(__name__).error(f"Failed to move file {src} to {dst}: {e}")
            return False
    
    @staticmethod
    def get_directory_size(directory: Union[str, Path]) -> int:
        """
        Calculate total size of directory
        
        Args:
            directory: Directory path
            
        Returns:
            Total size in bytes
        """
        total_size = 0
        try:
            for dirpath, dirnames, filenames in os.walk(directory):
                for filename in filenames:
                    filepath = os.path.join(dirpath, filename)
                    if os.path.exists(filepath):
                        total_size += os.path.getsize(filepath)
        except Exception as e:
            Logger.get_logger(__name__).error(f"Failed to calculate directory size for {directory}: {e}")
        
        return total_size
    
    @staticmethod
    def find_files_by_extension(directory: Union[str, Path], extensions: List[str]) -> List[Path]:
        """
        Find files with specific extensions in directory
        
        Args:
            directory: Directory to search
            extensions: List of file extensions (without dot)
            
        Returns:
            List of matching file paths
        """
        matching_files = []
        extensions = [ext.lower().lstrip('.') for ext in extensions]
        
        try:
            for file_path in Path(directory).rglob('*'):
                if file_path.is_file() and Helpers.get_file_extension(file_path) in extensions:
                    matching_files.append(file_path)
        except Exception as e:
            Logger.get_logger(__name__).error(f"Failed to find files in {directory}: {e}")
        
        return matching_files
    
    @staticmethod
    def truncate_text(text: str, max_length: int, suffix: str = '...') -> str:
        """
        Truncate text to specified length
        
        Args:
            text: Text to truncate
            max_length: Maximum length
            suffix: Suffix to add if truncated
            
        Returns:
            Truncated text
        """
        if len(text) <= max_length:
            return text
        
        return text[:max_length - len(suffix)] + suffix


def main():
    """Test helper functions"""
    helpers = Helpers()
    
    # Test directory creation
    print("Testing directory creation...")
    test_dir = Path("test_directory")
    success = helpers.ensure_directory(test_dir)
    print(f"Directory creation: {success}")
    
    # Test JSON operations
    print("\nTesting JSON operations...")
    test_data = {"test": "data", "number": 123}
    json_file = test_dir / "test.json"
    save_success = helpers.safe_json_save(test_data, json_file)
    print(f"JSON save: {save_success}")
    
    loaded_data = helpers.safe_json_load(json_file)
    print(f"JSON load: {loaded_data}")
    
    # Test file operations
    print("\nTesting file operations...")
    test_file = test_dir / "test.txt"
    with open(test_file, 'w') as f:
        f.write("Test content")
    
    file_hash = helpers.get_file_hash(test_file)
    print(f"File hash: {file_hash}")
    
    file_size = helpers.format_file_size(os.path.getsize(test_file))
    print(f"File size: {file_size}")
    
    # Test filename cleaning
    dirty_filename = "test<>file?.txt"
    clean_filename = helpers.clean_filename(dirty_filename)
    print(f"Clean filename: {clean_filename}")
    
    # Test file type detection
    print(f"Is image file: {helpers.is_image_file('test.jpg')}")
    print(f"Is video file: {helpers.is_video_file('test.mp4')}")
    print(f"Is media file: {helpers.is_media_file('test.png')}")
    
    # Test datetime operations
    print("\nTesting datetime operations...")
    now = datetime.now()
    timestamp = helpers.datetime_to_timestamp(now)
    dt_from_timestamp = helpers.timestamp_to_datetime(timestamp)
    print(f"Timestamp: {timestamp}")
    print(f"Datetime from timestamp: {dt_from_timestamp}")
    
    # Test list operations
    print("\nTesting list operations...")
    test_list = [1, 2, 2, 3, 3, 4, 5]
    chunked = helpers.chunk_list(test_list, 3)
    deduplicated = helpers.remove_duplicates(test_list)
    print(f"Chunked list: {chunked}")
    print(f"Deduplicated list: {deduplicated}")
    
    # Test text truncation
    long_text = "This is a very long text that should be truncated"
    truncated = helpers.truncate_text(long_text, 20)
    print(f"Truncated text: {truncated}")
    
    # Cleanup
    shutil.rmtree(test_dir)
    print("\nTest completed and cleaned up!")


if __name__ == "__main__":
    main()
