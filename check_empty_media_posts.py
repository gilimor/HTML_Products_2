#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
בדיקת פוסטים עם div.media ריק - האם יש להם מדיה במסד הנתונים
"""

import os
import sqlite3
import json
import glob

def check_empty_media_posts():
    print("🔍 בדיקת פוסטים עם div.media ריק")
    print("=" * 50)
    
    # חיבור למסד נתונים
    db_path = "dist/blog/posts.db"
    if not os.path.exists(db_path):
        print(f"❌ מסד נתונים לא נמצא: {db_path}")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # מציאת פוסטים עם div.media ריק
    html_files = glob.glob("dist/blog/posts/*.html")
    empty_media_posts = []
    
    for html_file in html_files:
        try:
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            if '<div class="media"></div>' in content:
                post_id = os.path.basename(html_file).replace('.html', '').replace('fb_', '')
                empty_media_posts.append(post_id)
        except Exception as e:
            print(f"❌ שגיאה בקריאת {html_file}: {e}")
    
    print(f"📊 נמצאו {len(empty_media_posts)} פוסטים עם div.media ריק")
    
    # בדיקת 10 פוסטים ראשונים
    print(f"\n🔍 בדיקת 10 פוסטים ראשונים:")
    
    posts_with_media_in_db = 0
    posts_without_media_in_db = 0
    
    for i, post_id in enumerate(empty_media_posts[:10], 1):
        print(f"\n--- פוסט {i}: {post_id} ---")
        
        # בדיקת מסד נתונים
        cursor.execute("SELECT post_id, media_files, title, content FROM posts WHERE post_id = ?", (post_id,))
        result = cursor.fetchone()
        
        if result:
            db_post_id, media_files_json, title, content = result
            print(f"   📊 במסד נתונים:")
            print(f"      • post_id: {db_post_id}")
            print(f"      • title: {title[:50] if title else 'None'}...")
            print(f"      • content: {content[:100] if content else 'None'}...")
            
            if media_files_json and media_files_json != '[]' and media_files_json != 'null':
                try:
                    media_list = json.loads(media_files_json)
                    print(f"      • media_files: {len(media_list)} קבצים")
                    for j, media_file in enumerate(media_list[:2]):
                        print(f"         {j+1}. {media_file}")
                    posts_with_media_in_db += 1
                except Exception as e:
                    print(f"      ❌ שגיאה בפענוח JSON: {e}")
                    posts_without_media_in_db += 1
            else:
                print(f"      ❌ אין קבצי מדיה במסד נתונים")
                posts_without_media_in_db += 1
        else:
            print(f"   ❌ פוסט לא נמצא במסד הנתונים")
            posts_without_media_in_db += 1
        
        # בדיקת תיקיית מדיה
        media_dir = f"dist/blog/media/{post_id}"
        if os.path.exists(media_dir):
            media_files = os.listdir(media_dir)
            print(f"   📁 תיקיית מדיה: {len(media_files)} קבצים")
            for media_file in media_files[:2]:
                print(f"      • {media_file}")
        else:
            print(f"   ❌ תיקיית מדיה לא קיימת")
    
    print(f"\n📊 סיכום 10 הפוסטים הראשונים:")
    print(f"   • פוסטים עם מדיה במסד נתונים: {posts_with_media_in_db}")
    print(f"   • פוסטים ללא מדיה במסד נתונים: {posts_without_media_in_db}")
    
    # בדיקת כל הפוסטים עם div.media ריק
    print(f"\n🔍 בדיקת כל {len(empty_media_posts)} הפוסטים עם div.media ריק:")
    
    total_with_media_in_db = 0
    total_without_media_in_db = 0
    total_not_in_db = 0
    
    for post_id in empty_media_posts:
        cursor.execute("SELECT media_files FROM posts WHERE post_id = ?", (post_id,))
        result = cursor.fetchone()
        
        if result:
            media_files_json = result[0]
            if media_files_json and media_files_json != '[]' and media_files_json != 'null':
                total_with_media_in_db += 1
            else:
                total_without_media_in_db += 1
        else:
            total_not_in_db += 1
    
    print(f"   • פוסטים עם מדיה במסד נתונים: {total_with_media_in_db}")
    print(f"   • פוסטים ללא מדיה במסד נתונים: {total_without_media_in_db}")
    print(f"   • פוסטים לא נמצאו במסד נתונים: {total_not_in_db}")
    
    conn.close()

if __name__ == "__main__":
    check_empty_media_posts()
