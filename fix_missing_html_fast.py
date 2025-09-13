#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
תיקון מהיר של פוסטים חסרי HTML - 100-200 בכל פעם
"""

import sqlite3
import json
import os
import shutil
from pathlib import Path
from datetime import datetime
import concurrent.futures
import threading

def fix_missing_html_fast(batch_size=100, max_workers=4):
    """תיקון מהיר של פוסטים חסרי HTML"""
    print(f"🚀 תיקון מהיר של {batch_size} פוסטים חסרי HTML")
    print("=" * 60)
    
    # חיבור למסד נתונים
    db_path = "dist/blog/posts.db"
    if not os.path.exists(db_path):
        print(f"❌ מסד נתונים לא נמצא: {db_path}")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # קבלת פוסטים חסרי HTML
    cursor.execute("""
        SELECT post_id, title, content, media_files, timestamp, published_on_site, tags, category, year, month, day
        FROM posts 
        WHERE media_files IS NOT NULL 
        AND media_files != '[]' 
        AND media_files != 'null'
        ORDER BY post_id
        LIMIT ?
    """, (batch_size,))
    
    posts = cursor.fetchall()
    print(f"📊 נמצאו {len(posts)} פוסטים לתיקון")
    
    # סטטיסטיקות
    stats = {
        'fixed': 0,
        'skipped': 0,
        'errors': 0
    }
    
    # נעילת thread-safe
    stats_lock = threading.Lock()
    
    def process_post(post_data):
        """מעבד פוסט בודד"""
        post_id, title, content, media_files_json, timestamp, published_on_site, tags, category, year, month, day = post_data
        
        try:
            # בדיקה אם קובץ HTML כבר קיים
            html_file = f"dist/blog/posts/fb_{post_id}.html"
            if os.path.exists(html_file):
                with stats_lock:
                    stats['skipped'] += 1
                return f"⏭️ {post_id} - כבר קיים"
            
            # פענוח JSON של מדיה
            media_files = json.loads(media_files_json)
            if not media_files:
                with stats_lock:
                    stats['skipped'] += 1
                return f"⏭️ {post_id} - אין קבצי מדיה"
            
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
                    except Exception as e:
                        print(f"❌ שגיאה בהעתקת {file_name}: {e}")
            
            if not copied_files:
                with stats_lock:
                    stats['skipped'] += 1
                return f"❌ {post_id} - לא הועתקו קבצי מדיה"
            
            # יצירת HTML
            html_content = create_post_html_fast(
                post_id, title, content, copied_files, 
                timestamp, published_on_site, tags, category, year, month, day
            )
            
            # שמירת קובץ HTML
            with open(html_file, 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            with stats_lock:
                stats['fixed'] += 1
            
            return f"✅ {post_id} - {len(copied_files)} קבצי מדיה"
            
        except Exception as e:
            with stats_lock:
                stats['errors'] += 1
            return f"❌ {post_id} - שגיאה: {str(e)}"
    
    # עיבוד מקבילי
    print(f"🔄 מעבד {len(posts)} פוסטים עם {max_workers} threads...")
    start_time = datetime.now()
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=max_workers) as executor:
        # שליחת כל הפוסטים לעיבוד
        future_to_post = {executor.submit(process_post, post): post for post in posts}
        
        # איסוף תוצאות
        completed = 0
        for future in concurrent.futures.as_completed(future_to_post):
            result = future.result()
            completed += 1
            
            # הדפסת התקדמות כל 10 פוסטים
            if completed % 10 == 0:
                elapsed = (datetime.now() - start_time).total_seconds()
                rate = completed / elapsed if elapsed > 0 else 0
                print(f"📊 התקדמות: {completed}/{len(posts)} ({rate:.1f} פוסטים/שנייה)")
    
    conn.close()
    
    # סיכום
    total_time = (datetime.now() - start_time).total_seconds()
    print("\n" + "=" * 60)
    print("✅ תיקון מהיר הושלם!")
    print("=" * 60)
    print(f"✅ תוקנו: {stats['fixed']}")
    print(f"⏭️ דולגו: {stats['skipped']}")
    print(f"❌ שגיאות: {stats['errors']}")
    print(f"⏱️ זמן כולל: {total_time:.1f} שניות")
    
    if total_time > 0:
        rate = len(posts) / total_time
        print(f"🚀 מהירות ממוצעת: {rate:.1f} פוסטים/שנייה")
    
    return stats['fixed']

def create_post_html_fast(post_id, title, content, media_files, timestamp, published_on_site, tags, category, year, month, day):
    """יוצר HTML מהיר לפוסט"""
    
    # המרת תאריך
    post_date = datetime.fromtimestamp(timestamp)
    date_str = post_date.strftime("%d/%m/%Y")
    
    # יצירת HTML של מדיה - גרסה מהירה
    media_html = ""
    if media_files:
        media_html = '<div class="media"><div class="media-item">'
        
        # קביעת סוג המדיה
        has_video = any(f.lower().endswith(('.mp4', '.avi', '.mov', '.wmv')) for f in media_files)
        has_image = any(f.lower().endswith(('.jpg', '.jpeg', '.png', '.gif', '.bmp')) for f in media_files)
        
        if has_video and has_image:
            media_html += '<h3>📷📹 מדיה:</h3>'
        elif has_video:
            media_html += '<h3>📹 סרטון:</h3>'
        else:
            media_html += '<h3>📷 תמונה:</h3>'
        
        for media_file in media_files:
            if media_file.lower().endswith(('.mp4', '.avi', '.mov', '.wmv')):
                media_html += f'<video controls style="max-width: 100%; height: auto; border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.1); margin-bottom: 10px;"><source src="../media/{post_id}/{media_file}" type="video/mp4">הדפדפן שלך לא תומך בווידאו.</video>'
            else:
                media_html += f'<img src="../media/{post_id}/{media_file}" alt="טיפול קוסמטי" style="max-width: 100%; height: auto; border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.1); margin-bottom: 10px;" onclick="openImageModal(this.src)">'
        
        media_html += '</div></div>'
    
    # HTML מלא - גרסה מהירה
    html_content = f"""<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        body {{ font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; margin: 0; padding: 20px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); min-height: 100vh; }}
        .container {{ max-width: 800px; margin: 0 auto; background: white; border-radius: 15px; box-shadow: 0 10px 30px rgba(0,0,0,0.3); overflow: hidden; }}
        .header {{ background: linear-gradient(135deg, #ff6b6b, #ee5a24); color: white; padding: 20px; text-align: center; }}
        .header h1 {{ margin: 0; font-size: 24px; }}
        .meta {{ background: #f8f9fa; padding: 15px 20px; border-bottom: 1px solid #dee2e6; }}
        .meta span {{ margin-left: 15px; color: #6c757d; }}
        .content {{ padding: 30px; line-height: 1.8; font-size: 16px; }}
        .media {{ margin: 20px 0; }}
        .media img {{ max-width: 100%; height: auto; border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.1); cursor: pointer; transition: transform 0.3s ease; }}
        .media img:hover {{ transform: scale(1.02); }}
        .media video {{ max-width: 100%; height: auto; border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.1); }}
        .media-item h3 {{ color: #333; margin-bottom: 15px; font-size: 18px; }}
        .footer {{ background: #f8f9fa; padding: 20px; text-align: center; color: #6c757d; border-top: 1px solid #dee2e6; }}
        .back-link {{ display: inline-block; background: #007bff; color: white; padding: 10px 20px; text-decoration: none; border-radius: 5px; margin-top: 10px; }}
        .back-link:hover {{ background: #0056b3; }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header"><h1>{title}</h1></div>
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
    fixed = fix_missing_html_fast(100)
    print(f"\n🎉 תוקנו {fixed} פוסטים במהירות!")

