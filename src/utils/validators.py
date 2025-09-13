#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Validation Module
=================

Centralized validation functions for the Limor Shaked system.
"""

import re
import json
import os
from pathlib import Path
from typing import Any, Dict, List, Optional, Union, Tuple
from datetime import datetime
from utils.logger import Logger
from utils.exceptions import ValidationError, validate_required_fields, validate_field_type, validate_string_length
from utils.types import PostData, ProductData, MediaFileData, ConfigData, Result, is_post_data, is_product_data, is_media_file_data


class Validators:
    """Centralized validation functions"""
    
    def __init__(self):
        self.logger = Logger.get_logger(__name__)
    
    @staticmethod
    def is_valid_email(email: str) -> bool:
        """
        Validate email address format
        
        Args:
            email: Email address to validate
            
        Returns:
            bool: True if valid, False otherwise
        """
        if not email or not isinstance(email, str):
            return False
        
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))
    
    @staticmethod
    def is_valid_url(url: str) -> bool:
        """
        Validate URL format
        
        Args:
            url: URL to validate
            
        Returns:
            bool: True if valid, False otherwise
        """
        if not url or not isinstance(url, str):
            return False
        
        pattern = r'^https?://[^\s/$.?#].[^\s]*$'
        return bool(re.match(pattern, url))
    
    @staticmethod
    def is_valid_hebrew_text(text: str) -> bool:
        """
        Validate Hebrew text (contains Hebrew characters)
        
        Args:
            text: Text to validate
            
        Returns:
            bool: True if contains Hebrew characters, False otherwise
        """
        if not text or not isinstance(text, str):
            return False
        
        # Hebrew Unicode range: U+0590-U+05FF
        hebrew_pattern = r'[\u0590-\u05FF]'
        return bool(re.search(hebrew_pattern, text))
    
    @staticmethod
    def is_valid_english_text(text: str) -> bool:
        """
        Validate English text (contains only English characters)
        
        Args:
            text: Text to validate
            
        Returns:
            bool: True if valid English text, False otherwise
        """
        if not text or not isinstance(text, str):
            return False
        
        # English pattern: letters, numbers, spaces, and common punctuation
        english_pattern = r'^[a-zA-Z0-9\s.,!?;:\'"()-]+$'
        return bool(re.match(english_pattern, text))
    
    @staticmethod
    def is_valid_timestamp(timestamp: Union[int, str]) -> bool:
        """
        Validate timestamp (Unix timestamp in milliseconds)
        
        Args:
            timestamp: Timestamp to validate
            
        Returns:
            bool: True if valid, False otherwise
        """
        try:
            if isinstance(timestamp, str):
                timestamp = int(timestamp)
            
            # Check if timestamp is reasonable (between 2000 and 2100)
            min_timestamp = 946684800000  # 2000-01-01
            max_timestamp = 4102444800000  # 2100-01-01
            
            return min_timestamp <= timestamp <= max_timestamp
        except (ValueError, TypeError):
            return False
    
    @staticmethod
    def is_valid_post_id(post_id: str) -> bool:
        """
        Validate post ID format
        
        Args:
            post_id: Post ID to validate
            
        Returns:
            bool: True if valid, False otherwise
        """
        if not post_id or not isinstance(post_id, str):
            return False
        
        # Post ID should be alphanumeric with possible underscores
        pattern = r'^[a-zA-Z0-9_]+$'
        return bool(re.match(pattern, post_id)) and len(post_id) > 0
    
    @staticmethod
    def is_valid_file_path(file_path: str) -> bool:
        """
        Validate file path format
        
        Args:
            file_path: File path to validate
            
        Returns:
            bool: True if valid, False otherwise
        """
        if not file_path or not isinstance(file_path, str):
            return False
        
        try:
            # Check if path is valid
            Path(file_path)
            return True
        except (OSError, ValueError):
            return False
    
    @staticmethod
    def is_valid_media_file(file_path: str, allowed_extensions: List[str] = None) -> bool:
        """
        Validate media file
        
        Args:
            file_path: File path to validate
            allowed_extensions: List of allowed file extensions
            
        Returns:
            bool: True if valid, False otherwise
        """
        if not Validators.is_valid_file_path(file_path):
            return False
        
        if not os.path.exists(file_path):
            return False
        
        if allowed_extensions is None:
            allowed_extensions = ['jpg', 'jpeg', 'png', 'gif', 'mp4', 'webm', 'mov']
        
        file_ext = Path(file_path).suffix.lower().lstrip('.')
        return file_ext in allowed_extensions
    
    @staticmethod
    def is_valid_json(json_string: str) -> bool:
        """
        Validate JSON string
        
        Args:
            json_string: JSON string to validate
            
        Returns:
            bool: True if valid JSON, False otherwise
        """
        if not json_string or not isinstance(json_string, str):
            return False
        
        try:
            json.loads(json_string)
            return True
        except (json.JSONDecodeError, TypeError):
            return False
    
    @staticmethod
    def is_valid_html(html_string: str) -> bool:
        """
        Basic HTML validation (checks for required tags)
        
        Args:
            html_string: HTML string to validate
            
        Returns:
            bool: True if appears to be valid HTML, False otherwise
        """
        if not html_string or not isinstance(html_string, str):
            return False
        
        # Check for basic HTML structure
        html_lower = html_string.lower()
        has_doctype = '<!doctype html>' in html_lower
        has_html_tag = '<html' in html_lower and '</html>' in html_lower
        has_head_tag = '<head' in html_lower and '</head>' in html_lower
        has_body_tag = '<body' in html_lower and '</body>' in html_lower
        
        return has_doctype and has_html_tag and has_head_tag and has_body_tag
    
    @staticmethod
    def is_valid_port(port: Union[int, str]) -> bool:
        """
        Validate port number
        
        Args:
            port: Port number to validate
            
        Returns:
            bool: True if valid, False otherwise
        """
        try:
            if isinstance(port, str):
                port = int(port)
            
            return 1 <= port <= 65535
        except (ValueError, TypeError):
            return False
    
    @staticmethod
    def is_valid_category(category: str) -> bool:
        """
        Validate category name
        
        Args:
            category: Category name to validate
            
        Returns:
            bool: True if valid, False otherwise
        """
        if not category or not isinstance(category, str):
            return False
        
        # Category should be alphanumeric with spaces and common punctuation
        pattern = r'^[a-zA-Z0-9\s\-_&]+$'
        return bool(re.match(pattern, category)) and len(category.strip()) > 0
    
    @staticmethod
    def is_valid_tag(tag: str) -> bool:
        """
        Validate tag name
        
        Args:
            tag: Tag name to validate
            
        Returns:
            bool: True if valid, False otherwise
        """
        if not tag or not isinstance(tag, str):
            return False
        
        # Tag should be alphanumeric with underscores and hyphens
        pattern = r'^[a-zA-Z0-9_\-]+$'
        return bool(re.match(pattern, tag)) and len(tag) > 0
    
    def validate_post_data(self, post_data: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """
        Validate complete post data
        
        Args:
            post_data: Dictionary containing post data
            
        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        try:
            # Use the new validation functions
            self._validate_post_required_fields(post_data)
            self._validate_post_field_types(post_data)
            self._validate_post_field_values(post_data)
            
            return True, []
            
        except ValidationError as e:
            return False, e.errors if e.errors else [e.message]
        except Exception as e:
            self.logger.error(f"Unexpected validation error: {e}")
            return False, [f"Validation error: {str(e)}"]
    
    def _validate_post_required_fields(self, post_data: Dict[str, Any]) -> None:
        """Validate required fields for post data"""
        required_fields = ['post_id', 'timestamp', 'content']
        validate_required_fields(post_data, required_fields)
    
    def _validate_post_field_types(self, post_data: Dict[str, Any]) -> None:
        """Validate field types for post data"""
        # Validate post_id
        if 'post_id' in post_data:
            validate_field_type(post_data, 'post_id', str)
        
        # Validate timestamp
        if 'timestamp' in post_data:
            validate_field_type(post_data, 'timestamp', (int, float))
        
        # Validate content
        if 'content' in post_data:
            validate_field_type(post_data, 'content', str)
            validate_string_length(post_data, 'content', min_length=1)
        
        # Validate media_files
        if 'media_files' in post_data:
            validate_field_type(post_data, 'media_files', list)
            for i, media_file in enumerate(post_data['media_files']):
                if not isinstance(media_file, str):
                    raise ValidationError(f"Media file {i} must be a string", field=f"media_files[{i}]")
        
        # Validate tags
        if 'tags' in post_data:
            validate_field_type(post_data, 'tags', list)
            for i, tag in enumerate(post_data['tags']):
                if not isinstance(tag, str):
                    raise ValidationError(f"Tag {i} must be a string", field=f"tags[{i}]")
    
    def _validate_post_field_values(self, post_data: Dict[str, Any]) -> None:
        """Validate field values for post data"""
        # Validate post_id format
        if 'post_id' in post_data and not self.is_valid_post_id(post_data['post_id']):
            raise ValidationError("Invalid post_id format", field='post_id', value=post_data['post_id'])
        
        # Validate timestamp
        if 'timestamp' in post_data and not self.is_valid_timestamp(post_data['timestamp']):
            raise ValidationError("Invalid timestamp format", field='timestamp', value=post_data['timestamp'])
        
        # Validate media files
        if 'media_files' in post_data:
            for i, media_file in enumerate(post_data['media_files']):
                if not self.is_valid_file_path(media_file):
                    raise ValidationError(f"Invalid media file path: {media_file}", field=f"media_files[{i}]", value=media_file)
        
        # Validate tags
        if 'tags' in post_data:
            for i, tag in enumerate(post_data['tags']):
                if not self.is_valid_tag(tag):
                    raise ValidationError(f"Invalid tag format: {tag}", field=f"tags[{i}]", value=tag)
        
        # Validate category
        if 'category' in post_data and post_data['category']:
            if not self.is_valid_category(post_data['category']):
                raise ValidationError("Invalid category format", field='category', value=post_data['category'])
    
    def validate_config_data(self, config_data: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """
        Validate configuration data
        
        Args:
            config_data: Dictionary containing configuration data
            
        Returns:
            Tuple of (is_valid, list_of_errors)
        """
        errors = []
        
        # Validate server config
        if 'server' in config_data:
            server_config = config_data['server']
            
            if 'port' in server_config:
                if not self.is_valid_port(server_config['port']):
                    errors.append("Invalid server port")
            
            if 'host' in server_config and server_config['host']:
                if not isinstance(server_config['host'], str):
                    errors.append("Server host must be a string")
        
        # Validate database config
        if 'database' in config_data:
            db_config = config_data['database']
            
            if 'path' in db_config:
                if not self.is_valid_file_path(db_config['path']):
                    errors.append("Invalid database path")
        
        # Validate logging config
        if 'logging' in config_data:
            log_config = config_data['logging']
            
            if 'level' in log_config:
                valid_levels = ['DEBUG', 'INFO', 'WARNING', 'ERROR', 'CRITICAL']
                if log_config['level'] not in valid_levels:
                    errors.append(f"Invalid log level. Must be one of: {valid_levels}")
        
        return len(errors) == 0, errors
    
    def validate_post_data_typed(self, post_data: Any) -> Result[PostData]:
        """
        Validate post data with typed result
        
        Args:
            post_data: Data to validate
            
        Returns:
            Result containing PostData or error
        """
        try:
            if not is_post_data(post_data):
                return Result.failure("Invalid post data structure")
            
            # Convert to PostData type
            typed_data = PostData(post_data)
            
            # Validate using existing method
            is_valid, errors = self.validate_post_data(typed_data)
            if not is_valid:
                return Result.failure(f"Validation failed: {', '.join(errors)}")
            
            return Result.success(typed_data)
            
        except Exception as e:
            return Result.failure(f"Validation error: {str(e)}")
    
    def validate_product_data_typed(self, product_data: Any) -> Result[ProductData]:
        """
        Validate product data with typed result
        
        Args:
            product_data: Data to validate
            
        Returns:
            Result containing ProductData or error
        """
        try:
            if not is_product_data(product_data):
                return Result.failure("Invalid product data structure")
            
            # Convert to ProductData type
            typed_data = ProductData(product_data)
            
            # Basic validation
            if not typed_data.get('name'):
                return Result.failure("Product name is required")
            
            if not typed_data.get('description'):
                return Result.failure("Product description is required")
            
            if not isinstance(typed_data.get('price'), (int, float)):
                return Result.failure("Product price must be a number")
            
            if typed_data.get('price', 0) < 0:
                return Result.failure("Product price cannot be negative")
            
            return Result.success(typed_data)
            
        except Exception as e:
            return Result.failure(f"Validation error: {str(e)}")
    
    def validate_media_file_data_typed(self, media_data: Any) -> Result[MediaFileData]:
        """
        Validate media file data with typed result
        
        Args:
            media_data: Data to validate
            
        Returns:
            Result containing MediaFileData or error
        """
        try:
            if not is_media_file_data(media_data):
                return Result.failure("Invalid media file data structure")
            
            # Convert to MediaFileData type
            typed_data = MediaFileData(media_data)
            
            # Basic validation
            if not typed_data.get('filename'):
                return Result.failure("Filename is required")
            
            if not typed_data.get('file_path'):
                return Result.failure("File path is required")
            
            if not isinstance(typed_data.get('file_size'), int):
                return Result.failure("File size must be an integer")
            
            if typed_data.get('file_size', 0) < 0:
                return Result.failure("File size cannot be negative")
            
            return Result.success(typed_data)
            
        except Exception as e:
            return Result.failure(f"Validation error: {str(e)}")


def main():
    """Test validation functionality"""
    validator = Validators()
    
    # Test email validation
    print("Email validation:")
    print(f"  test@example.com: {validator.is_valid_email('test@example.com')}")
    print(f"  invalid-email: {validator.is_valid_email('invalid-email')}")
    
    # Test URL validation
    print("\nURL validation:")
    print(f"  https://example.com: {validator.is_valid_url('https://example.com')}")
    print(f"  invalid-url: {validator.is_valid_url('invalid-url')}")
    
    # Test Hebrew text validation
    print("\nHebrew text validation:")
    print(f"  שלום עולם: {validator.is_valid_hebrew_text('שלום עולם')}")
    print(f"  Hello world: {validator.is_valid_hebrew_text('Hello world')}")
    
    # Test post data validation
    print("\nPost data validation:")
    valid_post = {
        'post_id': 'test_123',
        'timestamp': 1640995200000,
        'content': 'This is a test post',
        'media_files': ['image1.jpg'],
        'tags': ['test', 'example']
    }
    is_valid, errors = validator.validate_post_data(valid_post)
    print(f"  Valid post: {is_valid}, Errors: {errors}")
    
    invalid_post = {
        'post_id': '',  # Invalid
        'timestamp': 'invalid',  # Invalid
        'content': '',  # Invalid
        'media_files': 'not_a_list'  # Invalid
    }
    is_valid, errors = validator.validate_post_data(invalid_post)
    print(f"  Invalid post: {is_valid}, Errors: {errors}")
    
    print("\nValidation test completed!")


if __name__ == "__main__":
    main()
