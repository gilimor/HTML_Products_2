#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Database Management Module
==========================

Centralized database management for the Limor Shaked system.
"""

import sqlite3
import json
import os
import threading
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple, Union
from contextlib import contextmanager
from utils.logger import Logger
from utils.performance import time_function, cached, ConnectionPool, optimize_database_queries


class DatabaseManager:
    """Centralized database management with connection pooling"""
    
    def __init__(self, config_manager):
        self.config_manager = config_manager
        self.db_path = config_manager.get("database.path", ":memory:")
        self.logger = Logger.get_logger(__name__)
        self._local = threading.local()
        self._connection_pool = None
        self._ensure_database_exists()
        self._create_tables()
        self._setup_connection_pool()
    
    def _ensure_database_exists(self):
        """Ensure database file and directory exist"""
        db_dir = os.path.dirname(self.db_path)
        if db_dir and not os.path.exists(db_dir):
            os.makedirs(db_dir, exist_ok=True)
            self.logger.info(f"Created database directory: {db_dir}")
    
    def _setup_connection_pool(self):
        """Setup connection pool for better performance"""
        try:
            def create_connection():
                conn = sqlite3.connect(
                    self.db_path,
                    check_same_thread=False,
                    timeout=30.0
                )
                conn.row_factory = sqlite3.Row
                conn.execute("PRAGMA foreign_keys = ON")
                # Enable WAL mode for better concurrency
                conn.execute("PRAGMA journal_mode = WAL")
                # Optimize for performance
                conn.execute("PRAGMA synchronous = NORMAL")
                conn.execute("PRAGMA cache_size = 10000")
                conn.execute("PRAGMA temp_store = MEMORY")
                return conn
            
            max_connections = self.config.get('database.max_connections', 10) if self.config else 10
            self._connection_pool = ConnectionPool(create_connection, max_connections)
            self.logger.info(f"Connection pool initialized with max {max_connections} connections")
        except Exception as e:
            self.logger.warning(f"Failed to setup connection pool: {e}")
            self._connection_pool = None
    
    def _get_connection(self) -> sqlite3.Connection:
        """Get database connection (thread-local)"""
        if not hasattr(self._local, 'connection'):
            self._local.connection = sqlite3.connect(
                self.db_path,
                check_same_thread=False,
                timeout=30.0
            )
            self._local.connection.row_factory = sqlite3.Row
            # Enable foreign keys
            self._local.connection.execute("PRAGMA foreign_keys = ON")
        return self._local.connection
    
    @contextmanager
    def get_cursor(self):
        """Get database cursor with automatic cleanup"""
        conn = self._get_connection()
        cursor = conn.cursor()
        try:
            yield cursor
        except Exception as e:
            conn.rollback()
            self.logger.error(f"Database error: {e}")
            raise
        finally:
            cursor.close()
    
    def _create_tables(self):
        """Create database tables if they don't exist"""
        with self.get_cursor() as cursor:
            # Posts table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS posts (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    post_id TEXT UNIQUE NOT NULL,
                    timestamp INTEGER NOT NULL,
                    title TEXT,
                    content TEXT NOT NULL,
                    media_files TEXT,  -- JSON array of media file paths
                    published_on_site BOOLEAN DEFAULT FALSE,
                    tags TEXT,  -- JSON array of tags
                    category TEXT,
                    year INTEGER,
                    month INTEGER,
                    day INTEGER,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Media table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS media (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    file_path TEXT UNIQUE NOT NULL,
                    file_name TEXT NOT NULL,
                    file_size INTEGER,
                    file_type TEXT,
                    post_id TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (post_id) REFERENCES posts (post_id)
                )
            ''')
            
            # Categories table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS categories (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT UNIQUE NOT NULL,
                    description TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Tags table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS tags (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT UNIQUE NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Post tags junction table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS post_tags (
                    post_id TEXT,
                    tag_id INTEGER,
                    PRIMARY KEY (post_id, tag_id),
                    FOREIGN KEY (post_id) REFERENCES posts (post_id),
                    FOREIGN KEY (tag_id) REFERENCES tags (id)
                )
            ''')
            
            # Create indexes for better performance
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_posts_timestamp ON posts(timestamp)')
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_posts_category ON posts(category)')
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_posts_published ON posts(published_on_site)')
            cursor.execute('CREATE INDEX IF NOT EXISTS idx_media_post_id ON media(post_id)')
            
            self._get_connection().commit()
            self.logger.info("Database tables created/verified")
    
    def execute_query(self, query: str, params: Tuple = ()) -> List[Dict[str, Any]]:
        """
        Execute SELECT query and return results as list of dictionaries
        
        Args:
            query: SQL query string
            params: Query parameters
            
        Returns:
            List of dictionaries representing rows
        """
        with self.get_cursor() as cursor:
            cursor.execute(query, params)
            rows = cursor.fetchall()
            return [dict(row) for row in rows]
    
    def execute_update(self, query: str, params: Tuple = ()) -> int:
        """
        Execute INSERT/UPDATE/DELETE query
        
        Args:
            query: SQL query string
            params: Query parameters
            
        Returns:
            Number of affected rows
        """
        with self.get_cursor() as cursor:
            cursor.execute(query, params)
            self._get_connection().commit()
            return cursor.rowcount
    
    @time_function("database.insert_post")
    @optimize_database_queries
    def insert_post(self, post_data: Dict[str, Any]) -> bool:
        """
        Insert a new post
        
        Args:
            post_data: Dictionary containing post data
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            query = '''
                INSERT OR REPLACE INTO posts 
                (post_id, timestamp, title, content, media_files, published_on_site, 
                 tags, category, year, month, day)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            '''
            
            params = (
                post_data.get('post_id'),
                post_data.get('timestamp'),
                post_data.get('title'),
                post_data.get('content'),
                json.dumps(post_data.get('media_files', [])),
                post_data.get('published_on_site', False),
                json.dumps(post_data.get('tags', [])),
                post_data.get('category'),
                post_data.get('year'),
                post_data.get('month'),
                post_data.get('day')
            )
            
            self.execute_update(query, params)
            self.logger.info(f"Inserted post: {post_data.get('post_id')}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to insert post: {e}")
            return False
    
    @time_function("database.get_post")
    @cached(ttl=300)  # Cache for 5 minutes
    def get_post(self, post_id: str) -> Optional[Dict[str, Any]]:
        """
        Get a single post by ID
        
        Args:
            post_id: Post ID
            
        Returns:
            Post data dictionary or None if not found
        """
        query = "SELECT * FROM posts WHERE post_id = ?"
        results = self.execute_query(query, (post_id,))
        return results[0] if results else None
    
    @time_function("database.get_posts")
    @cached(ttl=60)  # Cache for 1 minute
    def get_posts(self, limit: int = 20, offset: int = 0, 
                  category: Optional[str] = None,
                  published_only: bool = False) -> List[Dict[str, Any]]:
        """
        Get posts with pagination and filtering
        
        Args:
            limit: Number of posts to return
            offset: Number of posts to skip
            category: Filter by category
            published_only: Only return published posts
            
        Returns:
            List of post dictionaries
        """
        query = "SELECT * FROM posts WHERE 1=1"
        params = []
        
        if category:
            query += " AND category = ?"
            params.append(category)
        
        if published_only:
            query += " AND published_on_site = TRUE"
        
        query += " ORDER BY timestamp DESC LIMIT ? OFFSET ?"
        params.extend([limit, offset])
        
        return self.execute_query(query, tuple(params))
    
    def update_post(self, post_id: str, updates: Dict[str, Any]) -> bool:
        """
        Update a post
        
        Args:
            post_id: Post ID to update
            updates: Dictionary of fields to update
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            # Build dynamic update query
            set_clauses = []
            params = []
            
            for key, value in updates.items():
                if key in ['media_files', 'tags']:
                    value = json.dumps(value)
                set_clauses.append(f"{key} = ?")
                params.append(value)
            
            if not set_clauses:
                return True
            
            set_clauses.append("updated_at = CURRENT_TIMESTAMP")
            query = f"UPDATE posts SET {', '.join(set_clauses)} WHERE post_id = ?"
            params.append(post_id)
            
            rows_affected = self.execute_update(query, tuple(params))
            self.logger.info(f"Updated post {post_id}: {rows_affected} rows affected")
            return rows_affected > 0
            
        except Exception as e:
            self.logger.error(f"Failed to update post {post_id}: {e}")
            return False
    
    def delete_post(self, post_id: str) -> bool:
        """
        Delete a post
        
        Args:
            post_id: Post ID to delete
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            query = "DELETE FROM posts WHERE post_id = ?"
            rows_affected = self.execute_update(query, (post_id,))
            self.logger.info(f"Deleted post {post_id}: {rows_affected} rows affected")
            return rows_affected > 0
            
        except Exception as e:
            self.logger.error(f"Failed to delete post {post_id}: {e}")
            return False
    
    def get_stats(self) -> Dict[str, Any]:
        """
        Get database statistics
        
        Returns:
            Dictionary with database statistics
        """
        stats = {}
        
        # Total posts
        result = self.execute_query("SELECT COUNT(*) as count FROM posts")
        stats['total_posts'] = result[0]['count'] if result else 0
        
        # Published posts
        result = self.execute_query("SELECT COUNT(*) as count FROM posts WHERE published_on_site = TRUE")
        stats['published_posts'] = result[0]['count'] if result else 0
        
        # Posts with media
        result = self.execute_query("SELECT COUNT(*) as count FROM posts WHERE media_files != '[]'")
        stats['posts_with_media'] = result[0]['count'] if result else 0
        
        # Categories
        result = self.execute_query("SELECT category, COUNT(*) as count FROM posts WHERE category IS NOT NULL GROUP BY category")
        stats['categories'] = {row['category']: row['count'] for row in result}
        
        # Recent posts (last 30 days)
        result = self.execute_query("""
            SELECT COUNT(*) as count FROM posts 
            WHERE timestamp > strftime('%s', 'now', '-30 days') * 1000
        """)
        stats['recent_posts'] = result[0]['count'] if result else 0
        
        return stats
    
    def backup(self, backup_path: str) -> bool:
        """
        Create database backup
        
        Args:
            backup_path: Path to save backup
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            import shutil
            shutil.copy2(self.db_path, backup_path)
            self.logger.info(f"Database backed up to {backup_path}")
            return True
        except Exception as e:
            self.logger.error(f"Failed to backup database: {e}")
            return False
    
    def close(self):
        """Close database connection"""
        if hasattr(self._local, 'connection'):
            self._local.connection.close()
            delattr(self._local, 'connection')
            self.logger.info("Database connection closed")


def main():
    """Test database functionality"""
    db = DatabaseManager('test.db')
    
    # Test insert
    post_data = {
        'post_id': 'test_123',
        'timestamp': 1640995200000,
        'title': 'Test Post',
        'content': 'This is a test post',
        'media_files': ['image1.jpg', 'video1.mp4'],
        'published_on_site': True,
        'tags': ['test', 'example'],
        'category': 'test',
        'year': 2022,
        'month': 1,
        'day': 1
    }
    
    print("Inserting test post...")
    success = db.insert_post(post_data)
    print(f"Insert successful: {success}")
    
    # Test select
    print("Getting posts...")
    posts = db.get_posts(limit=10)
    print(f"Found {len(posts)} posts")
    
    # Test stats
    print("Getting stats...")
    stats = db.get_stats()
    print(f"Stats: {stats}")
    
    db.close()


if __name__ == "__main__":
    main()
