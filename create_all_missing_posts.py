#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
יצירת כל הפוסטים החסרים מבסיס הנתונים עם מדיה נכונה
"""

import csv
import os
import re
from pathlib import Path
from datetime import datetime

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

def create_post_html(post_id, title, post_text, media_paths, post_date, output_dir):
    """יצירת HTML לפוסט"""
    # יצירת תוכן המדיה
    media_html = ""
    if media_paths:
        for media_path in media_paths:
            if media_path['found']:
                if media_path['filename'].lower().endswith('.mp4'):
                    # סרטון
                    media_html += f'''
                <div class="media-container">
                    <video controls style="max-width: 100%; height: auto; border-radius: 10px; margin: 10px 0; box-shadow: 0 4px 8px rgba(0,0,0,0.1);">
                        <source src="{media_path['relative_path']}" type="video/mp4">
                        הדפדפן שלך אינו תומך בתג הווידאו.
                    </video>
                </div>'''
                else:
                    # תמונה
                    media_html += f'''
                <div class="media-container">
                    <img src="{media_path['relative_path']}" alt="{title}" style="max-width: 100%; height: auto; border-radius: 10px; margin: 10px 0; box-shadow: 0 4px 8px rgba(0,0,0,0.1);">
                </div>'''
    
    # HTML template
    html_content = f"""<!DOCTYPE html>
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
            font-size: 1.1em;
        }}
        .content {{
            font-size: 1.1em;
            line-height: 1.8;
            margin-bottom: 30px;
            white-space: pre-wrap;
        }}
        .media-container {{
            margin: 20px 0;
            text-align: center;
        }}
        .back-link {{
            display: inline-block;
            margin-top: 30px;
            padding: 10px 20px;
            background: #667eea;
            color: white;
            text-decoration: none;
            border-radius: 8px;
            transition: background 0.3s ease;
        }}
        .back-link:hover {{
            background: #5a67d8;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1 class="title">{title}</h1>
            <div class="date">📅 {post_date}</div>
        </div>
        <div class="content">
            <p>{post_text}</p>
        </div>
        {media_html}
        <a href="../index.html" class="back-link">← חזרה לבלוג</a>
    </div>
</body>
</html>"""
    
    return html_content

def create_all_missing_posts():
    """יצירת כל הפוסטים החסרים"""
    print("🚀 יוצר את כל הפוסטים החסרים...")
    
    # קריאת בסיס הנתונים
    with open('facebook_posts_database.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        db_posts = list(reader)
    
    print(f"📊 פוסטים בבסיס הנתונים: {len(db_posts)}")
    
    # בדיקת פוסטים קיימים
    posts_dir = Path("blog/posts")
    existing_files = set()
    for html_file in posts_dir.glob("fb_*.html"):
        match = re.match(r'fb_(\d+)_', html_file.name)
        if match:
            existing_files.add(match.group(1))
    
    print(f"📊 פוסטים קיימים: {len(existing_files)}")
    
    # יצירת פוסטים חסרים
    created_count = 0
    skipped_count = 0
    
    for i, row in enumerate(db_posts):
        post_id = row['\ufeffpost_id']
        
        # דילוג על פוסטים קיימים
        if post_id in existing_files:
            skipped_count += 1
            continue
        
        # חילוץ נתונים
        title = row['title_decoded'] or row['title'] or "פוסט חדש"
        post_text = row['post_text_decoded'] or row['post_text'] or "אין תוכן."
        post_date = row['date'] or "01/01/2025"
        
        # חיפוש מדיה
        media_paths = []
        for i in range(1, 6):  # media_url_1 עד media_url_5
            media_url = row.get(f'media_url_{i}', '')
            if media_url:
                media_filename = Path(media_url).name
                media_info = find_media_in_facebook_folders(media_filename, "Facebook posts")
                if media_info['found']:
                    media_paths.append(media_info)
        
        # יצירת HTML
        html_content = create_post_html(post_id, title, post_text, media_paths, post_date, posts_dir)
        
        # שמירת הקובץ
        filename = f"fb_{post_id}_{re.sub(r'[^\w\s-]', '', title).strip().replace(' ', '_')[:50]}.html"
        file_path = posts_dir / filename
        file_path.write_text(html_content, encoding='utf-8')
        
        created_count += 1
        
        if created_count % 100 == 0:
            print(f"  ✅ נוצרו {created_count} פוסטים...")
    
    print(f"\n📊 תוצאות:")
    print(f"  - פוסטים שנוצרו: {created_count}")
    print(f"  - פוסטים שדולגו: {skipped_count}")
    print(f"  - סה\"כ פוסטים: {created_count + skipped_count}")

if __name__ == "__main__":
    create_all_missing_posts()

