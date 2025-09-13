#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
תיקון פוסטים קיימים ב-blog/posts/ - הוספת מדיה (גרסה מתוקנת)
"""

import sqlite3
import json
import os
import shutil
from pathlib import Path
from datetime import datetime

def fix_existing_posts_media_correct(batch_size=100):
    """תיקון פוסטים קיימים - הוספת מדיה"""
    print(f"🔧 תיקון {batch_size} פוסטים קיימים - הוספת מדיה")
    print("=" * 60)
    
    # חיבור למסד נתונים
    db_path = "dist/blog/posts.db"
    if not os.path.exists(db_path):
        print(f"❌ מסד נתונים לא נמצא: {db_path}")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # קבלת פוסטים עם מדיה שמתחילים ב-fb_1753
    cursor.execute("""
        SELECT post_id, title, content, media_files, timestamp, published_on_site, tags, category, year, month, day
        FROM posts 
        WHERE media_files IS NOT NULL 
        AND media_files != '[]' 
        AND media_files != 'null'
        AND post_id LIKE 'fb_1753%'
        ORDER BY post_id
        LIMIT ?
    """, (batch_size,))
    
    posts = cursor.fetchall()
    print(f"📊 נמצאו {len(posts)} פוסטים עם מדיה שמתחילים ב-fb_1753")
    
    fixed_count = 0
    skipped_count = 0
    error_count = 0
    
    for i, (post_id, title, content, media_files_json, timestamp, published_on_site, tags, category, year, month, day) in enumerate(posts):
        print(f"\n--- פוסט {i+1}/{len(posts)}: {post_id} ---")
        
        # בדיקת קובץ HTML קיים
        html_file = f"blog/posts/fb_{post_id}.html"
        if not os.path.exists(html_file):
            print("⏭️ קובץ HTML לא קיים - דולג")
            skipped_count += 1
            continue
        
        try:
            # פענוח JSON של מדיה
            media_files = json.loads(media_files_json)
            if not media_files:
                print("⏭️ אין קבצי מדיה - דולג")
                skipped_count += 1
                continue
            
            # בדיקת תיקיית מדיה
            media_dir = f"dist/blog/media/{post_id}"
            if not os.path.exists(media_dir):
                print("⏭️ תיקיית מדיה לא קיימת - דולג")
                skipped_count += 1
                continue
            
            # בדיקת קבצי מדיה
            missing_files = []
            copied_files = []
            for media_file in media_files:
                if isinstance(media_file, dict) and 'uri' in media_file:
                    source_path = media_file['uri']
                else:
                    source_path = media_file
                
                file_name = os.path.basename(source_path)
                media_file_path = os.path.join(media_dir, file_name)
                
                if os.path.exists(media_file_path):
                    copied_files.append(file_name)
                else:
                    missing_files.append(file_name)
            
            if not copied_files:
                print("⏭️ אין קבצי מדיה זמינים - דולג")
                skipped_count += 1
                continue
            
            # קריאת קובץ HTML קיים
            with open(html_file, 'r', encoding='utf-8') as f:
                html_content = f.read()
            
            # בדיקה אם כבר יש מדיה
            if '<div class="media">' in html_content and '<div class="media-item">' in html_content:
                print("✅ כבר יש מדיה - דולג")
                skipped_count += 1
                continue
            
            # יצירת HTML של מדיה
            media_html = create_media_html(post_id, copied_files)
            
            # הוספת מדיה לקובץ HTML
            if '<div class="content">' in html_content:
                # הוספה אחרי התוכן
                new_content = html_content.replace('</div>', f'            {media_html}\n        </div>', 1)
            else:
                # הוספה בסוף
                new_content = html_content + f'\n{media_html}'
            
            # שמירת הקובץ המעודכן
            with open(html_file, 'w', encoding='utf-8') as f:
                f.write(new_content)
            
            print(f"✅ הוספתי מדיה עם {len(copied_files)} קבצים")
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

def create_media_html(post_id, media_files):
    """יוצר HTML של מדיה"""
    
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
            media_html += f'            <source src="../dist/blog/media/{post_id}/{media_file}" type="video/mp4">\n'
            media_html += '            הדפדפן שלך לא תומך בווידאו.\n'
            media_html += '        </video>\n'
        else:
            # תמונה
            margin = ' margin-bottom: 10px;' if i < len(media_files) - 1 else ''
            media_html += f'        <img src="../dist/blog/media/{post_id}/{media_file}" alt="טיפול קוסמטי" style="max-width: 100%; height: auto; border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.1);{margin}" onclick="openImageModal(this.src)">\n'
    
    media_html += '    </div>\n'
    media_html += '</div>'
    
    return media_html

if __name__ == "__main__":
    fixed = fix_existing_posts_media_correct(100)
    print(f"\n🎉 תוקנו {fixed} פוסטים קיימים!")

