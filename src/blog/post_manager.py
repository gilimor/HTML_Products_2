#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Post Manager Module
===================

Manage blog posts with CRUD operations and advanced features.
"""

from typing import Dict, List, Optional, Tuple, Any
from datetime import datetime
from core.database import DatabaseManager
from core.config import ConfigManager
from utils.logger import Logger
from utils.validators import Validators


class PostManager:
    """Manage blog posts with advanced features"""
    
    def __init__(self, config_manager: Optional[ConfigManager] = None):
        self.config = config_manager or ConfigManager()
        self.logger = Logger.get_logger(__name__)
        self.validator = Validators()
        
        # Initialize database
        db_path = self.config.get('database.path', 'dist/blog/posts.db')
        self.db = DatabaseManager(db_path, self.config)
        
        # Configuration
        self.posts_per_page = self.config.get('blog.posts_per_page', 20)
        self.cache_enabled = self.config.get('blog.cache_enabled', True)
        self.cache_ttl = self.config.get('blog.cache_ttl', 3600)
        
        # Simple cache (in production, use Redis or similar)
        self._cache = {}
        self._cache_timestamps = {}
    
    def _is_cache_valid(self, key: str) -> bool:
        """Check if cache entry is still valid"""
        if not self.cache_enabled:
            return False
        
        if key not in self._cache_timestamps:
            return False
        
        age = datetime.now().timestamp() - self._cache_timestamps[key]
        return age < self.cache_ttl
    
    def _cache_get(self, key: str) -> Optional[Any]:
        """Get value from cache"""
        if self._is_cache_valid(key):
            return self._cache.get(key)
        return None
    
    def _cache_set(self, key: str, value: Any):
        """Set value in cache"""
        if self.cache_enabled:
            self._cache[key] = value
            self._cache_timestamps[key] = datetime.now().timestamp()
    
    def _cache_clear(self):
        """Clear all cache"""
        self._cache.clear()
        self._cache_timestamps.clear()
    
    def get_post(self, post_id: str) -> Optional[Dict[str, Any]]:
        """
        Get a single post by ID
        
        Args:
            post_id: Post ID
            
        Returns:
            Post data or None if not found
        """
        cache_key = f"post_{post_id}"
        cached_post = self._cache_get(cache_key)
        if cached_post:
            return cached_post
        
        post = self.db.get_post(post_id)
        if post:
            self._cache_set(cache_key, post)
        
        return post
    
    def get_posts(self, limit: int = None, offset: int = 0, 
                  category: Optional[str] = None,
                  published_only: bool = False,
                  year: Optional[int] = None,
                  month: Optional[int] = None,
                  tags: Optional[List[str]] = None) -> List[Dict[str, Any]]:
        """
        Get posts with filtering and pagination
        
        Args:
            limit: Number of posts to return
            offset: Number of posts to skip
            category: Filter by category
            published_only: Only return published posts
            year: Filter by year
            month: Filter by month
            tags: Filter by tags
            
        Returns:
            List of post dictionaries
        """
        limit = limit or self.posts_per_page
        
        # Build cache key
        cache_key = f"posts_{limit}_{offset}_{category}_{published_only}_{year}_{month}_{tags}"
        cached_posts = self._cache_get(cache_key)
        if cached_posts:
            return cached_posts
        
        # Build query
        query = "SELECT * FROM posts WHERE 1=1"
        params = []
        
        if category:
            query += " AND category = ?"
            params.append(category)
        
        if published_only:
            query += " AND published_on_site = TRUE"
        
        if year:
            query += " AND year = ?"
            params.append(year)
        
        if month:
            query += " AND month = ?"
            params.append(month)
        
        if tags:
            # Join with tags table for tag filtering
            query += """ AND post_id IN (
                SELECT pt.post_id FROM post_tags pt
                JOIN tags t ON pt.tag_id = t.id
                WHERE t.name IN ({})
            )""".format(','.join(['?' for _ in tags]))
            params.extend(tags)
        
        query += " ORDER BY timestamp DESC LIMIT ? OFFSET ?"
        params.extend([limit, offset])
        
        posts = self.db.execute_query(query, tuple(params))
        
        # Cache results
        self._cache_set(cache_key, posts)
        
        return posts
    
    def create_post(self, post_data: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """
        Create a new post
        
        Args:
            post_data: Post data dictionary
            
        Returns:
            Tuple of (success, errors)
        """
        # Validate post data
        is_valid, errors = self.validator.validate_post_data(post_data)
        if not is_valid:
            return False, errors
        
        # Generate post ID if not provided
        if not post_data.get('post_id'):
            post_data['post_id'] = f"post_{int(datetime.now().timestamp())}"
        
        # Set timestamps
        now = datetime.now()
        post_data['created_at'] = now.isoformat()
        post_data['updated_at'] = now.isoformat()
        
        # Insert into database
        success = self.db.insert_post(post_data)
        if success:
            self.logger.info(f"Created post: {post_data['post_id']}")
            self._cache_clear()  # Clear cache after modification
        else:
            self.logger.error(f"Failed to create post: {post_data['post_id']}")
        
        return success, []
    
    def update_post(self, post_id: str, updates: Dict[str, Any]) -> Tuple[bool, List[str]]:
        """
        Update an existing post
        
        Args:
            post_id: Post ID to update
            updates: Dictionary of fields to update
            
        Returns:
            Tuple of (success, errors)
        """
        # Validate updates
        if 'post_id' in updates and updates['post_id'] != post_id:
            return False, ["Cannot change post_id"]
        
        # Add update timestamp
        updates['updated_at'] = datetime.now().isoformat()
        
        # Update in database
        success = self.db.update_post(post_id, updates)
        if success:
            self.logger.info(f"Updated post: {post_id}")
            self._cache_clear()  # Clear cache after modification
        else:
            self.logger.error(f"Failed to update post: {post_id}")
        
        return success, []
    
    def delete_post(self, post_id: str) -> bool:
        """
        Delete a post
        
        Args:
            post_id: Post ID to delete
            
        Returns:
            bool: True if successful, False otherwise
        """
        success = self.db.delete_post(post_id)
        if success:
            self.logger.info(f"Deleted post: {post_id}")
            self._cache_clear()  # Clear cache after modification
        else:
            self.logger.error(f"Failed to delete post: {post_id}")
        
        return success
    
    def publish_post(self, post_id: str) -> bool:
        """
        Publish a post (make it visible on the site)
        
        Args:
            post_id: Post ID to publish
            
        Returns:
            bool: True if successful, False otherwise
        """
        return self.update_post(post_id, {'published_on_site': True})[0]
    
    def unpublish_post(self, post_id: str) -> bool:
        """
        Unpublish a post (hide it from the site)
        
        Args:
            post_id: Post ID to unpublish
            
        Returns:
            bool: True if successful, False otherwise
        """
        return self.update_post(post_id, {'published_on_site': False})[0]
    
    def get_posts_by_category(self, category: str, limit: int = None) -> List[Dict[str, Any]]:
        """
        Get posts by category
        
        Args:
            category: Category name
            limit: Maximum number of posts
            
        Returns:
            List of posts in the category
        """
        return self.get_posts(limit=limit, category=category, published_only=True)
    
    def get_posts_by_tag(self, tag: str, limit: int = None) -> List[Dict[str, Any]]:
        """
        Get posts by tag
        
        Args:
            tag: Tag name
            limit: Maximum number of posts
            
        Returns:
            List of posts with the tag
        """
        return self.get_posts(limit=limit, tags=[tag], published_only=True)
    
    def get_recent_posts(self, days: int = 30, limit: int = None) -> List[Dict[str, Any]]:
        """
        Get recent posts
        
        Args:
            days: Number of days to look back
            limit: Maximum number of posts
            
        Returns:
            List of recent posts
        """
        # Calculate timestamp for days ago
        cutoff_timestamp = int((datetime.now().timestamp() - (days * 24 * 3600)) * 1000)
        
        query = """
            SELECT * FROM posts 
            WHERE timestamp > ? AND published_on_site = TRUE
            ORDER BY timestamp DESC
        """
        
        if limit:
            query += " LIMIT ?"
            params = [cutoff_timestamp, limit]
        else:
            params = [cutoff_timestamp]
        
        return self.db.execute_query(query, tuple(params))
    
    def search_posts(self, query: str, limit: int = None) -> List[Dict[str, Any]]:
        """
        Search posts by content
        
        Args:
            query: Search query
            limit: Maximum number of results
            
        Returns:
            List of matching posts
        """
        search_query = """
            SELECT * FROM posts 
            WHERE (content LIKE ? OR title LIKE ?) AND published_on_site = TRUE
            ORDER BY timestamp DESC
        """
        
        if limit:
            search_query += " LIMIT ?"
            params = [f"%{query}%", f"%{query}%", limit]
        else:
            params = [f"%{query}%", f"%{query}%"]
        
        return self.db.execute_query(search_query, tuple(params))
    
    def get_categories(self) -> List[Dict[str, Any]]:
        """
        Get all categories with post counts
        
        Returns:
            List of categories with counts
        """
        query = """
            SELECT category, COUNT(*) as count 
            FROM posts 
            WHERE category IS NOT NULL AND published_on_site = TRUE
            GROUP BY category 
            ORDER BY count DESC
        """
        
        return self.db.execute_query(query)
    
    def get_tags(self) -> List[Dict[str, Any]]:
        """
        Get all tags with post counts
        
        Returns:
            List of tags with counts
        """
        query = """
            SELECT t.name, COUNT(pt.post_id) as count
            FROM tags t
            LEFT JOIN post_tags pt ON t.id = pt.tag_id
            LEFT JOIN posts p ON pt.post_id = p.post_id AND p.published_on_site = TRUE
            GROUP BY t.name
            HAVING count > 0
            ORDER BY count DESC
        """
        
        return self.db.execute_query(query)
    
    def get_stats(self) -> Dict[str, Any]:
        """
        Get blog statistics
        
        Returns:
            Dictionary with blog statistics
        """
        stats = self.db.get_stats()
        
        # Add additional stats
        stats['recent_posts'] = len(self.get_recent_posts(days=7))
        stats['categories'] = len(self.get_categories())
        stats['tags'] = len(self.get_tags())
        
        return stats
    
    def backup_posts(self, backup_path: str) -> bool:
        """
        Backup all posts to JSON file
        
        Args:
            backup_path: Path to save backup
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            # Get all posts
            posts = self.db.execute_query("SELECT * FROM posts ORDER BY timestamp DESC")
            
            # Save to JSON
            import json
            with open(backup_path, 'w', encoding='utf-8') as f:
                json.dump(posts, f, indent=2, ensure_ascii=False, default=str)
            
            self.logger.info(f"Backed up {len(posts)} posts to {backup_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to backup posts: {e}")
            return False
    
    def restore_posts(self, backup_path: str) -> bool:
        """
        Restore posts from JSON backup
        
        Args:
            backup_path: Path to backup file
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            import json
            with open(backup_path, 'r', encoding='utf-8') as f:
                posts = json.load(f)
            
            restored_count = 0
            for post in posts:
                if self.db.insert_post(post):
                    restored_count += 1
            
            self.logger.info(f"Restored {restored_count} posts from {backup_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to restore posts: {e}")
            return False


def main():
    """Test post manager"""
    manager = PostManager()
    
    # Test getting posts
    posts = manager.get_posts(limit=5)
    print(f"Found {len(posts)} posts")
    
    # Test getting stats
    stats = manager.get_stats()
    print(f"Blog stats: {stats}")
    
    # Test getting categories
    categories = manager.get_categories()
    print(f"Categories: {categories}")
    
    # Test getting tags
    tags = manager.get_tags()
    print(f"Tags: {tags}")


if __name__ == "__main__":
    main()
