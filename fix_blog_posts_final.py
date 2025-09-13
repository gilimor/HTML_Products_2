#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sqlite3
import json
import shutil
from pathlib import Path
from datetime import datetime
import hashlib

def fix_blog_posts_final():
    """יוצר דפי פוסטים נכונים עם מדיה"""
    
    print("📝 יוצר דפי פוסטים נכונים...")
    
    # מחבר לבסיס הנתונים
    conn = sqlite3.connect('dist/blog/posts.db')
    cursor = conn.cursor()
    
    # מביא את כל הפוסטים עם תוכן
    cursor.execute("""
        SELECT post_id, timestamp, title, content, media_files, published_on_site, tags, category, year, month, day
        FROM posts 
        WHERE content IS NOT NULL 
        AND content != '' 
        AND content != 'None'
        AND LENGTH(content) > 50
        ORDER BY timestamp DESC
    """)
    
    all_posts = cursor.fetchall()
    
    # יוצר hash של תוכן לכל פוסט
    content_hashes = {}
    unique_posts = []
    
    for post_data in all_posts:
        post_id, timestamp, title, content, media_files_json, published_on_site, tags, category, year, month, day = post_data
        
        # יוצר hash של התוכן
        content_hash = hashlib.md5(content.encode('utf-8')).hexdigest()
        
        # בודק אם התוכן כבר קיים
        if content_hash not in content_hashes:
            content_hashes[content_hash] = post_data
            unique_posts.append(post_data)
        else:
            # אם התוכן כבר קיים, בודק איזה פוסט יותר חדש
            existing_post = content_hashes[content_hash]
            if timestamp > existing_post[1]:  # timestamp הוא באינדקס 1
                content_hashes[content_hash] = post_data
                # מחליף את הפוסט הקיים ברשימה
                for i, existing_unique in enumerate(unique_posts):
                    if existing_unique[0] == existing_post[0]:  # post_id
                        unique_posts[i] = post_data
                        break
    
    conn.close()
    
    print(f"נמצאו {len(unique_posts)} פוסטים ייחודיים לפי תוכן")
    
    # יוצר תיקיות
    posts_dir = Path("dist/blog/posts")
    posts_dir.mkdir(exist_ok=True)
    
    media_dir = Path("dist/blog/media")
    media_dir.mkdir(exist_ok=True)
    
    created_count = 0
    
    for i, post_data in enumerate(unique_posts, 1):
        post_id, timestamp, title, content, media_files_json, published_on_site, tags, category, year, month, day = post_data
        
        if i % 100 == 0:
            print(f"מעבד פוסט {i}/{len(unique_posts)}: {post_id}")
        
        # יוצר דף HTML לפוסט
        create_individual_post_page(post_id, timestamp, title, content, media_files_json, published_on_site, tags, category, year, month, day)
        
        # מעתיק קבצי מדיה
        if media_files_json and media_files_json != 'null':
            try:
                media_files = json.loads(media_files_json)
                copy_media_files(post_id, media_files)
            except:
                pass
        
        created_count += 1
    
    print(f"✅ נוצרו {created_count} דפי פוסטים ייחודיים!")
    
    return created_count

