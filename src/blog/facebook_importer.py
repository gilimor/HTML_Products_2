#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Facebook Importer Module
========================

Import Facebook posts data and convert to blog format.
"""

import json
import os
import re
from datetime import datetime
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from core.database import DatabaseManager
from core.config import ConfigManager
from utils.logger import Logger
from utils.validators import Validators


class FacebookImporter:
    """Import Facebook posts data and convert to blog format"""
    
    def __init__(self, config_manager: Optional[ConfigManager] = None):
        self.config = config_manager or ConfigManager()
        self.logger = Logger.get_logger(__name__)
        self.validator = Validators()
        
        # Initialize database
        db_path = self.config.get('database.path', 'dist/blog/posts.db')
        self.db = DatabaseManager(db_path, self.config)
        
        # Set up paths
        self.base_dir = Path(self.config.get('blog.base_dir', '.'))
        self.facebook_dir = self.base_dir / "Facebook posts"
        self.blog_dir = self.base_dir / "dist" / "blog"
        self.media_dir = self.blog_dir / "media"
        
        # Ensure directories exist
        self.blog_dir.mkdir(parents=True, exist_ok=True)
        self.media_dir.mkdir(parents=True, exist_ok=True)
    
    def find_facebook_data_files(self) -> List[Path]:
        """Find all Facebook data JSON files"""
        self.logger.info("Searching for Facebook data files...")
        json_files = []
        
        if not self.facebook_dir.exists():
            self.logger.warning(f"Facebook directory not found: {self.facebook_dir}")
            return json_files
        
        for facebook_folder in self.facebook_dir.glob("facebook-*"):
            if facebook_folder.is_dir():
                posts_dir = facebook_folder / "this_profile's_activity_across_facebook" / "posts"
                if posts_dir.exists():
                    # Find all JSON files
                    for json_file in posts_dir.glob("*.json"):
                        json_files.append(json_file)
                    # Find album JSON files
                    album_dir = posts_dir / "album"
                    if album_dir.exists():
                        for json_file in album_dir.glob("*.json"):
                            json_files.append(json_file)
        
        self.logger.info(f"Found {len(json_files)} Facebook data files")
        return json_files
    
    def decode_unicode_escape(self, text: str) -> str:
        """Decode Unicode escape sequences in Facebook data"""
        if not text:
            return ""
        
        # Try primary decoding method
        decoded = self._try_primary_decode(text)
        if decoded is not None:
            return decoded
        
        # Try fallback method
        decoded = self._try_fallback_decode(text)
        if decoded is not None:
            return decoded
        
        # Return original text if all methods fail
        return text
    
    def _try_primary_decode(self, text: str) -> Optional[str]:
        """Try primary Unicode decoding method"""
        try:
            decoded = text.encode('latin1').decode('unicode_escape')
            decoded = decoded.encode('latin1').decode('utf-8')
            return decoded
        except Exception as e:
            self.logger.debug(f"Primary decode error: {e}")
            return None
    
    def _try_fallback_decode(self, text: str) -> Optional[str]:
        """Try fallback Unicode decoding method"""
        try:
            return text.encode().decode('unicode_escape')
        except Exception as e:
            self.logger.debug(f"Fallback decode error: {e}")
            return None
    
    def extract_media_paths(self, post_data: dict, facebook_folder: Path) -> List[str]:
        """Extract media file paths from post data"""
        media_files = []
        
        if "attachments" not in post_data:
            return media_files
        
        for attachment in post_data["attachments"]:
            if "data" not in attachment:
                continue
            
            for data_item in attachment["data"]:
                media_path = self._extract_single_media_path(data_item, facebook_folder)
                if media_path:
                    media_files.append(media_path)
        
        return media_files
    
    def _extract_single_media_path(self, data_item: dict, facebook_folder: Path) -> Optional[str]:
        """Extract media path from a single data item"""
        if "media" not in data_item:
            return None
        
        media_info = data_item["media"]
        if "uri" not in media_info:
            return None
        
        media_path = facebook_folder / media_info["uri"]
        if media_path.exists():
            return str(media_path)
        
        return None
    
    def extract_post_data(self, post_data: dict, facebook_folder: Path) -> Optional[Dict]:
        """Extract and clean post data from Facebook JSON"""
        try:
            # Extract basic information
            post_id, timestamp = self._extract_basic_info(post_data)
            if not timestamp:
                return None
            
            # Extract and process content
            title, content = self._extract_content(post_data)
            if not content:
                return None
            
            # Extract additional data
            media_files = self.extract_media_paths(post_data, facebook_folder)
            tags = self.extract_tags(content)
            category = self.determine_category(content, tags)
            
            # Parse timestamp to date components
            dt = datetime.fromtimestamp(timestamp)
            
            return {
                'post_id': post_id,
                'timestamp': timestamp,
                'title': title,
                'content': content,
                'media_files': media_files,
                'published_on_site': False,
                'tags': tags,
                'category': category,
                'year': dt.year,
                'month': dt.month,
                'day': dt.day
            }
            
        except Exception as e:
            self.logger.error(f"Error extracting post data: {e}")
            return None
    
    def _extract_basic_info(self, post_data: dict) -> Tuple[str, Optional[int]]:
        """Extract basic post information (ID and timestamp)"""
        post_id = post_data.get("timestamp", "unknown")
        if isinstance(post_id, int):
            post_id = str(post_id)
        
        timestamp = post_data.get("timestamp")
        if isinstance(timestamp, str):
            try:
                timestamp = int(timestamp)
            except ValueError:
                timestamp = None
        
        if not timestamp:
            self.logger.warning(f"No valid timestamp for post: {post_id}")
            return post_id, None
        
        return post_id, timestamp
    
    def _extract_content(self, post_data: dict) -> Tuple[str, str]:
        """Extract and process title and content"""
        title = post_data.get("title", "")
        content = post_data.get("data", [{}])[0].get("post", "")
        
        # Decode Unicode escape sequences
        title = self.decode_unicode_escape(title)
        content = self.decode_unicode_escape(content)
        
        # Clean content
        content = self.clean_content(content)
        
        if not content:
            self.logger.debug("No content found for post")
        
        return title, content
    
    def clean_content(self, content: str) -> str:
        """Clean and normalize post content"""
        if not content:
            return ""
        
        # Remove excessive whitespace
        content = re.sub(r'\s+', ' ', content)
        
        # Remove HTML tags
        content = re.sub(r'<[^>]+>', '', content)
        
        # Clean up URLs
        content = re.sub(r'https?://[^\s]+', '[URL]', content)
        
        return content.strip()
    
    def extract_tags(self, content: str) -> List[str]:
        """Extract tags from post content"""
        tags = []
        
        # Common Hebrew tags
        hebrew_tags = {
            'קוסמטיקה': ['קוסמטיקה', 'יופי', 'טיפוח', 'עור'],
            'מוצרים': ['מוצר', 'מוצרים', 'קרם', 'סרום'],
            'טיפים': ['טיפ', 'טיפים', 'עצה', 'עצות'],
            'בלוג': ['בלוג', 'פוסט', 'כתבה']
        }
        
        content_lower = content.lower()
        for tag, keywords in hebrew_tags.items():
            if any(keyword in content_lower for keyword in keywords):
                tags.append(tag)
        
        return tags
    
    def determine_category(self, content: str, tags: List[str]) -> str:
        """Determine post category based on content and tags"""
        content_lower = content.lower()
        
        # Category keywords
        categories = {
            'טיפוח': ['טיפוח', 'עור', 'קרם', 'סרום', 'יופי'],
            'מוצרים': ['מוצר', 'קוסמטיקה', 'ביקורת', 'המלצה'],
            'טיפים': ['טיפ', 'עצה', 'איך', 'מדריך'],
            'חיים': ['חיים', 'יום', 'חוויה', 'סיפור']
        }
        
        for category, keywords in categories.items():
            if any(keyword in content_lower for keyword in keywords):
                return category
        
        return 'כללי'
    
    def copy_media_files(self, media_files: List[str], post_id: str) -> List[str]:
        """Copy media files to blog media directory"""
        copied_files = []
        
        for media_file in media_files:
            copied_file = self._copy_single_media_file(media_file, post_id, len(copied_files))
            if copied_file:
                copied_files.append(copied_file)
        
        return copied_files
    
    def _copy_single_media_file(self, media_file: str, post_id: str, index: int) -> Optional[str]:
        """Copy a single media file"""
        try:
            source_path = Path(media_file)
            if not source_path.exists():
                return None
            
            # Create destination path
            file_extension = source_path.suffix
            dest_filename = f"{post_id}_{index}{file_extension}"
            dest_path = self.media_dir / dest_filename
            
            # Copy file
            import shutil
            shutil.copy2(source_path, dest_path)
            
            self.logger.debug(f"Copied media file: {source_path} -> {dest_path}")
            return str(dest_path.relative_to(self.blog_dir))
            
        except Exception as e:
            self.logger.error(f"Failed to copy media file {media_file}: {e}")
            return None
    
    def import_posts_from_file(self, json_file: Path) -> Tuple[int, int]:
        """Import posts from a single JSON file"""
        self.logger.info(f"Importing posts from: {json_file}")
        
        try:
            data = self._load_json_file(json_file)
            facebook_folder = self._get_facebook_folder(json_file)
            
            imported_count, error_count = self._process_posts_batch(data, facebook_folder)
            
            self.logger.info(f"Imported {imported_count} posts, {error_count} errors from {json_file}")
            return imported_count, error_count
            
        except Exception as e:
            self.logger.error(f"Failed to import from {json_file}: {e}")
            return 0, 1
    
    def _load_json_file(self, json_file: Path) -> List[Dict]:
        """Load JSON data from file"""
        with open(json_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def _get_facebook_folder(self, json_file: Path) -> Path:
        """Get Facebook folder path from JSON file path"""
        return json_file.parent.parent.parent.parent
    
    def _process_posts_batch(self, posts_data: List[Dict], facebook_folder: Path) -> Tuple[int, int]:
        """Process a batch of posts"""
        imported_count = 0
        error_count = 0
        
        for post_data in posts_data:
            try:
                success = self._process_single_post(post_data, facebook_folder)
                if success:
                    imported_count += 1
                else:
                    error_count += 1
            except Exception as e:
                self.logger.error(f"Error processing post: {e}")
                error_count += 1
        
        return imported_count, error_count
    
    def _process_single_post(self, post_data: Dict, facebook_folder: Path) -> bool:
        """Process a single post"""
        # Extract post data
        post_info = self.extract_post_data(post_data, facebook_folder)
        if not post_info:
            return False
        
        # Copy media files
        if post_info['media_files']:
            copied_files = self.copy_media_files(
                post_info['media_files'], 
                post_info['post_id']
            )
            post_info['media_files'] = copied_files
        
        # Validate post data
        is_valid, errors = self.validator.validate_post_data(post_info)
        if not is_valid:
            self.logger.warning(f"Invalid post data for {post_info['post_id']}: {errors}")
            return False
        
        # Insert into database
        if self.db.insert_post(post_info):
            self.logger.debug(f"Imported post: {post_info['post_id']}")
            return True
        else:
            return False
    
    def import_all_posts(self) -> Dict[str, int]:
        """Import all Facebook posts"""
        self.logger.info("Starting Facebook posts import...")
        
        json_files = self.find_facebook_data_files()
        if not json_files:
            self.logger.warning("No Facebook data files found")
            return {'imported': 0, 'errors': 0, 'files_processed': 0}
        
        total_imported = 0
        total_errors = 0
        files_processed = 0
        
        for json_file in json_files:
            imported, errors = self.import_posts_from_file(json_file)
            total_imported += imported
            total_errors += errors
            files_processed += 1
        
        result = {
            'imported': total_imported,
            'errors': total_errors,
            'files_processed': files_processed
        }
        
        self.logger.info(f"Import completed: {result}")
        return result
    
    def get_import_stats(self) -> Dict[str, any]:
        """Get import statistics"""
        return self.db.get_stats()


def main():
    """Test Facebook importer"""
    importer = FacebookImporter()
    
    # Test finding files
    files = importer.find_facebook_data_files()
    print(f"Found {len(files)} Facebook data files")
    
    # Test import
    if files:
        result = importer.import_all_posts()
        print(f"Import result: {result}")
        
        # Get stats
        stats = importer.get_import_stats()
        print(f"Database stats: {stats}")


if __name__ == "__main__":
    main()
