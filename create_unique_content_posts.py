#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sqlite3
import json
import shutil
from pathlib import Path
from datetime import datetime
import hashlib

def create_unique_content_posts():
    """יוצר דפי פוסטים ייחודיים לפי תוכן הטקסט"""
    
    print("📝 יצירת דפי פוסטים ייחודיים לפי תוכן...")
    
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
    conn.close()
    
    print(f"נמצאו {len(all_posts)} פוסטים עם תוכן")
    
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
    
    print(f"נמצאו {len(unique_posts)} פוסטים ייחודיים לפי תוכן")
    
    # יוצר תיקיית פוסטים
    posts_dir = Path("dist/blog/posts")
    posts_dir.mkdir(exist_ok=True)
    
    # יוצר תיקיית מדיה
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
    
    # יוצר דף בלוג ראשי
    create_blog_index(unique_posts)
    
    return created_count

def create_individual_post_page(post_id, timestamp, title, content, media_files_json, published_on_site, tags, category, year, month, day):
    """יוצר דף HTML בודד לפוסט"""
    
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
        }}
        .media video {{
            max-width: 100%;
            height: auto;
            border-radius: 10px;
            margin: 10px 0;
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
        
        <div class="navigation">
            <a href="../index.html">🏠 חזרה לבלוג</a>
            <a href="../../he/index.html">🌐 לאתר הראשי</a>
        </div>
    </div>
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

def create_blog_index(posts):
    """יוצר דף בלוג ראשי"""
    
    # יוצר רשימת פוסטים
    posts_html = ""
    for post_data in posts:
        post_id, timestamp, title, content, media_files_json, published_on_site, tags, category, year, month, day = post_data
        
        # ממיר תאריך
        try:
            dt = datetime.fromtimestamp(timestamp)
            date_str = dt.strftime("%d/%m/%Y")
        except:
            date_str = f"{day}/{month}/{year}"
        
        # בודק אם יש מדיה
        has_media = "📷" if media_files_json and media_files_json != 'null' else ""
        
        posts_html += f"""
        <div class="post-item">
            <h3><a href="posts/fb_{post_id}.html">{title or 'פוסט מפייסבוק'}</a></h3>
            <div class="post-meta">
                <span>📅 {date_str}</span>
                <span>🏷️ {tags or 'ללא תגיות'}</span>
                <span>📂 {category or 'ללא קטגוריה'}</span>
                {has_media}
            </div>
            <div class="post-preview">
                {content[:200]}{'...' if len(content) > 200 else ''}
            </div>
        </div>
        """
    
    # יוצר HTML מלא
    html_content = f"""<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>בלוג פייסבוק - לימור שקד</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
            overflow: hidden;
        }}
        .header {{
            background: linear-gradient(135deg, #ff6b6b, #ee5a24);
            color: white;
            padding: 30px;
            text-align: center;
        }}
        .header h1 {{
            margin: 0;
            font-size: 32px;
        }}
        .header p {{
            margin: 10px 0 0 0;
            font-size: 18px;
            opacity: 0.9;
        }}
        .stats {{
            background: #f8f9fa;
            padding: 20px;
            text-align: center;
            border-bottom: 1px solid #dee2e6;
        }}
        .stats span {{
            margin: 0 20px;
            font-size: 16px;
            color: #6c757d;
        }}
        .posts {{
            padding: 30px;
        }}
        .post-item {{
            background: #f8f9fa;
            margin: 20px 0;
            padding: 20px;
            border-radius: 10px;
            border-right: 4px solid #007bff;
        }}
        .post-item h3 {{
            margin: 0 0 10px 0;
            color: #333;
        }}
        .post-item h3 a {{
            color: #007bff;
            text-decoration: none;
        }}
        .post-item h3 a:hover {{
            text-decoration: underline;
        }}
        .post-meta {{
            margin: 10px 0;
            color: #6c757d;
        }}
        .post-meta span {{
            margin-left: 15px;
        }}
        .post-preview {{
            margin: 15px 0;
            line-height: 1.6;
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
            <h1>📱 בלוג פייסבוק - לימור שקד</h1>
            <p>כל הפוסטים מפייסבוק במקום אחד - ייחודיים לפי תוכן</p>
        </div>
        
        <div class="stats">
            <span>📊 {len(posts)} פוסטים ייחודיים לפי תוכן</span>
            <span>📅 מעודכן: {datetime.now().strftime('%d/%m/%Y %H:%M')}</span>
        </div>
        
        <div class="posts">
            {posts_html}
        </div>
        
        <div class="navigation">
            <a href="../he/index.html">🌐 לאתר הראשי</a>
        </div>
    </div>
</body>
</html>"""
    
    # שומר את הקובץ
    with open("dist/blog/index.html", 'w', encoding='utf-8') as f:
        f.write(html_content)

def main():
    print("📝 יצירת בלוג עם פוסטים ייחודיים לפי תוכן")
    print("=" * 60)
    
    created_count = create_unique_content_posts()
    
    print(f"\n🎉 סיום יצירת הבלוג!")
    print(f"📊 נוצרו {created_count} פוסטים ייחודיים לפי תוכן")
    print("🌐 הבלוג זמין ב: http://localhost:8000/blog/index.html")

if __name__ == "__main__":
    main()