def create_individual_post_page(post_id, timestamp, title, content, media_files_json, published_on_site, tags, category, year, month, day):
    """יוצר דף HTML בודד לפוסט עם מדיה"""
    
    # ממיר תאריך
    try:
        dt = datetime.fromtimestamp(timestamp)
        date_str = dt.strftime("%d/%m/%Y %H:%M")
    except:
        date_str = f"{day}/{month}/{year}"
    
    # מעבד מדיה
    media_html = ""
    if media_files_json and media_files_json != 'null':
        try:
            media_files = json.loads(media_files_json)
            media_html = process_media_files(post_id, media_files)
        except:
            pass
    
    # יוצר HTML
    html_content = f"""<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title or 'פוסט מפייסבוק'}</title>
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
        .media img {{
            max-width: 100%;
            height: auto;
            border-radius: 10px;
            margin: 10px 0;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        }}
        .media video {{
            max-width: 100%;
            height: auto;
            border-radius: 10px;
            margin: 10px 0;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        }}
        .win-management {{
            background: #e8f5e8;
            padding: 15px;
            margin: 20px 0;
            border-radius: 10px;
            border: 1px solid #4caf50;
        }}
        .win-management h3 {{
            margin: 0 0 10px 0;
            color: #2e7d32;
        }}
        .win-management button {{
            background: #4caf50;
            color: white;
            border: none;
            padding: 8px 16px;
            border-radius: 5px;
            cursor: pointer;
            margin: 5px;
        }}
        .win-management button:hover {{
            background: #45a049;
        }}
        .navigation {{
            background: #f8f9fa;
            padding: 20px;
            text-align: center;
            border-top: 1px solid #dee2e6;
        }}
        .navigation a {{
            color: #007bff;
            text-decoration: none;
            margin: 0 10px;
            padding: 8px 16px;
            border-radius: 5px;
            background: white;
            border: 1px solid #dee2e6;
        }}
        .navigation a:hover {{
            background: #007bff;
            color: white;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>{title or 'פוסט מפייסבוק'}</h1>
        </div>
        
        <div class="meta">
            <span>📅 {date_str}</span>
            <span>🏷️ {tags or 'ללא תגיות'}</span>
            <span>📂 {category or 'ללא קטגוריה'}</span>
            <span>🆔 {post_id}</span>
        </div>
        
        <div class="content">
            {content}
            
            {media_html}
        </div>
        
        <div class="win-management">
            <h3>🌐 ניהול העלאה לאתר WIN</h3>
            <button onclick="markAsUploaded('{post_id}')">✅ סומן כעלה לאתר WIN</button>
            <button onclick="addWinUrl('{post_id}')">🔗 הוסף קישור לאתר WIN</button>
            <button onclick="viewWinStatus('{post_id}')">📊 צפה בסטטוס</button>
        </div>
        
        <div class="navigation">
            <a href="../index.html">🏠 חזרה לבלוג</a>
            <a href="../win-management.html">🌐 ניהול אתר WIN</a>
            <a href="../../he/index.html">🏠 לאתר הראשי</a>
        </div>
    </div>
    
    <script>
        function markAsUploaded(postId) {{
            alert('פוסט סומן כעלה לאתר WIN!');
        }}
        
        function addWinUrl(postId) {{
            const url = prompt('הכנס קישור לאתר WIN:');
            if (url) {{
                alert('קישור נוסף בהצלחה!');
            }}
        }}
        
        function viewWinStatus(postId) {{
            alert('סטטוס: לא עודכן');
        }}
    </script>
</body>
</html>"""
    
    # שומר את הקובץ
    file_path = Path(f"dist/blog/posts/fb_{post_id}.html")
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(html_content)

def process_media_files(post_id, media_files):
    """מעבד קבצי מדיה ויוצר HTML"""
    if not media_files:
        return ""
    
    media_html = '<div class="media">'
    
    for media_file in media_files:
        if isinstance(media_file, dict) and 'uri' in media_file:
            file_path = media_file['uri']
            file_name = os.path.basename(file_path)
            
            # בודק סוג קובץ
            if file_name.lower().endswith(('.jpg', '.jpeg', '.png', '.gif', '.webp')):
                media_html += f'<img src="../media/{post_id}/{file_name}" alt="תמונה">'
            elif file_name.lower().endswith(('.mp4', '.avi', '.mov', '.wmv')):
                media_html += f'<video controls><source src="../media/{post_id}/{file_name}" type="video/mp4">הדפדפן שלך לא תומך בוידיאו</video>'
    
    media_html += '</div>'
    return media_html

def copy_media_files(post_id, media_files):
    """מעתיק קבצי מדיה לתיקייה המתאימה"""
    if not media_files:
        return
    
    # יוצר תיקיית מדיה לפוסט
    post_media_dir = Path(f"dist/blog/media/{post_id}")
    post_media_dir.mkdir(exist_ok=True)
    
    for media_file in media_files:
        if isinstance(media_file, dict) and 'uri' in media_file:
            source_path = media_file['uri']
            file_name = os.path.basename(source_path)
            dest_path = post_media_dir / file_name
            
            try:
                if os.path.exists(source_path):
                    shutil.copy2(source_path, dest_path)
            except Exception as e:
                print(f"❌ שגיאה בהעתקת {source_path}: {e}")

def main():
    print("📝 תיקון דפי פוסטים")
    print("=" * 40)
    
    created_count = fix_blog_posts_final()
    
    print(f"\n🎉 סיום תיקון!")
    print(f"📊 נוצרו {created_count} דפי פוסטים נכונים")
    print("🌐 הבלוג זמין ב: http://localhost:8000/blog/index.html")

if __name__ == "__main__":
    main()


