#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
סקריפט מקיף לתיקון מדיות בפוסטים
"""

import os
import sqlite3
import json
import shutil
from pathlib import Path

def fix_media_comprehensive():
    print("🚀 תיקון מקיף של מדיות בפוסטים")
    print("=" * 50)
    
    # חיבור למסד נתונים
    db_path = "dist/blog/posts.db"
    if not os.path.exists(db_path):
        print(f"❌ מסד נתונים לא נמצא: {db_path}")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # מציאת פוסטים עם מדיה במסד הנתונים
    print("🔍 חיפוש פוסטים עם מדיה במסד הנתונים...")
    cursor.execute("""
        SELECT post_id, media_files, title, content 
        FROM posts 
        WHERE media_files IS NOT NULL 
        AND media_files != '[]' 
        AND media_files != 'null'
    """)
    
    posts_with_media = cursor.fetchall()
    print(f"📊 נמצאו {len(posts_with_media)} פוסטים עם מדיה במסד הנתונים")
    
    if not posts_with_media:
        print("❌ לא נמצאו פוסטים עם מדיה")
        conn.close()
        return
    
    # בדיקת 5 פוסטים ראשונים
    print(f"\n🔍 בדיקת 5 פוסטים ראשונים:")
    
    for i, (post_id, media_files_json, title, content) in enumerate(posts_with_media[:5], 1):
        print(f"\n--- פוסט {i}: {post_id} ---")
        print(f"   • כותרת: {title[:50] if title else 'None'}...")
        
        # בדיקת קובץ HTML
        clean_post_id = post_id.replace('fb_', '')
        html_file = f"dist/blog/posts/fb_fb_{clean_post_id}.html"
        
        if os.path.exists(html_file):
            print(f"   ✅ קובץ HTML קיים: {os.path.basename(html_file)}")
            
            # בדיקת תוכן הקובץ
            try:
                with open(html_file, 'r', encoding='utf-8') as f:
                    html_content = f.read()
                
                if '<div class="media"></div>' in html_content:
                    print(f"   ❌ יש div.media ריק - צריך תיקון")
                elif '<div class="media-item">' in html_content:
                    print(f"   ✅ יש מדיה עובדת - לא צריך תיקון")
                else:
                    print(f"   ❓ אין div.media כלל")
                    
            except Exception as e:
                print(f"   ❌ שגיאה בקריאת קובץ: {e}")
        else:
            print(f"   ❌ קובץ HTML לא קיים")
        
        # בדיקת מדיה
        try:
            media_list = json.loads(media_files_json)
            print(f"   📁 מדיה במסד נתונים: {len(media_list)} קבצים")
            for j, media_file in enumerate(media_list[:2]):
                print(f"      {j+1}. {media_file}")
        except Exception as e:
            print(f"   ❌ שגיאה בפענוח JSON: {e}")
    
    # תיקון הפוסטים
    print(f"\n🔧 התחלת תיקון...")
    
    fixed_count = 0
    skipped_count = 0
    error_count = 0
    
    for i, (post_id, media_files_json, title, content) in enumerate(posts_with_media, 1):
        print(f"\n--- תיקון פוסט {i}/{len(posts_with_media)}: {post_id} ---")
        
        try:
            # בדיקת קובץ HTML
            clean_post_id = post_id.replace('fb_', '')
            html_file = f"dist/blog/posts/fb_fb_{clean_post_id}.html"
            
            if not os.path.exists(html_file):
                print(f"   ❌ קובץ HTML לא קיים - מדלג")
                skipped_count += 1
                continue
            
            # קריאת תוכן HTML
            with open(html_file, 'r', encoding='utf-8') as f:
                html_content = f.read()
            
            # בדיקה אם כבר תוקן
            if '<div class="media-item">' in html_content:
                print(f"   ✅ כבר תוקן - מדלג")
                skipped_count += 1
                continue
            
            # בדיקה אם יש div.media ריק
            if '<div class="media"></div>' not in html_content:
                print(f"   ❓ אין div.media ריק - מדלג")
                skipped_count += 1
                continue
            
            # פענוח מדיה
            try:
                media_list = json.loads(media_files_json)
            except Exception as e:
                print(f"   ❌ שגיאה בפענוח JSON: {e}")
                error_count += 1
                continue
            
            if not media_list:
                print(f"   ❌ אין קבצי מדיה - מדלג")
                skipped_count += 1
                continue
            
            # בדיקת תיקיית מדיה
            media_dir = f"dist/blog/media/{post_id}"
            if not os.path.exists(media_dir):
                print(f"   ❌ תיקיית מדיה לא קיימת - מדלג")
                skipped_count += 1
                continue
            
            # בניית HTML של מדיה
            media_html = build_media_html(post_id, media_list)
            
            # החלפת התוכן
            old_media = '<div class="media"></div>'
            new_content = html_content.replace(old_media, media_html)
            
            # שמירת הקובץ
            with open(html_file, 'w', encoding='utf-8') as f:
                f.write(new_content)
            
            print(f"   ✅ תוקן - {len(media_list)} קבצי מדיה")
            fixed_count += 1
            
        except Exception as e:
            print(f"   ❌ שגיאה: {e}")
            error_count += 1
    
    print(f"\n📊 סיכום התיקון:")
    print(f"   • תוקנו: {fixed_count}")
    print(f"   • דולגו: {skipped_count}")
    print(f"   • שגיאות: {error_count}")
    print(f"   • סך הכל: {len(posts_with_media)}")
    
    conn.close()

def build_media_html(post_id, media_list):
    """בניית HTML של מדיה"""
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
    
    return media_html

if __name__ == "__main__":
    fix_media_comprehensive()
