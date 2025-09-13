#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
בדיקת פוסטים עם מדיה עובדת - איך הם נוצרו
"""

import os
import sqlite3
import json
import glob

def check_working_media_posts():
    print("🔍 בדיקת פוסטים עם מדיה עובדת")
    print("=" * 50)
    
    # חיבור למסד נתונים
    db_path = "dist/blog/posts.db"
    if not os.path.exists(db_path):
        print(f"❌ מסד נתונים לא נמצא: {db_path}")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # מציאת פוסטים עם מדיה עובדת
    html_files = glob.glob("dist/blog/posts/*.html")
    working_media_posts = []
    
    for html_file in html_files:
        try:
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            if '<div class="media-item">' in content:
                post_id = os.path.basename(html_file).replace('.html', '').replace('fb_', '')
                working_media_posts.append(post_id)
        except Exception as e:
            print(f"❌ שגיאה בקריאת {html_file}: {e}")
    
    print(f"📊 נמצאו {len(working_media_posts)} פוסטים עם מדיה עובדת")
    
    # בדיקת 5 פוסטים ראשונים
    print(f"\n🔍 בדיקת 5 פוסטים ראשונים עם מדיה עובדת:")
    
    for i, post_id in enumerate(working_media_posts[:5], 1):
        print(f"\n--- פוסט {i}: {post_id} ---")
        
        # בדיקת מסד נתונים
        cursor.execute("SELECT post_id, media_files, title, content FROM posts WHERE post_id = ?", (post_id,))
        result = cursor.fetchone()
        
        if result:
            db_post_id, media_files_json, title, content = result
            print(f"   ✅ נמצא במסד נתונים")
            print(f"      • title: {title[:50] if title else 'None'}...")
            
            if media_files_json and media_files_json != '[]' and media_files_json != 'null':
                try:
                    media_list = json.loads(media_files_json)
                    print(f"      • media_files: {len(media_list)} קבצים")
                    for j, media_file in enumerate(media_list[:2]):
                        print(f"         {j+1}. {media_file}")
                except Exception as e:
                    print(f"      ❌ שגיאה בפענוח JSON: {e}")
            else:
                print(f"      ❌ אין קבצי מדיה במסד נתונים")
        else:
            print(f"   ❌ לא נמצא במסד הנתונים")
        
        # בדיקת תיקיית מדיה
        media_dir = f"dist/blog/media/{post_id}"
        if os.path.exists(media_dir):
            media_files = os.listdir(media_dir)
            print(f"   📁 תיקיית מדיה: {len(media_files)} קבצים")
            for media_file in media_files[:2]:
                print(f"      • {media_file}")
        else:
            print(f"   ❌ תיקיית מדיה לא קיימת")
    
    # בדיקת כל הפוסטים עם מדיה עובדת
    print(f"\n🔍 בדיקת כל {len(working_media_posts)} הפוסטים עם מדיה עובדת:")
    
    total_in_db = 0
    total_not_in_db = 0
    total_with_media_in_db = 0
    
    for post_id in working_media_posts:
        cursor.execute("SELECT media_files FROM posts WHERE post_id = ?", (post_id,))
        result = cursor.fetchone()
        
        if result:
            total_in_db += 1
            media_files_json = result[0]
            if media_files_json and media_files_json != '[]' and media_files_json != 'null':
                total_with_media_in_db += 1
        else:
            total_not_in_db += 1
    
    print(f"   • פוסטים במסד נתונים: {total_in_db}")
    print(f"   • פוסטים לא במסד נתונים: {total_not_in_db}")
    print(f"   • פוסטים עם מדיה במסד נתונים: {total_with_media_in_db}")
    
    conn.close()

if __name__ == "__main__":
    check_working_media_posts()
