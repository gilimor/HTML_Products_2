#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
HTML Generator Module
=====================

Generate HTML pages for blog posts and index.
"""

import os
from pathlib import Path
from typing import Dict, List, Optional, Any
from datetime import datetime
from core.config import ConfigManager
from utils.logger import Logger
from utils.helpers import Helpers


class HTMLGenerator:
    """Generate HTML pages for blog posts"""
    
    def __init__(self, config_manager: Optional[ConfigManager] = None):
        self.config = config_manager or ConfigManager()
        self.logger = Logger.get_logger(__name__)
        self.helpers = Helpers()
        
        # Set up paths
        self.base_dir = Path(self.config.get('blog.base_dir', '.'))
        self.blog_dir = self.base_dir / "dist" / "blog"
        self.posts_dir = self.blog_dir / "posts"
        self.media_dir = self.blog_dir / "media"
        
        # Ensure directories exist
        self.posts_dir.mkdir(parents=True, exist_ok=True)
        self.media_dir.mkdir(parents=True, exist_ok=True)
    
    def generate_post_html(self, post: Dict[str, Any]) -> str:
        """
        Generate HTML for a single post
        
        Args:
            post: Post data dictionary
            
        Returns:
            HTML content string
        """
        # Extract post data
        post_id = post.get('post_id', '')
        title = post.get('title', '')
        content = post.get('content', '')
        timestamp = post.get('timestamp', 0)
        media_files = post.get('media_files', [])
        tags = post.get('tags', []) or []
        category = post.get('category', '')
        
        # Format timestamp
        dt = self.helpers.timestamp_to_datetime(timestamp)
        formatted_date = self.helpers.format_datetime(dt, '%Y-%m-%d %H:%M') if dt else ''
        
        # Generate media HTML
        media_html = self._generate_media_html(media_files)
        
        # Generate tags HTML
        tags_html = self._generate_tags_html(tags)
        
        # Generate HTML
        html = f"""<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - בלוג לימור שקד</title>
    <meta name="description" content="{self._truncate_text(content, 160)}">
    <meta name="keywords" content="{', '.join(tags)}">
    <style>
        {self._get_post_styles()}
    </style>
</head>
<body>
    <div class="container">
        <header class="post-header">
            <h1 class="post-title">{title}</h1>
            <div class="post-meta">
                <span class="post-date">{formatted_date}</span>
                {f'<span class="post-category">{category}</span>' if category else ''}
            </div>
        </header>
        
        <main class="post-content">
            <div class="post-text">
                {self._format_content(content)}
            </div>
            
            {media_html}
        </main>
        
        <footer class="post-footer">
            {tags_html}
            <div class="post-navigation">
                <a href="../index.html" class="back-link">← חזרה לבלוג</a>
            </div>
        </footer>
    </div>
</body>
</html>"""
        
        return html
    
    def generate_blog_index_html(self, posts: List[Dict[str, Any]], 
                                page: int = 1, total_pages: int = 1) -> str:
        """
        Generate HTML for blog index page
        
        Args:
            posts: List of post data
            page: Current page number
            total_pages: Total number of pages
            
        Returns:
            HTML content string
        """
        # Generate posts HTML
        posts_html = ""
        for post in posts:
            posts_html += self._generate_post_preview_html(post)
        
        # Generate pagination HTML
        pagination_html = self._generate_pagination_html(page, total_pages)
        
        # Generate HTML
        html = f"""<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>בלוג לימור שקד - קוסמטיקה מתקדמת</title>
    <meta name="description" content="בלוג קוסמטיקה מתקדמת עם טיפים, מוצרים והמלצות מלימור שקד">
    <meta name="keywords" content="קוסמטיקה, יופי, טיפוח, עור, לימור שקד">
    <style>
        {self._get_index_styles()}
    </style>
</head>
<body>
    <div class="container">
        <header class="blog-header">
            <h1>בלוג לימור שקד</h1>
            <p class="blog-subtitle">קוסמטיקה מתקדמת וטיפוח עור</p>
        </header>
        
        <main class="blog-content">
            <div class="posts-grid">
                {posts_html}
            </div>
            
            {pagination_html}
        </main>
        
        <footer class="blog-footer">
            <p>&copy; 2025 לימור שקד. כל הזכויות שמורות.</p>
        </footer>
    </div>
