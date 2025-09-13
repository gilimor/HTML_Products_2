#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
סקריפט לתיקון מדיה בפוסטים - 15 פוסטים בכל פעם
"""

import os
import sqlite3
import json
from pathlib import Path

def get_posts_with_media(limit=15):
    """מביא פוסטים עם מדיה מהמסד נתונים"""
    db_path = "dist/blog/posts.db"
    if not os.path.exists(db_path):
        print(f"❌ מסד נתונים לא נמצא: {db_path}")
        return []
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # מביא פוסטים עם מדיה
    cursor.execute("""
        SELECT post_id, media_files 
        FROM posts 
        WHERE media_files IS NOT NULL 
        AND media_files != '[]'
        AND media_files != 'null'
        ORDER BY post_id
        LIMIT ?
    """, (limit,))
    
    posts = cursor.fetchall()
    conn.close()
    
    return posts

def fix_post_media(post_id, media_files_json):
    """מתקן מדיה בפוסט בודד"""
    try:
        # פענוח JSON של קבצי המדיה
        media_files = json.loads(media_files_json)
        if not media_files:
            return False
        
        # בדיקה אם קיימים קבצי מדיה
        media_dir = f"dist/blog/media/{post_id}"
        if not os.path.exists(media_dir):
            print(f"❌ תיקיית מדיה לא נמצאה: {media_dir}")
            return False
        
        # קריאת קובץ HTML
        html_file = f"dist/blog/posts/fb_{post_id}.html"
        if not os.path.exists(html_file):
            print(f"❌ קובץ HTML לא נמצא: {html_file}")
            return False
        
        with open(html_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # בדיקה אם כבר תוקן
        if '<div class="media-item">' in content:
            print(f"✅ פוסט {post_id} כבר תוקן")
            return True
        
        # בניית HTML של מדיה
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
        
        # החלפת התוכן
        old_media = '<div class="media"></div>'
        if old_media in content:
            new_content = content.replace(old_media, media_html)
            
            # שמירת הקובץ
            with open(html_file, 'w', encoding='utf-8') as f:
                f.write(new_content)
            
            print(f"✅ תוקן פוסט {post_id} - {len(media_files)} קבצי מדיה")
            return True
        else:
            print(f"❌ לא נמצא div.media ריק בפוסט {post_id}")
            return False
            
    except Exception as e:
        print(f"❌ שגיאה בתיקון פוסט {post_id}: {e}")
        return False

def main():
    """פונקציה ראשית"""
    print("🚀 מתחיל תיקון מדיה בפוסטים - 15 פוסטים")
    print("=" * 50)
    
    # קבלת פוסטים עם מדיה
    posts = get_posts_with_media(15)
    
    if not posts:
        print("❌ לא נמצאו פוסטים עם מדיה")
        return
    
    print(f"📊 נמצאו {len(posts)} פוסטים עם מדיה")
    print()
    
    # תיקון כל פוסט
    fixed_count = 0
    for post_id, media_files_json in posts:
        if fix_post_media(post_id, media_files_json):
            fixed_count += 1
    
    print()
    print("=" * 50)
    print(f"✅ סיום תיקון: {fixed_count}/{len(posts)} פוסטים תוקנו")
    
    if fixed_count == len(posts):
        print("🎉 כל הפוסטים תוקנו בהצלחה!")
    else:
        print("⚠️ חלק מהפוסטים לא תוקנו")

if __name__ == "__main__":
    main()
