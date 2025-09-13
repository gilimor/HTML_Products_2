#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
יצירת קבצי HTML חסרים לפוסטים עם מדיה
"""

import os
import sqlite3
import json
import glob
from datetime import datetime

def create_missing_html_posts():
    print("🚀 יצירת קבצי HTML חסרים לפוסטים עם מדיה")
    print("=" * 60)
    
    # חיבור למסד נתונים
    db_path = "dist/blog/posts.db"
    if not os.path.exists(db_path):
        print(f"❌ מסד נתונים לא נמצא: {db_path}")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # מציאת פוסטים עם מדיה שאין להם קבצי HTML
    print("📊 חיפוש פוסטים עם מדיה...")
    cursor.execute("""
        SELECT post_id, media_files, title, content, timestamp, year, month, day, tags, category
        FROM posts 
        WHERE media_files IS NOT NULL 
        AND media_files != '[]' 
        AND media_files != 'null'
        ORDER BY timestamp DESC
    """)
    
    posts_with_media = cursor.fetchall()
    print(f"📊 נמצאו {len(posts_with_media)} פוסטים עם מדיה במסד הנתונים")
    
    # בדיקת קבצי HTML קיימים
    html_files = glob.glob("dist/blog/posts/*.html")
    existing_html = set()
    for html_file in html_files:
        filename = os.path.basename(html_file)
        post_id = filename.replace('.html', '').replace('fb_fb_', 'fb_')
        existing_html.add(post_id)
    
    print(f"📁 נמצאו {len(existing_html)} קבצי HTML קיימים")
    
    # מציאת פוסטים שצריכים קבצי HTML
    posts_to_create = []
    posts_with_media_dir = []
    
    for post_id, media_files_json, title, content, timestamp, year, month, day, tags, category in posts_with_media:
        if post_id not in existing_html:
            # בדיקת תיקיית מדיה
            media_dir = f"dist/blog/media/{post_id}"
            if os.path.exists(media_dir):
                posts_to_create.append((post_id, media_files_json, title, content, timestamp, year, month, day, tags, category))
                posts_with_media_dir.append(post_id)
    
    print(f"📊 פוסטים שצריכים קבצי HTML: {len(posts_to_create)}")
    print(f"📊 פוסטים עם תיקיית מדיה: {len(posts_with_media_dir)}")
    
    if not posts_to_create:
        print("✅ כל הפוסטים כבר יש להם קבצי HTML")
        conn.close()
        return
    
    # יצירת קבצי HTML
    print(f"\n🔧 יצירת קבצי HTML...")
    
    created_count = 0
    error_count = 0
    
    for i, (post_id, media_files_json, title, content, timestamp, year, month, day, tags, category) in enumerate(posts_to_create, 1):
        if i % 100 == 0:
            print(f"   יצירה {i}/{len(posts_to_create)}...")
        
        try:
            # יצירת קובץ HTML
            html_file = f"dist/blog/posts/fb_fb_{post_id.replace('fb_', '')}.html"
            
            # פענוח מדיה
            try:
                media_list = json.loads(media_files_json)
            except Exception as e:
                print(f"❌ שגיאה בפענוח JSON עבור {post_id}: {e}")
                error_count += 1
                continue
            
            # יצירת HTML
            html_content = create_html_content(post_id, title, content, media_list, timestamp, year, month, day, tags, category)
            
            # שמירת הקובץ
            with open(html_file, 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            created_count += 1
            
        except Exception as e:
            print(f"❌ שגיאה ביצירת {post_id}: {e}")
            error_count += 1
    
    print(f"\n📊 סיכום יצירת קבצי HTML:")
    print(f"   • נוצרו: {created_count}")
    print(f"   • שגיאות: {error_count}")
    print(f"   • סך הכל: {len(posts_to_create)}")
    
    conn.close()

def create_html_content(post_id, title, content, media_list, timestamp, year, month, day, tags, category):
    """יצירת תוכן HTML לפוסט"""
    
    # המרת timestamp לתאריך
    post_date = datetime.fromtimestamp(timestamp)
    date_str = post_date.strftime("%d/%m/%Y %H:%M")
    
    # יצירת HTML של מדיה
    media_html = ""
    if media_list:
        media_html = '<div class="media">\n'
        media_html += '    <div class="media-item">\n'
        
        # קביעת סוג המדיה
        has_video = any(any(ext in media_file.lower() for ext in ['.mp4', '.avi', '.mov', '.wmv']) for media_file in media_list)
        has_image = any(any(ext in media_file.lower() for ext in ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp']) for media_file in media_list)
        
        if has_video and has_image:
            media_html += '        <h3>📷📹 מדיה:</h3>\n'
        elif has_video:
            media_html += '        <h3>📹 סרטון:</h3>\n'
        else:
            media_html += '        <h3>📷 תמונה:</h3>\n'
        
        # הוספת קבצי המדיה
        for i, media_file in enumerate(media_list):
            # קבלת שם הקובץ
            filename = os.path.basename(media_file)
            
            if any(ext in filename.lower() for ext in ['.mp4', '.avi', '.mov', '.wmv']):
                # סרטון
                media_html += f'        <video controls style="max-width: 100%; height: auto; border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.1);{" margin-bottom: 10px;" if i < len(media_list) - 1 else ""}">\n'
                media_html += f'            <source src="../media/{post_id}/{filename}" type="video/mp4">\n'
                media_html += '            הדפדפן שלך לא תומך בווידאו.\n'
                media_html += '        </video>\n'
            else:
                # תמונה
                media_html += f'        <img src="../media/{post_id}/{filename}" alt="טיפול קוסמטי" style="max-width: 100%; height: auto; border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.1);{" margin-bottom: 10px;" if i < len(media_list) - 1 else ""}" onclick="openImageModal(this.src)">\n'
        
        media_html += '    </div>\n'
        media_html += '</div>'
    
    # יצירת HTML מלא
    html_content = f"""<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title or 'פוסט ללא כותרת'}</title>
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
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            overflow: hidden;
        }}
        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 20px;
            text-align: center;
        }}
        .header h1 {{
            margin: 0;
            font-size: 1.5em;
        }}
        .meta {{
            background: #f8f9fa;
            padding: 15px;
            border-bottom: 1px solid #e9ecef;
            display: flex;
            flex-wrap: wrap;
            gap: 15px;
        }}
        .meta span {{
            background: #e9ecef;
            padding: 5px 10px;
            border-radius: 15px;
            font-size: 0.9em;
        }}
        .content {{
            padding: 20px;
            line-height: 1.6;
            font-size: 1.1em;
        }}
        .media {{
            margin: 20px 0;
        }}
        .media-item {{
            text-align: center;
        }}
        .media-item h3 {{
            color: #667eea;
            margin-bottom: 15px;
        }}
        .media-item img, .media-item video {{
            max-width: 100%;
            height: auto;
            border-radius: 10px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }}
        .win-management {{
            background: #f8f9fa;
            padding: 15px;
            border-top: 1px solid #e9ecef;
        }}
        .win-management button {{
            background: #667eea;
            color: white;
            border: none;
            padding: 10px 15px;
            border-radius: 5px;
            margin: 5px;
            cursor: pointer;
        }}
        .win-management button:hover {{
            background: #5a6fd8;
        }}
        .navigation {{
            background: #343a40;
            padding: 15px;
            text-align: center;
        }}
        .navigation a {{
            color: white;
            text-decoration: none;
            margin: 0 10px;
            padding: 8px 15px;
            background: #495057;
            border-radius: 5px;
            display: inline-block;
        }}
        .navigation a:hover {{
            background: #6c757d;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>{title or 'פוסט ללא כותרת'}</h1>
        </div>
        
        <div class="meta">
            <span>📅 {date_str}</span>
            <span>🏷️ {tags or 'ללא תגיות'}</span>
            <span>📂 {category or 'ללא קטגוריה'}</span>
            <span>🆔 {post_id}</span>
        </div>
        
        <div class="content">
            {content or 'אין תוכן'}
            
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
        
        function openImageModal(src) {{
            // פונקציה לפתיחת תמונה במודל
            window.open(src, '_blank');
        }}
    </script>
</body>
</html>"""
    
    return html_content

if __name__ == "__main__":
    create_missing_html_posts()
