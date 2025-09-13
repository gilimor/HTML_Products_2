#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sqlite3
import json
import os
from pathlib import Path

def get_latest_posts():
    """מביא את 5 הפוסטים האחרונים"""
    conn = sqlite3.connect('dist/blog/posts.db')
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT post_id, timestamp, title, content, media_files, published_on_site, tags, category, year, month, day
        FROM posts 
        WHERE content IS NOT NULL 
        AND content != '' 
        AND content != 'None'
        AND LENGTH(content) > 50
        ORDER BY timestamp DESC
        LIMIT 5
    """)
    
    posts = cursor.fetchall()
    conn.close()
    return posts

def create_blog_index():
    """יוצר דף בלוג ראשי עם הפוסטים החדשים"""
    posts = get_latest_posts()
    
    # יוצר HTML
    html_content = f"""<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>בלוג פייסבוק - לימור שקד</title>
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
            max-width: 1000px;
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
        .posts-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 30px;
            margin-top: 30px;
        }}
        .post-card {{
            background: #f8f9fa;
            border-radius: 15px;
            padding: 25px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
            border: 2px solid transparent;
        }}
        .post-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 15px 30px rgba(0,0,0,0.15);
            border-color: #667eea;
        }}
        .post-title {{
            color: #667eea;
            font-size: 1.4em;
            margin-bottom: 15px;
            font-weight: bold;
            line-height: 1.3;
        }}
        .post-date {{
            color: #666;
            font-size: 0.9em;
            margin-bottom: 15px;
        }}
        .post-preview {{
            color: #555;
            line-height: 1.6;
            margin-bottom: 20px;
            display: -webkit-box;
            -webkit-line-clamp: 4;
            -webkit-box-orient: vertical;
            overflow: hidden;
        }}
        .post-link {{
            display: inline-block;
            background: #667eea;
            color: white;
            padding: 8px 16px;
            text-decoration: none;
            border-radius: 5px;
            font-size: 0.9em;
            transition: background 0.3s ease;
        }}
        .post-link:hover {{
            background: #5a6fd8;
        }}
        .media-indicator {{
            display: inline-block;
            background: #28a745;
            color: white;
            padding: 4px 8px;
            border-radius: 3px;
            font-size: 0.8em;
            margin-left: 10px;
        }}
        .stats {{
            text-align: center;
            margin-bottom: 30px;
            color: #666;
            font-size: 1.1em;
        }}
    </style>
</head>
<body>
    <div class="container">
        <a href="../he/index.html" class="back-link">← חזור לאתר הראשי</a>
        
        <div class="header">
            <h1 class="title">🌟 בלוג פייסבוק</h1>
            <p class="subtitle">הפוסטים האחרונים מפייסבוק של לימור שקד</p>
        </div>
        
        <div class="stats">
            📊 {len(posts)} פוסטים זמינים
        </div>
        
        <div class="posts-grid">"""
    
    # מוסיף פוסטים
    for post in posts:
        post_id, timestamp, title, content, media_files_json, published_on_site, tags, category, year, month, day = post
        
        # ממיר timestamp לתאריך
        from datetime import datetime
        try:
            dt = datetime.fromtimestamp(int(timestamp))
            date_str = dt.strftime("%d/%m/%Y")
        except:
            date_str = f"{day}/{month}/{year}" if day and month and year else "תאריך לא ידוע"
        
        # מפרסר קבצי מדיה
        has_media = False
        if media_files_json and media_files_json != 'null' and media_files_json != '[]':
            try:
                media_files = json.loads(media_files_json)
                has_media = len(media_files) > 0
            except:
                pass
        
        # יוצר תקציר
        preview = content[:200] + "..." if len(content) > 200 else content
        
        # מוסיף HTML לפוסט
        html_content += f"""
            <div class="post-card">
                <h3 class="post-title">{title or 'פוסט ללא כותרת'}</h3>
                <div class="post-date">📅 {date_str}</div>
                <div class="post-preview">{preview}</div>
                <a href="posts/fb_{post_id}.html" class="post-link">
                    קרא עוד
                    {f'<span class="media-indicator">📷</span>' if has_media else ''}
                </a>
            </div>"""
    
    html_content += """
        </div>
    </div>
</body>
</html>"""
    
    return html_content

def main():
    print("🔄 עדכון דף הבלוג הראשי...")
    
    html_content = create_blog_index()
    
    # שומר את הדף
    with open('dist/blog/index.html', 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print("✅ דף הבלוג הראשי עודכן בהצלחה!")
    print("🌐 הבלוג זמין ב: http://localhost:8000/blog/index.html")

if __name__ == "__main__":
    main()


