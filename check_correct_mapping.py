#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
בדיקת התאמה נכונה בין מסד הנתונים לקבצי HTML
"""

import os
import sqlite3
import glob

def check_correct_mapping():
    print("🔍 בדיקת התאמה נכונה בין מסד הנתונים לקבצי HTML")
    print("=" * 60)
    
    # חיבור למסד נתונים
    db_path = "dist/blog/posts.db"
    if not os.path.exists(db_path):
        print(f"❌ מסד נתונים לא נמצא: {db_path}")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # דוגמאות post_id ממסד הנתונים
    print("📊 דוגמאות post_id ממסד הנתונים:")
    cursor.execute("SELECT post_id FROM posts LIMIT 5")
    db_post_ids = [row[0] for row in cursor.fetchall()]
    
    for i, post_id in enumerate(db_post_ids, 1):
        print(f"   {i}. {post_id}")
    
    # בדיקת התאמה נכונה
    print(f"\n🔍 בדיקת התאמה נכונה:")
    
    matches_found = 0
    total_checked = 0
    
    for db_post_id in db_post_ids:
        total_checked += 1
        
        # הסרת fb_ מהתחלה
        clean_post_id = db_post_id.replace('fb_', '')
        
        # חיפוש קובץ HTML
        html_file = f"dist/blog/posts/fb_fb_{clean_post_id}.html"
        
        if os.path.exists(html_file):
            print(f"   ✅ התאמה: {db_post_id} -> {os.path.basename(html_file)}")
            matches_found += 1
        else:
            print(f"   ❌ לא נמצא: {db_post_id} -> {os.path.basename(html_file)}")
    
    print(f"\n📊 סיכום:")
    print(f"   • נבדקו: {total_checked} פוסטים")
    print(f"   • נמצאו התאמות: {matches_found}")
    print(f"   • אחוז התאמה: {(matches_found/total_checked)*100:.1f}%")
    
    # בדיקת פוסטים עם מדיה במסד הנתונים
    print(f"\n🔍 בדיקת פוסטים עם מדיה במסד הנתונים:")
    cursor.execute("""
        SELECT post_id, media_files 
        FROM posts 
        WHERE media_files IS NOT NULL 
        AND media_files != '[]' 
        AND media_files != 'null'
        LIMIT 5
    """)
    
    posts_with_media = cursor.fetchall()
    print(f"   • נמצאו {len(posts_with_media)} פוסטים עם מדיה במסד הנתונים")
    
    for i, (post_id, media_files) in enumerate(posts_with_media, 1):
        print(f"\n   --- פוסט {i}: {post_id} ---")
        
        # בדיקת קובץ HTML
        clean_post_id = post_id.replace('fb_', '')
        html_file = f"dist/blog/posts/fb_fb_{clean_post_id}.html"
        
        if os.path.exists(html_file):
            print(f"      ✅ קובץ HTML קיים: {os.path.basename(html_file)}")
            
            # בדיקת תוכן הקובץ
            try:
                with open(html_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                if '<div class="media"></div>' in content:
                    print(f"      ❌ יש div.media ריק")
                elif '<div class="media-item">' in content:
                    print(f"      ✅ יש מדיה עובדת")
                else:
                    print(f"      ❓ אין div.media כלל")
                    
            except Exception as e:
                print(f"      ❌ שגיאה בקריאת קובץ: {e}")
        else:
            print(f"      ❌ קובץ HTML לא קיים")
    
    conn.close()

if __name__ == "__main__":
    check_correct_mapping()
