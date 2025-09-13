#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sqlite3
import json
import os
from pathlib import Path
from datetime import datetime

def create_single_post():
    """יוצר פוסט בודד לבדיקה"""
    
    conn = sqlite3.connect('dist/blog/posts.db')
    cursor = conn.cursor()
    
    # מביא את הפוסט הספציפי
    cursor.execute("""
        SELECT post_id, timestamp, title, content, media_files, published_on_site, tags, category, year, month, day
        FROM posts 
        WHERE post_id = 'fb_1756392496_-5096609498668776565'
    """)
    
    result = cursor.fetchone()
    conn.close()
    
    if not result:
        print("❌ הפוסט לא נמצא")
        return
    
    post_id, timestamp, title, content, media_files_json, published_on_site, tags, category, year, month, day = result
    
    print(f"✅ נמצא פוסט: {post_id}")
    print(f"📝 תוכן: {content[:100]}...")
    print(f"📷 מדיה: {media_files_json[:100] if media_files_json else 'אין'}...")
    
    # יוצר דף HTML
    create_html_page(post_id, timestamp, title, content, media_files_json, published_on_site, tags, category, year, month, day)

def create_html_page(post_id, timestamp, title, content, media_files_json, published_on_site, tags, category, year, month, day):
    """יוצר דף HTML לפוסט"""
    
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
            print(f"📷 נמצאו {len(media_files)} קבצי מדיה")
            
            for media_file in media_files:
                if isinstance(media_file, dict) and 'uri' in media_file:
                    file_path = media_file['uri']
                    file_name = os.path.basename(file_path)
                    print(f"📁 קובץ מדיה: {file_name}")
                    
                    # בודק אם הקובץ קיים
                    if os.path.exists(file_path):
                        print(f"✅ קובץ קיים: {file_path}")
                        
                        # יוצר תיקיית מדיה
                        media_dir = Path(f"dist/blog/media/{post_id}")
                        media_dir.mkdir(exist_ok=True)
                        
                        # מעתיק את הקובץ
                        dest_path = media_dir / file_name
                        import shutil
                        shutil.copy2(file_path, dest_path)
                        print(f"✅ הועתק ל: {dest_path}")
                        
                        # יוצר HTML למדיה
                        if file_name.lower().endswith(('.jpg', '.jpeg', '.png', '.gif', '.webp')):
                            media_html += f'<img src="../media/{post_id}/{file_name}" alt="תמונה" style="max-width: 100%; height: auto; border-radius: 10px; margin: 10px 0;">'
                        elif file_name.lower().endswith(('.mp4', '.avi', '.mov', '.wmv')):
                            media_html += f'<video controls style="max-width: 100%; height: auto; border-radius: 10px; margin: 10px 0;"><source src="../media/{post_id}/{file_name}" type="video/mp4">הדפדפן שלך לא תומך בוידיאו</video>'
                    else:
                        print(f"❌ קובץ לא קיים: {file_path}")
        except Exception as e:
            print(f"❌ שגיאה בעיבוד מדיה: {e}")
    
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
            
            <div class="media">
                {media_html}
            </div>
        </div>
        
        <div class="navigation">
            <a href="../index.html">🏠 חזרה לבלוג</a>
            <a href="../../he/index.html">🏠 לאתר הראשי</a>
        </div>
    </div>
</body>
</html>"""
    
    # שומר את הקובץ
    file_path = Path(f"dist/blog/posts/fb_{post_id}.html")
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"✅ נוצר דף: {file_path}")
    print(f"🌐 זמין ב: http://localhost:8000/blog/posts/fb_{post_id}.html")

if __name__ == "__main__":
    create_single_post()


