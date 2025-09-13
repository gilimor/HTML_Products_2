#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
יצירת פוסטים חסרים - תיקון סופי
"""

import sqlite3
import os
import json
from pathlib import Path
from datetime import datetime

def create_missing_posts():
    print("🔧 יצירת פוסטים חסרים - תיקון סופי")
    print("=" * 50)
    
    # חיבור לבסיס הנתונים
    db_path = "dist/blog/posts.db"
    if not os.path.exists(db_path):
        print("❌ בסיס הנתונים לא נמצא!")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # קבלת כל הפוסטים
    cursor.execute("SELECT post_id, title, content, media_files, timestamp FROM posts ORDER BY timestamp DESC")
    all_posts = cursor.fetchall()
    
    print(f"📊 סה\"כ פוסטים במסד: {len(all_posts):,}")
    
    # בדיקת קבצי HTML קיימים
    posts_dir = Path("dist/blog/posts")
    existing_html = set()
    if posts_dir.exists():
        for html_file in posts_dir.glob("*.html"):
            existing_html.add(html_file.stem)
    
    print(f"📁 קבצי HTML קיימים: {len(existing_html):,}")
    
    # זיהוי פוסטים חסרים
    missing_posts = []
    for post_id, title, content, media_files, timestamp in all_posts:
        if post_id not in existing_html:
            missing_posts.append((post_id, title, content, media_files, timestamp))
    
    print(f"❌ פוסטים חסרים: {len(missing_posts):,}")
    
    if not missing_posts:
        print("✅ כל הפוסטים קיימים!")
        conn.close()
        return
    
    # יצירת הפוסטים החסרים
    created_count = 0
    for i, (post_id, title, content, media_files, timestamp) in enumerate(missing_posts):
        if i % 100 == 0:
            print(f"📝 יוצר פוסט {i+1}/{len(missing_posts)}...")
        
        # המרת timestamp לתאריך
        try:
            dt = datetime.fromtimestamp(timestamp)
            date_str = dt.strftime("%d/%m/%Y")
        except:
            date_str = "תאריך לא ידוע"
        
        # עיבוד מדיה
        media_html = ""
        if media_files:
            try:
                media_list = json.loads(media_files)
                if media_list:
                    media_html = '<div class="media">\n'
                    for media_file in media_list:
                        if media_file.lower().endswith(('.mp4', '.avi', '.mov', '.wmv')):
                            media_html += f'<video controls style="max-width: 100%; height: auto;"><source src="../media/{post_id}/{media_file}" type="video/mp4">הדפדפן שלך לא תומך בוידאו.</video>\n'
                        elif media_file.lower().endswith(('.jpg', '.jpeg', '.png', '.gif', '.webp')):
                            media_html += f'<img src="../media/{post_id}/{media_file}" alt="תמונה" style="max-width: 100%; height: auto;">\n'
                    media_html += '</div>\n'
            except:
                pass
        
        # יצירת HTML
        html_content = f'''<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title[:50]}... - בלוג לימור שקד</title>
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
            padding: 30px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        }}
        .post-header {{
            border-bottom: 2px solid #f0f0f0;
            padding-bottom: 20px;
            margin-bottom: 20px;
        }}
        .post-title {{
            color: #333;
            font-size: 1.8em;
            margin: 0 0 10px 0;
        }}
        .post-date {{
            color: #666;
            font-size: 1.1em;
        }}
        .post-content {{
            line-height: 1.8;
            font-size: 1.1em;
            color: #444;
            margin-bottom: 20px;
        }}
        .media {{
            margin: 20px 0;
            text-align: center;
        }}
        .media video, .media img {{
            border-radius: 10px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }}
        .back-link {{
            display: inline-block;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 10px 20px;
            text-decoration: none;
            border-radius: 25px;
            margin-top: 20px;
            transition: transform 0.3s ease;
        }}
        .back-link:hover {{
            transform: translateY(-2px);
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="post-header">
            <h1 class="post-title">{title}</h1>
            <div class="post-date">📅 {date_str}</div>
        </div>
        
        <div class="post-content">
            {content.replace(chr(10), '<br>')}
        </div>
        
        {media_html}
        
        <a href="../index.html" class="back-link">← חזרה לבלוג</a>
    </div>
</body>
</html>'''
        
        # שמירת הקובץ
        html_file = posts_dir / f"{post_id}.html"
        try:
            with open(html_file, 'w', encoding='utf-8') as f:
                f.write(html_content)
            created_count += 1
        except Exception as e:
            print(f"❌ שגיאה ביצירת {post_id}: {e}")
    
    conn.close()
    
    print(f"\n✅ הושלם! נוצרו {created_count} פוסטים חדשים")
    print(f"📊 סה\"כ קבצי HTML: {len(existing_html) + created_count:,}")

if __name__ == "__main__":
    create_missing_posts()
