#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
בדיקת פורמט post_id במסד הנתונים לעומת קבצי HTML
"""

import os
import sqlite3
import glob

def check_post_id_format():
    print("🔍 בדיקת פורמט post_id")
    print("=" * 50)
    
    # חיבור למסד נתונים
    db_path = "dist/blog/posts.db"
    if not os.path.exists(db_path):
        print(f"❌ מסד נתונים לא נמצא: {db_path}")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # דוגמאות post_id ממסד הנתונים
    print("📊 דוגמאות post_id ממסד הנתונים:")
    cursor.execute("SELECT post_id FROM posts LIMIT 10")
    db_post_ids = cursor.fetchall()
    
    for i, (post_id,) in enumerate(db_post_ids, 1):
        print(f"   {i}. {post_id}")
    
    # דוגמאות post_id מקבצי HTML
    print(f"\n📁 דוגמאות post_id מקבצי HTML:")
    html_files = glob.glob("dist/blog/posts/*.html")
    
    for i, html_file in enumerate(html_files[:10], 1):
        filename = os.path.basename(html_file)
        # הסרת .html ו-fb_
        post_id = filename.replace('.html', '').replace('fb_', '')
        print(f"   {i}. {post_id} (מקובץ: {filename})")
    
    # בדיקת התאמה
    print(f"\n🔍 בדיקת התאמה:")
    
    # נסיון למצוא פוסט אחד שמתאים
    cursor.execute("SELECT post_id FROM posts LIMIT 1")
    db_post_id = cursor.fetchone()[0]
    print(f"   • post_id ממסד נתונים: {db_post_id}")
    
    # חיפוש בקובץ HTML
    html_file = f"dist/blog/posts/fb_{db_post_id}.html"
    if os.path.exists(html_file):
        print(f"   ✅ נמצא קובץ HTML: {html_file}")
    else:
        print(f"   ❌ לא נמצא קובץ HTML: {html_file}")
        
        # חיפוש דומה
        print(f"   🔍 חיפוש דומה...")
        for html_file in html_files[:5]:
            filename = os.path.basename(html_file)
            if db_post_id in filename:
                print(f"      ✅ נמצא דומה: {filename}")
                break
        else:
            print(f"      ❌ לא נמצא דומה")
    
    # בדיקת הפורמט
    print(f"\n📝 ניתוח פורמט:")
    print(f"   • post_id במסד נתונים: {db_post_id}")
    print(f"   • אורך: {len(db_post_id)} תווים")
    print(f"   • מכיל fb_: {'fb_' in db_post_id}")
    
    # בדיקת קבצי HTML עם fb_
    fb_files = [f for f in html_files if 'fb_fb_' in f]
    print(f"   • קבצי HTML עם fb_fb_: {len(fb_files)}")
    
    if fb_files:
        print(f"   • דוגמה: {os.path.basename(fb_files[0])}")
    
    conn.close()

if __name__ == "__main__":
    check_post_id_format()
