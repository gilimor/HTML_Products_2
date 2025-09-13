#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
תיקון פוסטים שחסרים להם HTML - מחפש רק את החסרים
"""

import sqlite3
import json
import os
import shutil
from pathlib import Path
from datetime import datetime

def fix_remaining_posts(batch_size=100):
    """תיקון פוסטים שחסרים להם HTML"""
    print(f"🔧 תיקון {batch_size} פוסטים שחסרים להם HTML")
    print("=" * 60)
    
    # חיבור למסד נתונים
    db_path = "dist/blog/posts.db"
    if not os.path.exists(db_path):
        print(f"❌ מסד נתונים לא נמצא: {db_path}")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # קבלת פוסטים שחסרים להם HTML
    cursor.execute("""
        SELECT post_id, title, content, media_files, timestamp, published_on_site, tags, category, year, month, day
        FROM posts 
        WHERE media_files IS NOT NULL 
        AND media_files != '[]' 
        AND media_files != 'null'
        ORDER BY post_id
    """)
    
    all_posts = cursor.fetchall()
    print(f"📊 סה\"כ פוסטים עם מדיה: {len(all_posts)}")
    
    # סינון רק פוסטים שחסרים להם HTML
    posts_to_fix = []
    for post in all_posts:
        post_id = post[0]
        html_file = f"dist/blog/posts/fb_{post_id}.html"
        if not os.path.exists(html_file):
            posts_to_fix.append(post)
            if len(posts_to_fix) >= batch_size:
                break
    
    print(f"📊 נמצאו {len(posts_to_fix)} פוסטים שחסרים להם HTML")
    
    if not posts_to_fix:
        print("🎉 כל הפוסטים כבר תוקנו!")
        conn.close()
        return
    
    fixed_count = 0
    skipped_count = 0
    error_count = 0
    
    for i, (post_id, title, content, media_files_json, timestamp, published_on_site, tags, category, year, month, day) in enumerate(posts_to_fix):
        print(f"\n--- פוסט {i+1}/{len(posts_to_fix)}: {post_id} ---")
        
        try:
            # פענוח JSON של מדיה
            media_files = json.loads(media_files_json)
            if not media_files:
                print("⏭️ אין קבצי מדיה - דולג")
                skipped_count += 1
                continue
            
            # יצירת תיקיית מדיה
            media_dir = f"dist/blog/media/{post_id}"
            os.makedirs(media_dir, exist_ok=True)
            
            # העתקת קבצי מדיה
            copied_files = []
            for media_file in media_files:
                if isinstance(media_file, dict) and 'uri' in media_file:
                    source_path = media_file['uri']
                else:
                    source_path = media_file
                
                if os.path.exists(source_path):
                    file_name = os.path.basename(source_path)
                    dest_path = os.path.join(media_dir, file_name)
                    
                    try:
                        shutil.copy2(source_path, dest_path)
                        copied_files.append(file_name)
                        print(f"📁 הועתק: {file_name}")
                    except Exception as e:
                        print(f"❌ שגיאה בהעתקת {file_name}: {e}")
            
            if not copied_files:
                print("❌ לא הועתקו קבצי מדיה - דולג")
                skipped_count += 1
                continue
            
            # יצירת HTML
            html_content = create_post_html(
                post_id, title, content, copied_files, 
                timestamp, published_on_site, tags, category, year, month, day
            )
            
            # שמירת קובץ HTML
            html_file = f"dist/blog/posts/fb_{post_id}.html"
            with open(html_file, 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            print(f"✅ נוצר קובץ HTML עם {len(copied_files)} קבצי מדיה")
            fixed_count += 1
            
        except Exception as e:
            print(f"❌ שגיאה: {e}")
            error_count += 1
    
    conn.close()
    
    # סיכום
    print("\n" + "=" * 60)
    print("✅ תיקון הושלם!")
    print(f"✅ תוקנו: {fixed_count}")
    print(f"⏭️ דולגו: {skipped_count}")
    print(f"❌ שגיאות: {error_count}")
    
    return fixed_count

def create_post_html(post_id, title, content, media_files, timestamp, published_on_site, tags, category, year, month, day):
    """יוצר HTML לפוסט"""
    
    # המרת תאריך
    post_date = datetime.fromtimestamp(timestamp)
    date_str = post_date.strftime("%d/%m/%Y")
    
    # יצירת HTML של מדיה
    media_html = ""
    if media_files:
        media_html = '<div class="media">\n'
        media_html += '    <div class="media-item">\n'
        
        # קביעת סוג המדיה
        has_video = any(f.lower().endswith(('.mp4', '.avi', '.mov', '.wmv')) for f in media_files)
        has_image = any(f.lower().endswith(('.jpg', '.jpeg', '.png', '.gif', '.bmp')) for f in media_files)
        
        if has_video and has_image:
            media_html += '        <h3>📷📹 מדיה:</h3>\n'
        elif has_video:
            media_html += '        <h3>📹 סרטון:</h3>\n'
        else:
            media_html += '        <h3>📷 תמונה:</h3>\n'
        
        for i, media_file in enumerate(media_files):
            if media_file.lower().endswith(('.mp4', '.avi', '.mov', '.wmv')):
                # סרטון
                margin = ' margin-bottom: 10px;' if i < len(media_files) - 1 else ''
                media_html += f'        <video controls style="max-width: 100%; height: auto; border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.1);{margin}">\n'
                media_html += f'            <source src="../media/{post_id}/{media_file}" type="video/mp4">\n'
                media_html += '            הדפדפן שלך לא תומך בווידאו.\n'
                media_html += '        </video>\n'
            else:
                # תמונה
                margin = ' margin-bottom: 10px;' if i < len(media_files) - 1 else ''
                media_html += f'        <img src="../media/{post_id}/{media_file}" alt="טיפול קוסמטי" style="max-width: 100%; height: auto; border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.1);{margin}" onclick="openImageModal(this.src)">\n'
        
        media_html += '    </div>\n'
        media_html += '</div>'
    
    # HTML מלא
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
        .media img {{
            max-width: 100%;
            height: auto;
            border-radius: 10px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
            cursor: pointer;
            transition: transform 0.3s ease;
        }}
        .media img:hover {{
            transform: scale(1.02);
        }}
        .media video {{
            max-width: 100%;
            height: auto;
            border-radius: 10px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }}
        .media-item h3 {{
            color: #333;
            margin-bottom: 15px;
            font-size: 18px;
        }}
        .footer {{
            background: #f8f9fa;
            padding: 20px;
            text-align: center;
            color: #6c757d;
            border-top: 1px solid #dee2e6;
        }}
        .back-link {{
            display: inline-block;
            background: #007bff;
            color: white;
            padding: 10px 20px;
            text-decoration: none;
            border-radius: 5px;
            margin-top: 10px;
        }}
        .back-link:hover {{
            background: #0056b3;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>{title}</h1>
        </div>
        
        <div class="meta">
            <span>📅 {date_str}</span>
            <span>🏷️ {category if category else 'כללי'}</span>
            <span>👤 לימור שקד</span>
        </div>
        
        <div class="content">
            {content}
            
            {media_html}
        </div>
        
        <div class="footer">
            <p>© 2024 לימור שקד - קוסמטיקה מתקדמת</p>
            <a href="../index.html" class="back-link">← חזרה לבלוג</a>
        </div>
    </div>
</body>
</html>"""
    
    return html_content

if __name__ == "__main__":
    fixed = fix_remaining_posts(100)
    print(f"\n🎉 תוקנו {fixed} פוסטים!")

