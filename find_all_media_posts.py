#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
מציאת כל הפוסטים עם מדיה שצריכים תיקון
"""

import os
import sqlite3
import json
import glob

def find_all_media_posts():
    print("🔍 מציאת כל הפוסטים עם מדיה שצריכים תיקון")
    print("=" * 60)
    
    # חיבור למסד נתונים
    db_path = "dist/blog/posts.db"
    if not os.path.exists(db_path):
        print(f"❌ מסד נתונים לא נמצא: {db_path}")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # מציאת כל הפוסטים עם מדיה במסד הנתונים
    print("📊 חיפוש פוסטים עם מדיה במסד הנתונים...")
    cursor.execute("""
        SELECT post_id, media_files, title, content 
        FROM posts 
        WHERE media_files IS NOT NULL 
        AND media_files != '[]' 
        AND media_files != 'null'
    """)
    
    posts_with_media = cursor.fetchall()
    print(f"📊 נמצאו {len(posts_with_media)} פוסטים עם מדיה במסד הנתונים")
    
    # בדיקת קבצי HTML קיימים
    html_files = glob.glob("dist/blog/posts/*.html")
    print(f"📁 נמצאו {len(html_files)} קבצי HTML")
    
    # בדיקת התאמה
    print(f"\n🔍 בדיקת התאמה בין מסד הנתונים לקבצי HTML...")
    
    posts_to_fix = []
    posts_already_fixed = []
    posts_no_html = []
    
    for i, (post_id, media_files_json, title, content) in enumerate(posts_with_media, 1):
        if i % 500 == 0:
            print(f"   בדיקה {i}/{len(posts_with_media)}...")
        
        # בדיקת קובץ HTML
        clean_post_id = post_id.replace('fb_', '')
        html_file = f"dist/blog/posts/fb_fb_{clean_post_id}.html"
        
        if not os.path.exists(html_file):
            posts_no_html.append((post_id, title))
            continue
        
        # בדיקת תוכן הקובץ
        try:
            with open(html_file, 'r', encoding='utf-8') as f:
                html_content = f.read()
            
            if '<div class="media-item">' in html_content:
                posts_already_fixed.append((post_id, title))
            elif '<div class="media"></div>' in html_content:
                posts_to_fix.append((post_id, media_files_json, title, content))
            else:
                # פוסט ללא div.media כלל - צריך להוסיף
                posts_to_fix.append((post_id, media_files_json, title, content))
                
        except Exception as e:
            print(f"❌ שגיאה בקריאת {html_file}: {e}")
    
    print(f"\n📊 סיכום:")
    print(f"   • פוסטים עם מדיה במסד הנתונים: {len(posts_with_media)}")
    print(f"   • פוסטים שכבר תוקנו: {len(posts_already_fixed)}")
    print(f"   • פוסטים שצריכים תיקון: {len(posts_to_fix)}")
    print(f"   • פוסטים ללא קובץ HTML: {len(posts_no_html)}")
    
    # בדיקת דוגמאות פוסטים שצריכים תיקון
    if posts_to_fix:
        print(f"\n🔍 דוגמאות פוסטים שצריכים תיקון:")
        for i, (post_id, media_files_json, title, content) in enumerate(posts_to_fix[:5], 1):
            print(f"   {i}. {post_id}")
            print(f"      כותרת: {title[:50] if title else 'None'}...")
            
            # בדיקת מדיה
            try:
                media_list = json.loads(media_files_json)
                print(f"      מדיה: {len(media_list)} קבצים")
            except Exception as e:
                print(f"      שגיאה בפענוח JSON: {e}")
    
    # בדיקת דוגמאות פוסטים ללא קובץ HTML
    if posts_no_html:
        print(f"\n🔍 דוגמאות פוסטים ללא קובץ HTML:")
        for i, (post_id, title) in enumerate(posts_no_html[:5], 1):
            print(f"   {i}. {post_id}")
            print(f"      כותרת: {title[:50] if title else 'None'}...")
    
    conn.close()
    
    return posts_to_fix, posts_already_fixed, posts_no_html

if __name__ == "__main__":
    find_all_media_posts()
