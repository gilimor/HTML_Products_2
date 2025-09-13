#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
מערכת בלוג מתקדמת לניהול פוסטים מפייסבוק
"""

import json
import os
import re
import sqlite3
from datetime import datetime
from pathlib import Path
import shutil
from typing import Dict, List, Optional

class FacebookBlogSystem:
    def __init__(self, base_dir: str = "."):
        self.base_dir = Path(base_dir)
        self.facebook_dir = self.base_dir / "Facebook posts"
        self.blog_dir = self.base_dir / "blog"
        self.blog_dir.mkdir(exist_ok=True)
        
        # Initialize database
        self.db_path = self.blog_dir / "posts.db"
        self.init_database()
        
    def init_database(self):
        """Initialize SQLite database for post management"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS posts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                post_id TEXT UNIQUE,
                timestamp INTEGER,
                title TEXT,
                content TEXT,
                media_files TEXT,  -- JSON array of media file paths
                published_on_site BOOLEAN DEFAULT FALSE,
                tags TEXT,  -- JSON array of tags
                category TEXT,
                year INTEGER,
                month INTEGER,
                day INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
        
    def decode_unicode_escape(self, text: str) -> str:
        """Decode Unicode escape sequences in Facebook data"""
        if not text:
            return ""
        
        try:
            # Handle Unicode escape sequences
            decoded = text.encode('latin1').decode('unicode_escape')
            # Handle additional encoding
            decoded = decoded.encode('latin1').decode('utf-8')
            return decoded
        except:
            try:
                # Fallback method
                return text.encode().decode('unicode_escape')
            except:
                return text
    
    def find_facebook_data_files(self):
        """Find all Facebook data JSON files"""
        json_files = []
        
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
        
        return json_files
    
    def extract_media_paths(self, post_data: dict, facebook_folder: Path) -> List[str]:
        """Extract media file paths from post data"""
        media_files = []
        
        if "attachments" in post_data:
            for attachment in post_data["attachments"]:
                if "data" in attachment:
                    for data_item in attachment["data"]:
                        # Check for media
                        if "media" in data_item:
                            media_info = data_item["media"]
                            if "uri" in media_info:
                                # Convert Facebook path to actual file path
                                uri = media_info["uri"]
                                actual_path = self.convert_fb_path_to_actual(uri, facebook_folder)
                                if actual_path and actual_path.exists():
                                    media_files.append(str(actual_path))
        
        return media_files
    
    def convert_fb_path_to_actual(self, fb_uri: str, facebook_folder: Path) -> Optional[Path]:
        """Convert Facebook URI to actual file path"""
        if not fb_uri:
            return None
            
        # Remove Facebook prefix and find the actual file
        filename = Path(fb_uri).name
        
        # Search in media folders
        media_dir = facebook_folder / "this_profile's_activity_across_facebook" / "posts" / "media"
        if media_dir.exists():
            for media_file in media_dir.rglob(filename):
                return media_file
        
        return None
    
    def parse_facebook_posts(self):
        """Parse all Facebook posts from JSON files"""
        json_files = self.find_facebook_data_files()
        all_posts = []
        
        print(f"Found {len(json_files)} Facebook data files")
        
        for json_file in json_files:
            print(f"Processing: {json_file}")
            
            try:
                with open(json_file, 'r', encoding='utf-8') as f:
                    posts_data = json.load(f)
                
                facebook_folder = json_file.parent.parent.parent
                
                # Handle different JSON structures
                if isinstance(posts_data, list):
                    # Array of posts
                    for post in posts_data:
                        processed_post = self.process_single_post(post, facebook_folder)
                        if processed_post:
                            all_posts.append(processed_post)
                elif isinstance(posts_data, dict):
                    # Single post or structured data
                    if "photos" in posts_data:
                        # Album data
                        for photo in posts_data["photos"]:
                            processed_post = self.process_single_post(photo, facebook_folder)
                            if processed_post:
                                all_posts.append(processed_post)
                    elif "other_photos_v2" in posts_data:
                        # Uncategorized photos
                        for photo in posts_data["other_photos_v2"]:
                            processed_post = self.process_single_post(photo, facebook_folder)
                            if processed_post:
                                all_posts.append(processed_post)
                    else:
                        # Single post
                        processed_post = self.process_single_post(posts_data, facebook_folder)
                        if processed_post:
                            all_posts.append(processed_post)
                        
            except Exception as e:
                print(f"Error processing {json_file}: {e}")
        
        return all_posts
    
    def process_single_post(self, post_data: dict, facebook_folder: Path) -> Optional[dict]:
        """Process a single Facebook post"""
        try:
            # Extract basic info
            timestamp = post_data.get("timestamp", 0)
            if timestamp == 0:
                return None
                
            post_date = datetime.fromtimestamp(timestamp)
            
            # Extract title and content
            title = ""
            content = ""
            
            if "title" in post_data:
                title = self.decode_unicode_escape(post_data["title"])
            
            if "description" in post_data:
                content = self.decode_unicode_escape(post_data["description"])
            
            if "data" in post_data:
                for data_item in post_data["data"]:
                    if isinstance(data_item, dict):
                        # Look for various content fields
                        for field in ["post", "text", "content", "message"]:
                            if field in data_item and data_item[field]:
                                content = self.decode_unicode_escape(data_item[field])
                                break
                        if content:
                            break
            
            # Skip posts without meaningful content
            if not title and not content:
                return None
            
            # Extract media files
            media_files = self.extract_media_paths(post_data, facebook_folder)
            
            # Include posts with meaningful content (title or text), even without media
            if not title and not content:
                return None
            
            # Create post ID
            post_id = f"fb_{timestamp}_{hash(content[:50]) if content else hash(title[:50])}"
            
            return {
                "post_id": post_id,
                "timestamp": timestamp,
                "title": title[:200] if title else content[:100],  # Limit title length
                "content": content,
                "media_files": media_files,
                "year": post_date.year,
                "month": post_date.month,
                "day": post_date.day,
                "date_str": post_date.strftime("%Y-%m-%d"),
                "date_display": post_date.strftime("%d/%m/%Y")
            }
            
        except Exception as e:
            print(f"Error processing post: {e}")
            return None
    
    def save_posts_to_database(self, posts: List[dict]):
        """Save posts to SQLite database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        saved_count = 0
        
        for post in posts:
            try:
                cursor.execute('''
                    INSERT OR REPLACE INTO posts 
                    (post_id, timestamp, title, content, media_files, year, month, day)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    post["post_id"],
                    post["timestamp"],
                    post["title"],
                    post["content"],
                    json.dumps(post["media_files"]),
                    post["year"],
                    post["month"],
                    post["day"]
                ))
                saved_count += 1
            except Exception as e:
                print(f"Error saving post {post['post_id']}: {e}")
        
        conn.commit()
        conn.close()
        
        print(f"Saved {saved_count} posts to database")
        return saved_count
    
    def generate_blog_pages(self):
        """Generate individual blog pages for each post"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM posts ORDER BY timestamp DESC')
        posts = cursor.fetchall()
        
        # Create posts directory
        posts_dir = self.blog_dir / "posts"
        posts_dir.mkdir(exist_ok=True)
        
        generated_count = 0
        
        for post in posts:
            try:
                if len(post) >= 13:
                    post_id, timestamp, title, content, media_files_json, published, tags, category, year, month, day, date_str, created_at = post[:13]
                elif len(post) >= 11:
                    post_id, timestamp, title, content, media_files_json, published, tags, category, year, month, day = post[:11]
                else:
                    # Pad with None values if not enough columns
                    padded_post = post + [None] * (11 - len(post))
                    post_id, timestamp, title, content, media_files_json, published, tags, category, year, month, day = padded_post
                
                media_files = json.loads(media_files_json) if media_files_json else []
                
                # Copy media files to blog directory
                blog_media_files = self.copy_media_files(media_files, post_id)
                
                # Generate HTML page
                html_content = self.generate_post_html(
                    post_id, timestamp, title, content, blog_media_files, year, month, day
                )
                
                # Save HTML file
                post_file = posts_dir / f"{post_id}.html"
                with open(post_file, 'w', encoding='utf-8') as f:
                    f.write(html_content)
                
                generated_count += 1
                
            except Exception as e:
                print(f"Error generating page for post {post[0]}: {e}")
        
        conn.close()
        print(f"Generated {generated_count} blog pages")
        return generated_count
    
    def copy_media_files(self, media_files: List[str], post_id: str) -> List[str]:
        """Copy media files to blog directory and return new paths"""
        media_dir = self.blog_dir / "media" / post_id
        media_dir.mkdir(parents=True, exist_ok=True)
        
        copied_files = []
        
        for media_file in media_files:
            try:
                source_path = Path(media_file)
                if source_path.exists():
                    dest_path = media_dir / source_path.name
                    shutil.copy2(source_path, dest_path)
                    copied_files.append(f"media/{post_id}/{source_path.name}")
            except Exception as e:
                print(f"Error copying media file {media_file}: {e}")
        
        return copied_files
    
    def generate_post_html(self, post_id: str, timestamp: int, title: str, content: str, 
                          media_files: List[str], year: int, month: int, day: int) -> str:
        """Generate HTML content for a single post"""
        
        post_date = datetime.fromtimestamp(timestamp)
        
        # Generate media HTML
        media_html = ""
        for media_file in media_files:
            if media_file.lower().endswith(('.mp4', '.mov', '.avi')):
                media_html += f'''
                <div class="media-item">
                    <video controls>
                        <source src="../{media_file}" type="video/mp4">
                        הדפדפן שלך לא תומך בווידאו.
                    </video>
                </div>
                '''
            elif media_file.lower().endswith(('.jpg', '.jpeg', '.png', '.gif')):
                media_html += f'''
                <div class="media-item">
                    <img src="../{media_file}" alt="{title}" onclick="openImageModal(this.src)">
                </div>
                '''
        
        return f'''
        <!DOCTYPE html>
        <html lang="he" dir="rtl">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>{title}</title>
            <style>
                body {{
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                    line-height: 1.6;
                    color: #333;
                    margin: 0;
                    padding: 20px;
                    background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
                    min-height: 100vh;
                }}
                .container {{
                    max-width: 800px;
                    margin: 0 auto;
                    background: white;
                    padding: 30px;
                    border-radius: 15px;
                    box-shadow: 0 10px 30px rgba(0,0,0,0.1);
                }}
                .header {{
                    border-bottom: 3px solid #667eea;
                    padding-bottom: 20px;
                    margin-bottom: 30px;
                }}
                .title {{
                    color: #667eea;
                    font-size: 2em;
                    margin-bottom: 10px;
                    font-weight: bold;
                }}
                .date {{
                    color: #666;
                    font-size: 1em;
                    display: flex;
                    align-items: center;
                    gap: 10px;
                }}
                .content {{
                    font-size: 1.1em;
                    line-height: 1.8;
                    margin-bottom: 30px;
                    white-space: pre-wrap;
                }}
                .media-container {{
                    margin-top: 30px;
                }}
                .media-item {{
                    margin-bottom: 20px;
                    text-align: center;
                }}
                .media-item img {{
                    max-width: 100%;
                    height: auto;
                    border-radius: 10px;
                    box-shadow: 0 5px 15px rgba(0,0,0,0.1);
                    cursor: pointer;
                    transition: transform 0.3s ease;
                }}
                .media-item img:hover {{
                    transform: scale(1.02);
                }}
                .media-item video {{
                    max-width: 100%;
                    height: auto;
                    border-radius: 10px;
                    box-shadow: 0 5px 15px rgba(0,0,0,0.1);
                }}
                .back-link {{
                    display: inline-block;
                    background: #667eea;
                    color: white;
                    padding: 10px 20px;
                    text-decoration: none;
                    border-radius: 5px;
                    margin-bottom: 20px;
                    transition: background 0.3s ease;
                }}
                .back-link:hover {{
                    background: #5a6fd8;
                }}
                .published-marker {{
                    background: #28a745;
                    color: white;
                    padding: 5px 15px;
                    border-radius: 20px;
                    font-size: 0.9em;
                    display: inline-block;
                    margin-bottom: 20px;
                }}
                
                /* Modal for images */
                .modal {{
                    display: none;
                    position: fixed;
                    z-index: 1000;
                    left: 0;
                    top: 0;
                    width: 100%;
                    height: 100%;
                    background-color: rgba(0,0,0,0.9);
                }}
                .modal-content {{
                    margin: auto;
                    display: block;
                    width: 80%;
                    max-width: 700px;
                    max-height: 80%;
                    object-fit: contain;
                }}
                .close {{
                    position: absolute;
                    top: 15px;
                    right: 35px;
                    color: #f1f1f1;
                    font-size: 40px;
                    font-weight: bold;
                    cursor: pointer;
                }}
                .no-media-message {{
                    background: #f8f9fa;
                    color: #6c757d;
                    padding: 15px;
                    border-radius: 10px;
                    text-align: center;
                    font-style: italic;
                    margin-top: 20px;
                    border: 2px dashed #dee2e6;
                }}
            </style>
        </head>
        <body>
            <div class="container">
                <a href="../index.html" class="back-link">← חזרה לרשימת הפוסטים</a>
                
                <div class="header">
                    <h1 class="title">{title}</h1>
                    <div class="date">
                        📅 {post_date.strftime("%d/%m/%Y")} | ⏰ {post_date.strftime("%H:%M")}
                    </div>
                </div>
                
                <div class="content">{content}</div>
                
                {f'<div class="media-container">{media_html}</div>' if media_html else '<div class="no-media-message">📝 פוסט טקסט בלבד</div>'}
            </div>
            
            <!-- Modal for images -->
            <div id="imageModal" class="modal">
                <span class="close" onclick="closeImageModal()">&times;</span>
                <img class="modal-content" id="modalImage">
            </div>
            
            <script>
                function openImageModal(src) {{
                    document.getElementById('imageModal').style.display = 'block';
                    document.getElementById('modalImage').src = src;
                }}
                
                function closeImageModal() {{
                    document.getElementById('imageModal').style.display = 'none';
                }}
                
                // Close modal when clicking outside the image
                window.onclick = function(event) {{
                    var modal = document.getElementById('imageModal');
                    if (event.target == modal) {{
                        closeImageModal();
                    }}
                }}
            </script>
        </body>
        </html>
        '''
    
    def generate_navigation_page(self):
        """Generate main navigation page for the blog"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Get posts organized by year and month
        cursor.execute('''
            SELECT year, month, COUNT(*) as count 
            FROM posts 
            GROUP BY year, month 
            ORDER BY year DESC, month DESC
        ''')
        
        months_data = cursor.fetchall()
        
        # Get all posts for the main list
        cursor.execute('''
            SELECT post_id, timestamp, title, content, media_files, published_on_site, year, month, day
            FROM posts 
            ORDER BY timestamp DESC
        ''')
        
        posts = cursor.fetchall()
        
        conn.close()
        
        # Generate HTML
        html_content = self.generate_navigation_html(months_data, posts)
        
        # Save navigation page
        nav_file = self.blog_dir / "index.html"
        with open(nav_file, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print("Generated navigation page")
        return str(nav_file)
    
    def generate_navigation_html(self, months_data: List, posts: List) -> str:
        """Generate HTML for navigation page"""
        
        # Generate months navigation
        months_nav = ""
        for year, month, count in months_data:
            month_names = ["", "ינואר", "פברואר", "מרץ", "אפריל", "מאי", "יוני",
                          "יולי", "אוגוסט", "ספטמבר", "אוקטובר", "נובמבר", "דצמבר"]
            month_name = month_names[month] if month <= 12 else str(month)
            months_nav += f'''
            <div class="month-filter" onclick="filterByMonth({year}, {month})">
                {month_name} {year} ({count} פוסטים)
            </div>
            '''
        
        # Generate posts list
        posts_list = ""
        for post in posts:
            post_id, timestamp, title, content, media_files_json, published, year, month, day = post
            post_date = datetime.fromtimestamp(timestamp)
            
            # Parse media files
            media_files = json.loads(media_files_json) if media_files_json else []
            has_media = len(media_files) > 0
            
            published_badge = ""
            if published:
                published_badge = '<span class="published-badge">פורסם באתר</span>'
            
            media_badge = ""
            if has_media:
                media_badge = '<span class="media-badge">📷 עם מדיה</span>'
            else:
                media_badge = '<span class="text-badge">📝 טקסט בלבד</span>'
            
            preview = content[:150] + "..." if len(content) > 150 else content
            
            posts_list += f'''
            <div class="post-item" data-year="{year}" data-month="{month}">
                <div class="post-header">
                    <h3 class="post-title">
                        <a href="posts/{post_id}.html">{title}</a>
                    </h3>
                    <div class="post-meta">
                        📅 {post_date.strftime("%d/%m/%Y")} | ⏰ {post_date.strftime("%H:%M")}
                        {media_badge}
                        {published_badge}
                        <button class="publish-btn" onclick="togglePublished('{post_id}', this)">
                            {'בטל פרסום' if published else 'סמן כפורסם'}
                        </button>
                    </div>
                </div>
                <div class="post-preview">{preview}</div>
            </div>
            '''
        
        return f'''
        <!DOCTYPE html>
        <html lang="he" dir="rtl">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>בלוג לימור שקד - פוסטים מפייסבוק</title>
            <style>
                body {{
                    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                    line-height: 1.6;
                    color: #333;
                    margin: 0;
                    padding: 20px;
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    min-height: 100vh;
                }}
                .container {{
                    max-width: 1200px;
                    margin: 0 auto;
                    background: white;
                    padding: 30px;
                    border-radius: 20px;
                    box-shadow: 0 20px 40px rgba(0,0,0,0.1);
                }}
                .header {{
                    text-align: center;
                    margin-bottom: 40px;
                    border-bottom: 3px solid #667eea;
                    padding-bottom: 20px;
                }}
                .title {{
                    color: #667eea;
                    font-size: 2.5em;
                    margin-bottom: 10px;
                    font-weight: bold;
                }}
                .subtitle {{
                    color: #666;
                    font-size: 1.2em;
                }}
                .filters {{
                    background: #f8f9fa;
                    padding: 20px;
                    border-radius: 10px;
                    margin-bottom: 30px;
                }}
                .filters-title {{
                    font-weight: bold;
                    margin-bottom: 15px;
                    color: #667eea;
                }}
                .months-nav {{
                    display: flex;
                    flex-wrap: wrap;
                    gap: 10px;
                    margin-bottom: 20px;
                }}
                .month-filter {{
                    background: #667eea;
                    color: white;
                    padding: 8px 15px;
                    border-radius: 20px;
                    cursor: pointer;
                    font-size: 0.9em;
                    transition: background 0.3s ease;
                }}
                .month-filter:hover {{
                    background: #5a6fd8;
                }}
                .search-box {{
                    width: 100%;
                    padding: 12px;
                    border: 2px solid #ddd;
                    border-radius: 10px;
                    font-size: 1em;
                    margin-bottom: 10px;
                }}
                .filter-buttons {{
                    display: flex;
                    gap: 10px;
                    flex-wrap: wrap;
                }}
                .filter-btn {{
                    background: #28a745;
                    color: white;
                    border: none;
                    padding: 8px 15px;
                    border-radius: 5px;
                    cursor: pointer;
                    font-size: 0.9em;
                }}
                .filter-btn:hover {{
                    background: #218838;
                }}
                .posts-container {{
                    display: flex;
                    flex-direction: column;
                    gap: 20px;
                }}
                .post-item {{
                    background: #f8f9fa;
                    padding: 20px;
                    border-radius: 10px;
                    border-left: 5px solid #667eea;
                    transition: transform 0.3s ease;
                }}
                .post-item:hover {{
                    transform: translateY(-2px);
                    box-shadow: 0 5px 15px rgba(0,0,0,0.1);
                }}
                .post-header {{
                    margin-bottom: 10px;
                }}
                .post-title {{
                    margin: 0 0 10px 0;
                    font-size: 1.3em;
                }}
                .post-title a {{
                    color: #667eea;
                    text-decoration: none;
                    font-weight: bold;
                }}
                .post-title a:hover {{
                    text-decoration: underline;
                }}
                .post-meta {{
                    color: #666;
                    font-size: 0.9em;
                    display: flex;
                    align-items: center;
                    gap: 15px;
                    flex-wrap: wrap;
                }}
                .published-badge {{
                    background: #28a745;
                    color: white;
                    padding: 3px 10px;
                    border-radius: 15px;
                    font-size: 0.8em;
                }}
                .media-badge {{
                    background: #17a2b8;
                    color: white;
                    padding: 3px 10px;
                    border-radius: 15px;
                    font-size: 0.8em;
                }}
                .text-badge {{
                    background: #6c757d;
                    color: white;
                    padding: 3px 10px;
                    border-radius: 15px;
                    font-size: 0.8em;
                }}
                .publish-btn {{
                    background: #007bff;
                    color: white;
                    border: none;
                    padding: 5px 12px;
                    border-radius: 5px;
                    cursor: pointer;
                    font-size: 0.8em;
                }}
                .publish-btn:hover {{
                    background: #0056b3;
                }}
                .post-preview {{
                    color: #555;
                    line-height: 1.6;
                }}
                .stats {{
                    background: #e9ecef;
                    padding: 15px;
                    border-radius: 10px;
                    margin-bottom: 20px;
                    text-align: center;
                }}
                .hidden {{
                    display: none !important;
                }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1 class="title">🌟 בלוג לימור שקד 🌟</h1>
                    <p class="subtitle">פוסטים מפייסבוק עם תמונות וסרטונים</p>
                </div>
                
                <div class="stats">
                    📊 סה"כ {len(posts)} פוסטים | 📅 {len(months_data)} חודשים | 📝 מעודכן אוטומטית
                </div>
                
                <div class="filters">
                    <div class="filters-title">🔍 סינון וחיפוש:</div>
                    
                    <input type="text" class="search-box" id="searchBox" placeholder="חפש בתוכן הפוסטים..." onkeyup="searchPosts()">
                    
                    <div class="filter-buttons">
                        <button class="filter-btn" onclick="showAll()">הצג הכל</button>
                        <button class="filter-btn" onclick="showPublished()">פורסם באתר</button>
                        <button class="filter-btn" onclick="showUnpublished()">לא פורסם</button>
                        <button class="filter-btn" onclick="showWithMedia()">עם מדיה</button>
                        <button class="filter-btn" onclick="showTextOnly()">טקסט בלבד</button>
                        <button class="filter-btn" onclick="showCurrentYear()">השנה הנוכחית</button>
                    </div>
                    
                    <div class="filters-title" style="margin-top: 15px;">📅 סינון לפי חודש:</div>
                    <div class="months-nav">
                        {months_nav}
                    </div>
                </div>
                
                <div class="posts-container" id="postsContainer">
                    {posts_list}
                </div>
            </div>
            
            <script>
                function filterByMonth(year, month) {{
                    const posts = document.querySelectorAll('.post-item');
                    posts.forEach(post => {{
                        if (post.dataset.year == year && post.dataset.month == month) {{
                            post.classList.remove('hidden');
                        }} else {{
                            post.classList.add('hidden');
                        }}
                    }});
                }}
                
                function showAll() {{
                    const posts = document.querySelectorAll('.post-item');
                    posts.forEach(post => post.classList.remove('hidden'));
                }}
                
                function showPublished() {{
                    const posts = document.querySelectorAll('.post-item');
                    posts.forEach(post => {{
                        const badge = post.querySelector('.published-badge');
                        if (badge) {{
                            post.classList.remove('hidden');
                        }} else {{
                            post.classList.add('hidden');
                        }}
                    }});
                }}
                
                function showUnpublished() {{
                    const posts = document.querySelectorAll('.post-item');
                    posts.forEach(post => {{
                        const badge = post.querySelector('.published-badge');
                        if (!badge) {{
                            post.classList.remove('hidden');
                        }} else {{
                            post.classList.add('hidden');
                        }}
                    }});
                }}
                
                function showCurrentYear() {{
                    const currentYear = new Date().getFullYear();
                    const posts = document.querySelectorAll('.post-item');
                    posts.forEach(post => {{
                        if (post.dataset.year == currentYear) {{
                            post.classList.remove('hidden');
                        }} else {{
                            post.classList.add('hidden');
                        }}
                    }});
                }}
                
                function showWithMedia() {{
                    const posts = document.querySelectorAll('.post-item');
                    posts.forEach(post => {{
                        const mediaBadge = post.querySelector('.media-badge');
                        if (mediaBadge) {{
                            post.classList.remove('hidden');
                        }} else {{
                            post.classList.add('hidden');
                        }}
                    }});
                }}
                
                function showTextOnly() {{
                    const posts = document.querySelectorAll('.post-item');
                    posts.forEach(post => {{
                        const textBadge = post.querySelector('.text-badge');
                        if (textBadge) {{
                            post.classList.remove('hidden');
                        }} else {{
                            post.classList.add('hidden');
                        }}
                    }});
                }}
                
                function searchPosts() {{
                    const searchTerm = document.getElementById('searchBox').value.toLowerCase();
                    const posts = document.querySelectorAll('.post-item');
                    
                    posts.forEach(post => {{
                        const title = post.querySelector('.post-title').textContent.toLowerCase();
                        const preview = post.querySelector('.post-preview').textContent.toLowerCase();
                        
                        if (title.includes(searchTerm) || preview.includes(searchTerm)) {{
                            post.classList.remove('hidden');
                        }} else {{
                            post.classList.add('hidden');
                        }}
                    }});
                }}
                
                function togglePublished(postId, button) {{
                    // This would make an AJAX call to update the database
                    // For now, just toggle the UI
                    const postItem = button.closest('.post-item');
                    const badge = postItem.querySelector('.published-badge');
                    
                    if (badge) {{
                        badge.remove();
                        button.textContent = 'סמן כפורסם';
                    }} else {{
                        const meta = postItem.querySelector('.post-meta');
                        const newBadge = document.createElement('span');
                        newBadge.className = 'published-badge';
                        newBadge.textContent = 'פורסם באתר';
                        meta.insertBefore(newBadge, button);
                        button.textContent = 'בטל פרסום';
                    }}
                    
                    // Here you would make an AJAX call to update the database
                    console.log('Toggle published status for post:', postId);
                }}
            </script>
        </body>
        </html>
        '''

def main():
    """Main function to run the Facebook blog system"""
    print("🚀 מתחיל את מערכת הבלוג לפוסטים מפייסבוק...")
    
    blog_system = FacebookBlogSystem()
    
    # Parse Facebook posts
    posts = blog_system.parse_facebook_posts()
    print(f"📝 נמצאו {len(posts)} פוסטים (כולל פוסטים ללא מדיה)")
    
    if posts:
        # Save to database
        saved_count = blog_system.save_posts_to_database(posts)
        
        # Generate blog pages
        generated_count = blog_system.generate_blog_pages()
        
        # Generate navigation
        nav_file = blog_system.generate_navigation_page()
        
        print(f"✅ הבלוג מוכן!")
        print(f"📄 דף הניווט: {nav_file}")
        print(f"💾 נשמרו {saved_count} פוסטים")
        print(f"🌐 נוצרו {generated_count} דפי בלוג")
    else:
        print("❌ לא נמצאו פוסטים")

if __name__ == "__main__":
    main()
