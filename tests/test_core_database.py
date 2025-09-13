"""
Unit tests for core.database module.
"""

import pytest
import sqlite3
import os
from unittest.mock import Mock, patch, MagicMock
from core.database import DatabaseManager


class TestDatabaseManager:
    """Test cases for DatabaseManager class."""
    
    def test_init_with_config(self, config_manager):
        """Test DatabaseManager initialization with config."""
        db_manager = DatabaseManager(config_manager)
        assert db_manager.config_manager == config_manager
        assert db_manager.db_path == ":memory:"
    
    def test_get_connection(self, database_manager):
        """Test getting database connection."""
        conn = database_manager._get_connection()
        assert conn is not None
        assert isinstance(conn, sqlite3.Connection)
        conn.close()
    
    def test_create_tables(self, database_manager):
        """Test creating database tables."""
        # Tables are created automatically in __init__, so we just verify they exist
        pass
        
        # Verify tables were created
        conn = database_manager._get_connection()
        cursor = conn.cursor()
        
        # Check posts table
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='posts'")
        assert cursor.fetchone() is not None
        
        # Check media_files table
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='media_files'")
        assert cursor.fetchone() is not None
        
        conn.close()
    
    def test_insert_post(self, database_manager, sample_post_data):
        """Test inserting a post."""
        
        result = database_manager.insert_post(sample_post_data)
        assert result is True
        
        # Verify post was inserted
        conn = database_manager._get_connection()
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM posts WHERE post_id = ?", (sample_post_data["post_id"],))
        row = cursor.fetchone()
        
        assert row is not None
        assert row[1] == sample_post_data["post_id"]
        assert row[2] == sample_post_data["title"]
        
        conn.close()
    
    def test_get_post(self, database_manager, sample_post_data):
        """Test getting a post by ID."""
        database_manager.insert_post(sample_post_data)
        
        post = database_manager.get_post(sample_post_data["post_id"])
        assert post is not None
        assert post["post_id"] == sample_post_data["post_id"]
        assert post["title"] == sample_post_data["title"]
    
    def test_get_nonexistent_post(self, database_manager):
        """Test getting a nonexistent post."""
        
        post = database_manager.get_post("nonexistent_id")
        assert post is None
    
    def test_get_posts(self, database_manager, sample_post_data):
        """Test getting multiple posts."""
        
        # Insert multiple posts
        for i in range(3):
            post_data = sample_post_data.copy()
            post_data["post_id"] = f"post_{i}"
            post_data["title"] = f"Post {i}"
            database_manager.insert_post(post_data)
        
        posts = database_manager.get_posts()
        assert len(posts) == 3
        
        # Test with limit
        posts_limited = database_manager.get_posts(limit=2)
        assert len(posts_limited) == 2
    
    def test_get_posts_with_pagination(self, database_manager, sample_post_data):
        """Test getting posts with pagination."""
        
        # Insert multiple posts
        for i in range(5):
            post_data = sample_post_data.copy()
            post_data["post_id"] = f"post_{i}"
            post_data["title"] = f"Post {i}"
            database_manager.insert_post(post_data)
        
        # Test first page
        posts_page1 = database_manager.get_posts(limit=2, offset=0)
        assert len(posts_page1) == 2
        
        # Test second page
        posts_page2 = database_manager.get_posts(limit=2, offset=2)
        assert len(posts_page2) == 2
        
        # Test third page
        posts_page3 = database_manager.get_posts(limit=2, offset=4)
        assert len(posts_page3) == 1
    
    def test_update_post(self, database_manager, sample_post_data):
        """Test updating a post."""
        database_manager.insert_post(sample_post_data)
        
        # Update post
        updated_data = sample_post_data.copy()
        updated_data["title"] = "Updated Title"
        updated_data["content"] = "Updated content"
        
        result = database_manager.update_post(sample_post_data["post_id"], updated_data)
        assert result is True
        
        # Verify update
        post = database_manager.get_post(sample_post_data["post_id"])
        assert post["title"] == "Updated Title"
        assert post["content"] == "Updated content"
    
    def test_delete_post(self, database_manager, sample_post_data):
        """Test deleting a post."""
        database_manager.insert_post(sample_post_data)
        
        # Verify post exists
        post = database_manager.get_post(sample_post_data["post_id"])
        assert post is not None
        
        # Delete post
        result = database_manager.delete_post(sample_post_data["post_id"])
        assert result is True
        
        # Verify post was deleted
        post = database_manager.get_post(sample_post_data["post_id"])
        assert post is None
    
    def test_search_posts(self, database_manager, sample_post_data):
        """Test searching posts."""
        
        # Insert posts with different content
        posts_data = [
            {"post_id": "post1", "title": "Python Tutorial", "content": "Learn Python programming"},
            {"post_id": "post2", "title": "JavaScript Guide", "content": "JavaScript for beginners"},
            {"post_id": "post3", "title": "Python Advanced", "content": "Advanced Python techniques"}
        ]
        
        for post_data in posts_data:
            full_data = sample_post_data.copy()
            full_data.update(post_data)
            database_manager.insert_post(full_data)
        
        # Search for Python posts
        python_posts = database_manager.search_posts("Python")
        assert len(python_posts) == 2
        
        # Search for JavaScript posts
        js_posts = database_manager.search_posts("JavaScript")
        assert len(js_posts) == 1
    
    def test_get_posts_by_category(self, database_manager, sample_post_data):
        """Test getting posts by category."""
        
        # Insert posts with different categories
        categories = ["tech", "lifestyle", "tech", "food"]
        for i, category in enumerate(categories):
            post_data = sample_post_data.copy()
            post_data["post_id"] = f"post_{i}"
            post_data["category"] = category
            database_manager.insert_post(post_data)
        
        # Get tech posts
        tech_posts = database_manager.get_posts_by_category("tech")
        assert len(tech_posts) == 2
        
        # Get lifestyle posts
        lifestyle_posts = database_manager.get_posts_by_category("lifestyle")
        assert len(lifestyle_posts) == 1
    
    def test_get_posts_by_tag(self, database_manager, sample_post_data):
        """Test getting posts by tag."""
        
        # Insert posts with different tags
        posts_tags = [
            ["python", "programming"],
            ["javascript", "web"],
            ["python", "tutorial"]
        ]
        
        for i, tags in enumerate(posts_tags):
            post_data = sample_post_data.copy()
            post_data["post_id"] = f"post_{i}"
            post_data["tags"] = tags
            database_manager.insert_post(post_data)
        
        # Get posts with python tag
        python_posts = database_manager.get_posts_by_tag("python")
        assert len(python_posts) == 2
        
        # Get posts with web tag
        web_posts = database_manager.get_posts_by_tag("web")
        assert len(web_posts) == 1
    
    def test_backup_database(self, database_manager, temp_dir):
        """Test backing up database."""
        
        # Insert some data
        sample_data = {
            "post_id": "backup_test",
            "title": "Backup Test",
            "content": "Test content",
            "timestamp": 1640995200,
            "media_files": [],
            "published_on_site": True,
            "tags": ["test"],
            "category": "general",
            "year": 2022,
            "month": 1,
            "day": 1
        }
        database_manager.insert_post(sample_data)
        
        # Create backup
        backup_path = os.path.join(temp_dir, "backup.db")
        result = database_manager.backup(backup_path)
        assert result is True
        assert os.path.exists(backup_path)
        
        # Verify backup contains data
        backup_conn = sqlite3.connect(backup_path)
        backup_cursor = backup_conn.cursor()
        backup_cursor.execute("SELECT COUNT(*) FROM posts")
        count = backup_cursor.fetchone()[0]
        assert count == 1
        backup_conn.close()
    
    def test_restore_database(self, database_manager, temp_dir):
        """Test restoring database from backup."""
        # Create backup first
        sample_data = {
            "post_id": "restore_test",
            "title": "Restore Test",
            "content": "Test content",
            "timestamp": 1640995200,
            "media_files": [],
            "published_on_site": True,
            "tags": ["test"],
            "category": "general",
            "year": 2022,
            "month": 1,
            "day": 1
        }
        database_manager.insert_post(sample_data)
        
        backup_path = os.path.join(temp_dir, "restore_backup.db")
        database_manager.backup(backup_path)
        
        # Clear current database
        database_manager.close()
        
        # Restore from backup
        result = database_manager.restore(backup_path)
        assert result is True
        
        # Verify data was restored
        post = database_manager.get_post("restore_test")
        assert post is not None
        assert post["title"] == "Restore Test"
    
    def test_connection_pooling(self, database_manager):
        """Test connection pooling functionality."""
        
        # Test multiple connections
        conn1 = database_manager._get_connection()
        conn2 = database_manager._get_connection()
        
        assert conn1 is not None
        assert conn2 is not None
        
        conn1.close()
        conn2.close()
    
    def test_database_optimization(self, database_manager):
        """Test database optimization settings."""
        
        conn = database_manager._get_connection()
        cursor = conn.cursor()
        
        # Check WAL mode
        cursor.execute("PRAGMA journal_mode")
        journal_mode = cursor.fetchone()[0]
        assert journal_mode.upper() == "WAL"
        
        # Check synchronous mode
        cursor.execute("PRAGMA synchronous")
        synchronous = cursor.fetchone()[0]
        assert synchronous == 1  # NORMAL mode
        
        conn.close()
    
    def test_error_handling_invalid_data(self, database_manager):
        """Test error handling with invalid data."""
        
        # Test with missing required fields
        invalid_data = {"post_id": "test"}
        result = database_manager.insert_post(invalid_data)
        assert result is False
        
        # Test with invalid post ID for update
        result = database_manager.update_post("nonexistent", {})
        assert result is False
        
        # Test with invalid post ID for delete
        result = database_manager.delete_post("nonexistent")
        assert result is False
    
    def test_transaction_rollback(self, database_manager):
        """Test transaction rollback on error."""
        
        # This should trigger a rollback due to invalid data
        invalid_data = {"post_id": "test", "title": None}  # title cannot be None
        result = database_manager.insert_post(invalid_data)
        assert result is False
        
        # Verify no data was inserted
        posts = database_manager.get_posts()
        assert len(posts) == 0
