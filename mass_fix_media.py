#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
תיקון המוני של כל הפוסטים עם מדיה
"""

import os
import json
import sqlite3
from pathlib import Path
import time

def mass_fix_media():
    print("🚀 תיקון המוני של כל הפוסטים עם מדיה")
    print("=" * 60)
    
    # חיבור למסד נתונים
    db_path = "dist/blog/posts.db"
    if not os.path.exists(db_path):
        print(f"❌ מסד נתונים לא נמצא: {db_path}")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # ספירה כללית
    cursor.execute("SELECT COUNT(*) FROM posts")
    total_posts = cursor.fetchone()[0]
    print(f"📊 סה\"כ פוסטים במסד נתונים: {total_posts}")
    
    # פוסטים עם מדיה
    cursor.execute("""
        SELECT post_id, media_files 
        FROM posts 
        WHERE media_files IS NOT NULL 
        AND media_files != '[]'
        AND media_files != 'null'
        ORDER BY post_id
    """)
    
    posts_with_media = cursor.fetchall()
    print(f"📷 פוסטים עם מדיה: {len(posts_with_media)}")
    
    if not posts_with_media:
        print("❌ לא נמצאו פוסטים עם מדיה")
        conn.close()
        return
    
    # תיקון כל הפוסטים
    fixed_count = 0
    skipped_count = 0
    error_count = 0
    
    start_time = time.time()
    
    for i, (post_id, media_files_json) in enumerate(posts_with_media, 1):
        if i % 50 == 0:
            elapsed = time.time() - start_time
            print(f"⏳ עובד... {i}/{len(posts_with_media)} ({(i/len(posts_with_media)*100):.1f}%) - {elapsed:.1f} שניות")
        
        try:
            # פענוח JSON
            media_files = json.loads(media_files_json)
            if not media_files:
                skipped_count += 1
                continue
            
            # בדיקת קיום תיקיית מדיה
            media_dir = f"dist/blog/media/{post_id}"
            if not os.path.exists(media_dir):
                skipped_count += 1
                continue
            
            # בדיקת קיום קובץ HTML
            html_file = f"dist/blog/posts/fb_{post_id}.html"
            if not os.path.exists(html_file):
                skipped_count += 1
                continue
            
            # קריאת קובץ HTML
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # בדיקה אם כבר תוקן
            if '<div class="media-item">' in content:
                skipped_count += 1
                continue
            
            # בניית HTML של מדיה
            media_html = build_media_html(post_id, media_files)
            
            # החלפת התוכן
            old_media = '<div class="media"></div>'
            if old_media in content:
                new_content = content.replace(old_media, media_html)
                
                # שמירת הקובץ
                with open(html_file, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                
                fixed_count += 1
            else:
                skipped_count += 1
                
        except Exception as e:
            error_count += 1
            if error_count <= 10:  # הדפס רק 10 שגיאות ראשונות
                print(f"❌ שגיאה בפוסט {post_id}: {e}")
    
    conn.close()
    
    # סיכום
    total_time = time.time() - start_time
    print("\n" + "=" * 60)
    print("✅ תיקון הושלם!")
    print("=" * 60)
    print(f"📊 סה\"כ פוסטים: {len(posts_with_media)}")
    print(f"✅ תוקנו: {fixed_count}")
    print(f"⏭️ דולגו: {skipped_count}")
    print(f"❌ שגיאות: {error_count}")
    print(f"⏱️ זמן כולל: {total_time:.1f} שניות")
    print(f"🚀 מהירות ממוצעת: {len(posts_with_media)/total_time:.1f} פוסטים/שנייה")
    
    if fixed_count > 0:
        print(f"🎉 {fixed_count} פוסטים תוקנו בהצלחה!")

def build_media_html(post_id, media_files):
    """בניית HTML של מדיה"""
    media_html = '<div class="media">\n'
    media_html += '    <div class="media-item">\n'
    
    # קביעת סוג המדיה
    has_video = any(f.endswith(('.mp4', '.avi', '.mov', '.wmv')) for f in media_files)
    has_image = any(f.endswith(('.jpg', '.jpeg', '.png', '.gif', '.bmp')) for f in media_files)
    
    if has_video and has_image:
        media_html += '        <h3>📷📹 מדיה:</h3>\n'
    elif has_video:
        media_html += '        <h3>📹 סרטון:</h3>\n'
    else:
        media_html += '        <h3>📷 תמונה:</h3>\n'
    
    # הוספת קבצי המדיה
    for i, media_file in enumerate(media_files):
        if media_file.endswith(('.mp4', '.avi', '.mov', '.wmv')):
            # סרטון
            media_html += f'        <video controls style="max-width: 100%; height: auto; border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.1);{" margin-bottom: 10px;" if i < len(media_files) - 1 else ""}">\n'
            media_html += f'            <source src="../media/{post_id}/{media_file}" type="video/mp4">\n'
            media_html += '            הדפדפן שלך לא תומך בווידאו.\n'
            media_html += '        </video>\n'
        else:
            # תמונה
            media_html += f'        <img src="../media/{post_id}/{media_file}" alt="טיפול קוסמטי" style="max-width: 100%; height: auto; border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.1);{" margin-bottom: 10px;" if i < len(media_files) - 1 else ""}" onclick="openImageModal(this.src)">\n'
    
    media_html += '    </div>\n'
    media_html += '</div>'
    
    return media_html

if __name__ == "__main__":
    mass_fix_media()
