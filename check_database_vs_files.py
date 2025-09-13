#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
בדיקת הפער בין מסד הנתונים לקבצי HTML
"""

import os
import sqlite3
import glob

def check_database_vs_files():
    print("🔍 בדיקת הפער בין מסד הנתונים לקבצי HTML")
    print("=" * 60)
    
    # חיבור למסד נתונים
    db_path = "dist/blog/posts.db"
    if not os.path.exists(db_path):
        print(f"❌ מסד נתונים לא נמצא: {db_path}")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # ספירת פוסטים במסד נתונים
    cursor.execute("SELECT COUNT(*) FROM posts")
    total_posts_db = cursor.fetchone()[0]
    
    # ספירת קבצי HTML
    html_files = glob.glob("dist/blog/posts/*.html")
    total_html_files = len(html_files)
    
    print(f"📊 סטטיסטיקות:")
    print(f"   • פוסטים במסד נתונים: {total_posts_db:,}")
    print(f"   • קבצי HTML בפועל: {total_html_files:,}")
    print(f"   • פער: {total_posts_db - total_html_files:,}")
    print()
    
    # בדיקת פוסטים עם מדיה במסד נתונים
    cursor.execute("""
        SELECT COUNT(*) FROM posts 
        WHERE media_files IS NOT NULL 
        AND media_files != '[]' 
        AND media_files != 'null'
    """)
    posts_with_media_db = cursor.fetchone()[0]
    
    print(f"📊 פוסטים עם מדיה במסד נתונים: {posts_with_media_db:,}")
    
    # בדיקת פוסטים עם div.media ריק
    empty_media_count = 0
    posts_with_media_in_files = 0
    
    for html_file in html_files:
        try:
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            if '<div class="media"></div>' in content:
                empty_media_count += 1
            elif '<div class="media-item">' in content:
                posts_with_media_in_files += 1
                
        except Exception as e:
            print(f"❌ שגיאה בקריאת {html_file}: {e}")
    
    print(f"📊 בקבצי HTML:")
    print(f"   • פוסטים עם div.media ריק: {empty_media_count}")
    print(f"   • פוסטים עם מדיה (div.media-item): {posts_with_media_in_files}")
    print(f"   • פוסטים ללא מדיה כלל: {total_html_files - empty_media_count - posts_with_media_in_files}")
    print()
    
    # בדיקת דוגמאות פוסטים עם div.media ריק
    print("🔍 דוגמאות פוסטים עם div.media ריק:")
    count = 0
    for html_file in html_files[:20]:  # 20 קבצים ראשונים
        try:
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            if '<div class="media"></div>' in content:
                post_id = os.path.basename(html_file).replace('.html', '').replace('fb_', '')
                print(f"   {count + 1}. {post_id}")
                count += 1
                if count >= 5:
                    break
        except Exception as e:
            continue
    
    conn.close()

if __name__ == "__main__":
    check_database_vs_files()
