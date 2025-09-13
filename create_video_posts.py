#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
יצירת פוסטים לסרטונים
"""

import csv
import os
import re
from pathlib import Path

def find_media_in_facebook_folders(media_filename, facebook_base_dir):
    """חיפוש מדיה בתיקיות הפייסבוק"""
    for root, dirs, files in os.walk(facebook_base_dir):
        for file in files:
            if media_filename in file or file in media_filename:
                full_path = os.path.join(root, file)
                relative_path = f"../../{full_path.replace(os.sep, '/')}"
                return {
                    'filename': file,
                    'path': full_path,
                    'relative_path': relative_path,
                    'found': True
                }
    
    return {
        'filename': media_filename,
        'path': None,
        'relative_path': None,
        'found': False
    }

def create_video_post_html(post_data, media_info):
    """יצירת HTML לפוסט עם סרטון"""
    post_id = post_data['post_id']
    title = post_data['title']
    text = post_data['text']
    media_path = media_info['relative_path']
    
    html_content = f"""<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }}
        .container {{
            max-width: 800px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
            overflow: hidden;
        }}
        .header {{
            background: linear-gradient(135deg, #ff6b6b, #ee5a24);
            color: white;
            padding: 20px;
            text-align: center;
        }}
        .header h1 {{
            margin: 0;
            font-size: 24px;
        }}
        .meta {{
            background: #f8f9fa;
            padding: 15px 20px;
            border-bottom: 1px solid #dee2e6;
        }}
        .meta span {{
            margin-left: 15px;
            color: #6c757d;
        }}
        .content {{
            padding: 30px;
            line-height: 1.8;
            font-size: 16px;
        }}
        .media {{
            margin: 20px 0;
        }}
        .media-item {{
            margin: 15px 0;
            padding: 15px;
            background: #f8f9fa;
            border-radius: 10px;
        }}
        .media video {{
            max-width: 100%;
            height: auto;
            border-radius: 10px;
            margin: 10px 0;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        }}
        .navigation {{
            background: #f8f9fa;
            padding: 20px;
            text-align: center;
            border-top: 1px solid #dee2e6;
        }}
        .nav-link {{
            display: inline-block;
            padding: 10px 20px;
            background: #667eea;
            color: white;
            text-decoration: none;
            border-radius: 25px;
            margin: 0 10px;
            transition: all 0.3s ease;
        }}
        .nav-link:hover {{
            background: #5a6fd8;
            transform: translateY(-2px);
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>{title}</h1>
        </div>
        
        <div class="meta">
            <span>📅 פוסט ID: {post_id}</span>
            <span>🎬 סרטון</span>
        </div>
        
        <div class="content">
            <div class="media">
                <div class="media-item">
                    <video controls style="max-width: 100%; height: auto; border-radius: 10px; margin: 10px 0; box-shadow: 0 4px 8px rgba(0,0,0,0.1);">
                        <source src="{media_path}" type="video/mp4">
                        הדפדפן שלך לא תומך בווידאו.
                    </video>
                </div>
            </div>
            
            <div class="post-text">
                {text}
            </div>
        </div>
        
        <div class="navigation">
            <a href="../index.html" class="nav-link">← חזרה לבלוג</a>
            <a href="../../he/index.html" class="nav-link">🏠 לאתר הראשי</a>
        </div>
    </div>
</body>
</html>"""
    
    return html_content

def create_video_posts():
    """יצירת פוסטים לסרטונים"""
    print("🎬 יוצר פוסטים לסרטונים...")
    
    blog_posts_dir = Path("blog/posts")
    created_count = 0
    
    with open('facebook_posts_database.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        
        for row in reader:
            # בדיקה אם יש סרטון
            has_video = False
            video_urls = []
            
            for i in range(1, 6):
                url = row.get(f'media_url_{i}', '').strip()
                if url and '.mp4' in url:
                    has_video = True
                    video_urls.append(url)
            
            if has_video:
                post_id = row.get('post_id', '').strip()
                if not post_id:
                    continue
                
                # בדיקה אם הפוסט כבר קיים
                existing_files = list(blog_posts_dir.glob(f"fb_{post_id}*.html"))
                if existing_files:
                    continue
                
                # חיפוש הסרטון
                video_filename = os.path.basename(video_urls[0])
                media_info = find_media_in_facebook_folders(video_filename, "Facebook posts")
                
                if media_info['found']:
                    # יצירת הפוסט
                    post_data = {
                        'post_id': post_id,
                        'title': row.get('title_decoded', '') or row.get('title', ''),
                        'text': row.get('post_text_decoded', '') or row.get('post_text', '')
                    }
                    
                    html_content = create_video_post_html(post_data, media_info)
                    
                    # כתיבת הקובץ
                    filename = f"fb_{post_id}_{video_filename.replace('.mp4', '')}.html"
                    file_path = blog_posts_dir / filename
                    
                    with open(file_path, 'w', encoding='utf-8') as f:
                        f.write(html_content)
                    
                    created_count += 1
                    print(f"   ✅ נוצר: {filename}")
    
    print(f"\n📊 תוצאות:")
    print(f"   - פוסטים שנוצרו: {created_count}")
    print(f"   ✅ יצירת פוסטי סרטונים הושלמה!")

if __name__ == "__main__":
    create_video_posts()

