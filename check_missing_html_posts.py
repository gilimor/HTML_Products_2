#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
בדיקת פוסטים עם מדיה שאין להם קבצי HTML
"""

import os
import sqlite3
import json
import glob

def check_missing_html_posts():
    print("🔍 בדיקת פוסטים עם מדיה שאין להם קבצי HTML")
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
        SELECT post_id, media_files, title, content, timestamp, year, month, day
        FROM posts 
        WHERE media_files IS NOT NULL 
        AND media_files != '[]' 
        AND media_files != 'null'
        ORDER BY timestamp DESC
        LIMIT 100
    """)
    
    posts_with_media = cursor.fetchall()
    print(f"📊 נבדקים {len(posts_with_media)} פוסטים עם מדיה")
    
    # בדיקת 10 פוסטים ראשונים
    print(f"\n🔍 בדיקת 10 פוסטים ראשונים:")
    
    posts_with_media_dir = []
    posts_without_media_dir = []
    
    for i, (post_id, media_files_json, title, content, timestamp, year, month, day) in enumerate(posts_with_media[:10], 1):
        print(f"\n--- פוסט {i}: {post_id} ---")
        print(f"   • כותרת: {title[:50] if title else 'None'}...")
        print(f"   • תאריך: {year}/{month}/{day}")
        
        # בדיקת קובץ HTML
        clean_post_id = post_id.replace('fb_', '')
        html_file = f"dist/blog/posts/fb_fb_{clean_post_id}.html"
        
        if os.path.exists(html_file):
            print(f"   ✅ קובץ HTML קיים")
        else:
            print(f"   ❌ קובץ HTML לא קיים")
            
            # בדיקת תיקיית מדיה
            media_dir = f"dist/blog/media/{post_id}"
            if os.path.exists(media_dir):
                media_files = os.listdir(media_dir)
                print(f"   ✅ תיקיית מדיה קיימת: {len(media_files)} קבצים")
                posts_with_media_dir.append((post_id, media_files_json, title, content, timestamp, year, month, day))
                
                # בדיקת מדיה במסד נתונים
                try:
                    media_list = json.loads(media_files_json)
                    print(f"   📁 מדיה במסד נתונים: {len(media_list)} קבצים")
                    for j, media_file in enumerate(media_list[:2]):
                        print(f"      {j+1}. {media_file}")
                except Exception as e:
                    print(f"   ❌ שגיאה בפענוח JSON: {e}")
            else:
                print(f"   ❌ תיקיית מדיה לא קיימת")
                posts_without_media_dir.append((post_id, media_files_json, title, content, timestamp, year, month, day))
    
    print(f"\n📊 סיכום 10 הפוסטים הראשונים:")
    print(f"   • פוסטים עם תיקיית מדיה: {len(posts_with_media_dir)}")
    print(f"   • פוסטים ללא תיקיית מדיה: {len(posts_without_media_dir)}")
    
    # בדיקת כל הפוסטים
    print(f"\n🔍 בדיקת כל {len(posts_with_media)} הפוסטים...")
    
    total_with_media_dir = 0
    total_without_media_dir = 0
    
    for i, (post_id, media_files_json, title, content, timestamp, year, month, day) in enumerate(posts_with_media, 1):
        if i % 500 == 0:
            print(f"   בדיקה {i}/{len(posts_with_media)}...")
        
        # בדיקת קובץ HTML
        clean_post_id = post_id.replace('fb_', '')
        html_file = f"dist/blog/posts/fb_fb_{clean_post_id}.html"
        
        if not os.path.exists(html_file):
            # בדיקת תיקיית מדיה
            media_dir = f"dist/blog/media/{post_id}"
            if os.path.exists(media_dir):
                total_with_media_dir += 1
            else:
                total_without_media_dir += 1
    
    print(f"\n📊 סיכום כללי:")
    print(f"   • פוסטים עם מדיה במסד הנתונים: {len(posts_with_media)}")
    print(f"   • פוסטים עם תיקיית מדיה (ללא HTML): {total_with_media_dir}")
    print(f"   • פוסטים ללא תיקיית מדיה: {total_without_media_dir}")
    
    conn.close()
    
    return total_with_media_dir, total_without_media_dir

if __name__ == "__main__":
    check_missing_html_posts()
