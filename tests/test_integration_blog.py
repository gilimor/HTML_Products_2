"""
Integration tests for blog module components.
"""

import pytest
import os
import tempfile
from unittest.mock import Mock, patch, MagicMock
from pathlib import Path

from core.config import ConfigManager
from core.database import DatabaseManager
from blog.facebook_importer import FacebookImporter
from blog.post_manager import PostManager
from blog.html_generator import HTMLGenerator


class TestBlogIntegration:
    """Integration tests for blog module."""
    
    def test_facebook_importer_with_database(self, config_manager, database_manager, temp_dir):
        """Test FacebookImporter integration with database."""
        # Setup
        database_manager.create_tables()
        
        # Create mock Facebook data
        facebook_data = {
            "posts": [
                {
                    "timestamp": 1640995200,
                    "data": [
                        {
                            "post": {
                                "title": "Test Post",
                                "text": "This is a test post content with a link https://example.com"
                            }
                        }
                    ],
                    "attachments": [
                        {
                            "data": [
                                {
                                    "media": {
                                        "uri": "photos/test_image.jpg"
                                    }
                                }
                            ]
                        }
                    ]
                }
            ]
        }
        
        # Create mock JSON file
        json_file = os.path.join(temp_dir, "facebook_data.json")
        import json
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(facebook_data, f, indent=2)
        
        # Create Facebook folder with mock media
        facebook_folder = os.path.join(temp_dir, "facebook_data")
        os.makedirs(facebook_folder, exist_ok=True)
        os.makedirs(os.path.join(facebook_folder, "photos"), exist_ok=True)
        
        # Create mock image file
        with open(os.path.join(facebook_folder, "photos", "test_image.jpg"), 'w') as f:
            f.write("mock image content")
        
        # Test import
        importer = FacebookImporter(config_manager, database_manager)
        result = importer.import_posts_from_file(json_file, facebook_folder)
        
        assert result is True
        
        # Verify data was imported to database
        posts = database_manager.get_posts()
        assert len(posts) == 1
        
        post = posts[0]
        assert post["title"] == "Test Post"
        assert "https://example.com" in post["content"]
        assert "test_image.jpg" in post["media_files"]
    
    def test_post_manager_crud_operations(self, config_manager, database_manager):
        """Test PostManager CRUD operations."""
        # Setup
        database_manager.create_tables()
        post_manager = PostManager(config_manager, database_manager)
        
        # Test create
        post_data = {
            "post_id": "test_post_123",
            "title": "Test Post",
            "content": "Test content",
            "timestamp": 1640995200,
            "media_files": ["image1.jpg"],
            "published_on_site": True,
            "tags": ["test"],
            "category": "general",
            "year": 2022,
            "month": 1,
            "day": 1
        }
        
        result = post_manager.create_post(post_data)
        assert result is True
        
        # Test read
        post = post_manager.get_post("test_post_123")
        assert post is not None
        assert post["title"] == "Test Post"
        
        # Test update
        updated_data = post_data.copy()
        updated_data["title"] = "Updated Post"
        updated_data["content"] = "Updated content"
        
        result = post_manager.update_post("test_post_123", updated_data)
        assert result is True
        
        # Verify update
        updated_post = post_manager.get_post("test_post_123")
        assert updated_post["title"] == "Updated Post"
        assert updated_post["content"] == "Updated content"
        
        # Test delete
        result = post_manager.delete_post("test_post_123")
        assert result is True
        
        # Verify deletion
        deleted_post = post_manager.get_post("test_post_123")
        assert deleted_post is None
    
    def test_html_generator_with_posts(self, config_manager, database_manager, temp_dir):
        """Test HTMLGenerator with real post data."""
        # Setup
        database_manager.create_tables()
        html_generator = HTMLGenerator(config_manager)
        
        # Create test posts
        posts_data = [
            {
                "post_id": "post_1",
                "title": "First Post",
                "content": "This is the first post with a link https://example.com",
                "timestamp": 1640995200,
                "media_files": ["image1.jpg"],
                "published_on_site": True,
                "tags": ["python", "tutorial"],
                "category": "programming",
                "year": 2022,
                "month": 1,
                "day": 1
            },
            {
                "post_id": "post_2",
                "title": "Second Post",
                "content": "This is the second post",
                "timestamp": 1641081600,
                "media_files": [],
                "published_on_site": True,
                "tags": ["javascript"],
                "category": "web",
                "year": 2022,
                "month": 1,
                "day": 2
            }
        ]
        
        # Insert posts into database
        for post_data in posts_data:
            database_manager.insert_post(post_data)
        
        # Test generating main blog page
        html_content = html_generator.generate_main_blog_page(database_manager)
        
        assert html_content is not None
        assert "First Post" in html_content
        assert "Second Post" in html_content
        assert "https://example.com" in html_content  # Link should be converted
        assert "python" in html_content  # Tags should be included
        assert "programming" in html_content  # Category should be included
    
    def test_html_generator_pagination(self, config_manager, database_manager):
        """Test HTMLGenerator pagination functionality."""
        # Setup
        database_manager.create_tables()
        html_generator = HTMLGenerator(config_manager)
        
        # Create multiple posts
        for i in range(15):  # More than default posts_per_page
            post_data = {
                "post_id": f"post_{i}",
                "title": f"Post {i}",
                "content": f"Content for post {i}",
                "timestamp": 1640995200 + (i * 86400),  # One day apart
                "media_files": [],
                "published_on_site": True,
                "tags": ["test"],
                "category": "general",
                "year": 2022,
                "month": 1,
                "day": 1 + i
            }
            database_manager.insert_post(post_data)
        
        # Test first page
        html_page1 = html_generator.generate_main_blog_page(database_manager, page=1)
        assert "Post 0" in html_page1
        assert "Post 4" in html_page1  # Should show first 5 posts
        assert "Next" in html_page1  # Should have next page link
        
        # Test second page
        html_page2 = html_generator.generate_main_blog_page(database_manager, page=2)
        assert "Post 5" in html_page2
        assert "Post 9" in html_page2  # Should show next 5 posts
        assert "Previous" in html_page2  # Should have previous page link
    
    def test_blog_workflow_end_to_end(self, config_manager, database_manager, temp_dir):
        """Test complete blog workflow from import to HTML generation."""
        # Setup
        database_manager.create_tables()
        
        # Step 1: Import Facebook data
        facebook_data = {
            "posts": [
                {
                    "timestamp": 1640995200,
                    "data": [
                        {
                            "post": {
                                "title": "My Blog Post",
                                "text": "Check out this amazing tutorial https://tutorial.com"
                            }
                        }
                    ],
                    "attachments": [
                        {
                            "data": [
                                {
                                    "media": {
                                        "uri": "photos/tutorial_screenshot.jpg"
                                    }
                                }
                            ]
                        }
                    ]
                }
            ]
        }
        
        json_file = os.path.join(temp_dir, "facebook_data.json")
        import json
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(facebook_data, f, indent=2)
        
        facebook_folder = os.path.join(temp_dir, "facebook_data")
        os.makedirs(facebook_folder, exist_ok=True)
        os.makedirs(os.path.join(facebook_folder, "photos"), exist_ok=True)
        
        with open(os.path.join(facebook_folder, "photos", "tutorial_screenshot.jpg"), 'w') as f:
            f.write("mock image content")
        
        importer = FacebookImporter(config_manager, database_manager)
        import_result = importer.import_posts_from_file(json_file, facebook_folder)
        assert import_result is True
        
        # Step 2: Verify data in database
        posts = database_manager.get_posts()
        assert len(posts) == 1
        
        post = posts[0]
        assert post["title"] == "My Blog Post"
        assert "https://tutorial.com" in post["content"]
        assert "tutorial_screenshot.jpg" in post["media_files"]
        
        # Step 3: Generate HTML
        html_generator = HTMLGenerator(config_manager)
        html_content = html_generator.generate_main_blog_page(database_manager)
        
        assert html_content is not None
        assert "My Blog Post" in html_content
        assert "https://tutorial.com" in html_content
        assert "tutorial_screenshot.jpg" in html_content
        
        # Step 4: Test individual post page
        post_html = html_generator.generate_post_page(post)
        assert post_html is not None
        assert "My Blog Post" in post_html
        assert "https://tutorial.com" in post_html
    
    def test_error_handling_in_workflow(self, config_manager, database_manager, temp_dir):
        """Test error handling in blog workflow."""
        # Setup
        database_manager.create_tables()
        
        # Test with invalid JSON file
        invalid_json_file = os.path.join(temp_dir, "invalid.json")
        with open(invalid_json_file, 'w') as f:
            f.write("invalid json content")
        
        importer = FacebookImporter(config_manager, database_manager)
        result = importer.import_posts_from_file(invalid_json_file, temp_dir)
        assert result is False
        
        # Test with nonexistent file
        result = importer.import_posts_from_file("nonexistent.json", temp_dir)
        assert result is False
        
        # Test with invalid database connection
        with patch.object(database_manager, 'insert_post', return_value=False):
            facebook_data = {"posts": []}
            json_file = os.path.join(temp_dir, "valid.json")
            import json
            with open(json_file, 'w', encoding='utf-8') as f:
                json.dump(facebook_data, f, indent=2)
            
            result = importer.import_posts_from_file(json_file, temp_dir)
            assert result is False
    
    def test_performance_with_large_dataset(self, config_manager, database_manager):
        """Test performance with large dataset."""
        # Setup
        database_manager.create_tables()
        html_generator = HTMLGenerator(config_manager)
        
        # Create many posts
        import time
        start_time = time.time()
        
        for i in range(100):
            post_data = {
                "post_id": f"post_{i}",
                "title": f"Post {i}",
                "content": f"Content for post {i} with some text to make it longer",
                "timestamp": 1640995200 + (i * 3600),  # One hour apart
                "media_files": [f"image_{i}.jpg"] if i % 2 == 0 else [],
                "published_on_site": True,
                "tags": [f"tag_{i % 10}"],
                "category": f"category_{i % 5}",
                "year": 2022,
                "month": 1,
                "day": 1 + (i // 24)
            }
            database_manager.insert_post(post_data)
        
        insert_time = time.time() - start_time
        print(f"Inserted 100 posts in {insert_time:.2f} seconds")
        
        # Test HTML generation performance
        start_time = time.time()
        html_content = html_generator.generate_main_blog_page(database_manager)
        generation_time = time.time() - start_time
        
        print(f"Generated HTML in {generation_time:.2f} seconds")
        
        assert html_content is not None
        assert "Post 0" in html_content
        assert "Post 99" in html_content
        
        # Performance should be reasonable (adjust thresholds as needed)
        assert insert_time < 5.0  # Should insert 100 posts in less than 5 seconds
        assert generation_time < 2.0  # Should generate HTML in less than 2 seconds