</body>
</html>"""
        
        return html
    
    def _generate_media_html(self, media_files: List[str]) -> str:
        """Generate HTML for media files"""
        if not media_files:
            return ""
        
        media_html = '<div class="post-media">'
        
        for media_file in media_files:
            if self.helpers.is_image_file(media_file):
                media_html += f'<img src="{media_file}" alt="תמונה" class="post-image">'
            elif self.helpers.is_video_file(media_file):
                media_html += f'<video controls class="post-video"><source src="{media_file}" type="video/mp4"></video>'
        
        media_html += '</div>'
        return media_html
    
    def _generate_tags_html(self, tags: List[str]) -> str:
        """Generate HTML for tags"""
        if not tags:
            return ""
        
        tags_html = '<div class="post-tags">'
        for tag in tags:
            tags_html += f'<span class="tag">{tag}</span>'
        tags_html += '</div>'
        
        return tags_html
    
    def _generate_post_preview_html(self, post: Dict[str, Any]) -> str:
        """Generate HTML for post preview in index"""
        # Extract post data
        post_data = self._extract_post_preview_data(post)
        
        # Generate HTML components
        preview_image = self._generate_preview_image(post_data['media_files'])
        tags_html = self._generate_tags_html(post_data['tags'])
        
        return self._build_post_preview_html(post_data, preview_image, tags_html)
    
    def _extract_post_preview_data(self, post: Dict[str, Any]) -> Dict[str, Any]:
        """Extract data needed for post preview"""
        post_id = post.get('post_id', '')
        title = post.get('title', '')
        content = post.get('content', '')
        timestamp = post.get('timestamp', 0)
        media_files = post.get('media_files', [])
        tags = post.get('tags', []) or []
        category = post.get('category', '')
        
        # Format timestamp
        dt = self.helpers.timestamp_to_datetime(timestamp)
        formatted_date = self.helpers.format_datetime(dt, '%Y-%m-%d') if dt else ''
        
        # Truncate content
        preview_content = self.helpers.truncate_text(content, 200)
        
        return {
            'post_id': post_id,
            'title': title,
            'preview_content': preview_content,
            'formatted_date': formatted_date,
            'category': category,
            'media_files': media_files,
            'tags': tags
        }
    
    def _generate_preview_image(self, media_files: List[str]) -> str:
        """Generate preview image HTML"""
        for media_file in media_files:
            if self.helpers.is_image_file(media_file):
                return f'<img src="{media_file}" alt="תמונה" class="preview-image">'
        return ""
    
    def _generate_tags_html(self, tags: List[str]) -> str:
        """Generate tags HTML"""
        if not tags:
            return ""
        
        tags_html = ""
        for tag in tags[:3]:  # Show only first 3 tags
            tags_html += f'<span class="tag">{tag}</span>'
        return tags_html
    
    def _build_post_preview_html(self, post_data: Dict[str, Any], preview_image: str, tags_html: str) -> str:
        """Build the complete post preview HTML"""
        category_html = f'<span class="post-category">{post_data["category"]}</span>' if post_data['category'] else ''
        
        return f"""
        <article class="post-preview">
            <a href="posts/{post_data['post_id']}.html" class="post-link">
                {preview_image}
                <div class="post-preview-content">
                    <h2 class="post-preview-title">{post_data['title']}</h2>
                    <p class="post-preview-text">{post_data['preview_content']}</p>
                    <div class="post-preview-meta">
                        <span class="post-date">{post_data['formatted_date']}</span>
                        {category_html}
                    </div>
                    <div class="post-tags">
                        {tags_html}
                    </div>
                </div>
            </a>
        </article>"""
    
    def _generate_pagination_html(self, page: int, total_pages: int) -> str:
        """Generate HTML for pagination"""
        if total_pages <= 1:
            return ""
        
        pagination_html = '<div class="pagination">'
        
        # Add previous page link
        pagination_html += self._generate_previous_page_link(page)
        
        # Add page numbers
        pagination_html += self._generate_page_numbers(page, total_pages)
        
        # Add next page link
        pagination_html += self._generate_next_page_link(page, total_pages)
        
        pagination_html += '</div>'
        return pagination_html
    
    def _generate_previous_page_link(self, page: int) -> str:
        """Generate previous page link"""
        if page <= 1:
            return ""
        
        prev_page = page - 1
        if prev_page == 1:
            return '<a href="index.html" class="page-link">← הקודם</a>'
        else:
            return f'<a href="index_{prev_page}.html" class="page-link">← הקודם</a>'
    
    def _generate_page_numbers(self, page: int, total_pages: int) -> str:
        """Generate page number links"""
        page_numbers = ""
        for p in range(1, total_pages + 1):
            if p == page:
                page_numbers += f'<span class="page-link current">{p}</span>'
            elif p == 1:
                page_numbers += f'<a href="index.html" class="page-link">{p}</a>'
            else:
                page_numbers += f'<a href="index_{p}.html" class="page-link">{p}</a>'
        return page_numbers
    
    def _generate_next_page_link(self, page: int, total_pages: int) -> str:
        """Generate next page link"""
        if page >= total_pages:
            return ""
        
        next_page = page + 1
        return f'<a href="index_{next_page}.html" class="page-link">הבא →</a>'
    
    def _format_content(self, content: str) -> str:
        """Format post content for HTML display"""
        # Convert line breaks to HTML
        content = content.replace('\n', '<br>')
        
        # Convert URLs to links
        import re
        url_pattern = r'https?://[^\s]+'
        content = re.sub(url_pattern, r'<a href="\g<0>" target="_blank">\g<0></a>', content)
        
        return content
    
    def _truncate_text(self, text: str, max_length: int) -> str:
        """Truncate text to specified length"""
        return self.helpers.truncate_text(text, max_length)
    
    def _get_post_styles(self) -> str:
        """Get CSS styles for post pages"""
        return """
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            direction: rtl;
        }
        .container {
            max-width: 800px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            overflow: hidden;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        }
        .post-header {
            padding: 40px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
        }
        .post-title {
            font-size: 2.5em;
            margin: 0 0 20px 0;
            font-weight: 300;
        }
        .post-meta {
            display: flex;
            gap: 20px;
            font-size: 1.1em;
            opacity: 0.9;
        }
        .post-content {
            padding: 40px;
        }
        .post-text {
            font-size: 1.2em;
            line-height: 1.8;
            margin-bottom: 30px;
        }
        .post-media {
            margin: 30px 0;
        }
        .post-image, .post-video {
            max-width: 100%;
            height: auto;
            border-radius: 10px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }
        .post-tags {
            display: flex;
            gap: 10px;
            flex-wrap: wrap;
            margin: 20px 0;
        }
        .tag {
            background: #f0f0f0;
            padding: 5px 15px;
            border-radius: 20px;
            font-size: 0.9em;
        }
        .post-footer {
            padding: 20px 40px;
            background: #f8f9fa;
            border-top: 1px solid #e9ecef;
        }
        .back-link {
            color: #667eea;
            text-decoration: none;
            font-weight: 500;
        }
        .back-link:hover {
            text-decoration: underline;
        }
        """
    
    def _get_index_styles(self) -> str:
        """Get CSS styles for index page"""
        return """
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            direction: rtl;
        }
        .container {
            max-width: 1200px;
            margin: 0 auto;
        }
        .blog-header {
            background: white;
            padding: 40px;
            border-radius: 15px;
            margin-bottom: 20px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
            text-align: center;
        }
        .blog-header h1 {
            font-size: 3em;
            margin: 0 0 10px 0;
            font-weight: 300;
            color: #333;
        }
        .blog-subtitle {
            font-size: 1.2em;
            color: #666;
            margin: 0;
        }
        .posts-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
            gap: 20px;
            margin-bottom: 40px;
        }
        .post-preview {
            background: white;
            border-radius: 15px;
            overflow: hidden;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
            transition: transform 0.3s ease;
        }
        .post-preview:hover {
            transform: translateY(-5px);
        }
        .post-link {
            text-decoration: none;
            color: inherit;
            display: block;
        }
        .preview-image {
            width: 100%;
            height: 200px;
            object-fit: cover;
        }
        .post-preview-content {
            padding: 20px;
        }
        .post-preview-title {
            font-size: 1.5em;
            margin: 0 0 15px 0;
            color: #333;
        }
        .post-preview-text {
            color: #666;
            line-height: 1.6;
            margin: 0 0 15px 0;
        }
        .post-preview-meta {
            display: flex;
            gap: 15px;
            font-size: 0.9em;
            color: #999;
            margin-bottom: 15px;
        }
        .post-tags {
            display: flex;
            gap: 8px;
            flex-wrap: wrap;
        }
        .tag {
            background: #f0f0f0;
            padding: 3px 12px;
            border-radius: 15px;
            font-size: 0.8em;
            color: #666;
        }
        .pagination {
            display: flex;
            justify-content: center;
            gap: 10px;
            margin: 40px 0;
        }
        .page-link {
            padding: 10px 15px;
            background: white;
            color: #667eea;
            text-decoration: none;
            border-radius: 8px;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }
        .page-link:hover {
            background: #667eea;
            color: white;
        }
        .page-link.current {
            background: #667eea;
            color: white;
        }
        .blog-footer {
            text-align: center;
            color: white;
            margin-top: 40px;
        }
        """
    
    def save_post_html(self, post: Dict[str, Any]) -> bool:
        """
        Save post HTML to file
        
        Args:
            post: Post data dictionary
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            post_id = post.get('post_id', '')
            if not post_id:
                self.logger.error("No post_id provided")
                return False
            
            html_content = self.generate_post_html(post)
            file_path = self.posts_dir / f"{post_id}.html"
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            self.logger.info(f"Saved post HTML: {file_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to save post HTML: {e}")
            return False
    
    def save_blog_index_html(self, posts: List[Dict[str, Any]], 
                            page: int = 1, total_pages: int = 1) -> bool:
        """
        Save blog index HTML to file
        
        Args:
            posts: List of post data
            page: Current page number
            total_pages: Total number of pages
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            html_content = self.generate_blog_index_html(posts, page, total_pages)
            
            if page == 1:
                file_path = self.blog_dir / "index.html"
            else:
                file_path = self.blog_dir / f"index_{page}.html"
            
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            self.logger.info(f"Saved blog index HTML: {file_path}")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to save blog index HTML: {e}")
            return False


def main():
    """Test HTML generator"""
    generator = HTMLGenerator()
    
    # Test post data
    test_post = {
        'post_id': 'test_123',
        'title': 'טסט פוסט',
        'content': 'זהו פוסט טסט לבדיקת יצירת HTML',
        'timestamp': 1640995200000,
        'media_files': [],
        'tags': ['טסט', 'דוגמה'],
        'category': 'כללי'
    }
    
    # Generate HTML
    html = generator.generate_post_html(test_post)
    print("Generated post HTML:")
    print(html[:200] + "...")


if __name__ == "__main__":
    main()
