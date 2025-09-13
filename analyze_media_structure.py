#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
ניתוח מבנה המדיה - בדיקת הקשר בין פוסטים למדיה
"""

import os
import sqlite3
import json
import glob

def analyze_media_structure():
    print("🔍 ניתוח מבנה המדיה")
    print("=" * 50)
    
    # חיבור למסד נתונים
    db_path = "dist/blog/posts.db"
    if not os.path.exists(db_path):
        print(f"❌ מסד נתונים לא נמצא: {db_path}")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # בדיקת פוסטים עם div.media ריק
    print("📊 בדיקת פוסטים עם div.media ריק...")
    
    # קריאת רשימת פוסטים עם div.media ריק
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
    
    print(f"   • נמצאו {len(empty_media_posts)} פוסטים עם div.media ריק")
    
    # בדיקת 5 פוסטים ראשונים
    print("\n🔍 בדיקת 5 פוסטים ראשונים:")
    
    for i, post_id in enumerate(empty_media_posts[:5], 1):
        print(f"\n--- פוסט {i}: {post_id} ---")
        
        # בדיקת קיום תיקיית מדיה
        media_dir = f"dist/blog/media/{post_id}"
        if os.path.exists(media_dir):
            media_files = os.listdir(media_dir)
            print(f"   ✅ תיקיית מדיה קיימת: {len(media_files)} קבצים")
            for media_file in media_files[:3]:  # 3 קבצים ראשונים
                print(f"      • {media_file}")
        else:
            print(f"   ❌ תיקיית מדיה לא קיימת: {media_dir}")
        
        # בדיקת מסד נתונים
        cursor.execute("SELECT post_id, media_files FROM posts WHERE post_id = ?", (post_id,))
        result = cursor.fetchone()
        
        if result:
            db_post_id, media_files_json = result
            print(f"   📊 במסד נתונים:")
            print(f"      • post_id: {db_post_id}")
            print(f"      • media_files: {media_files_json[:100] if media_files_json else 'None'}...")
            
            if media_files_json:
                try:
                    media_list = json.loads(media_files_json)
                    print(f"      • מספר קבצי מדיה: {len(media_list)}")
                    for j, media_file in enumerate(media_list[:2]):  # 2 קבצים ראשונים
                        print(f"         {j+1}. {media_file}")
                except Exception as e:
                    print(f"      ❌ שגיאה בפענוח JSON: {e}")
            else:
                print(f"      ❌ אין קבצי מדיה במסד נתונים")
        else:
            print(f"   ❌ פוסט לא נמצא במסד נתונים")
    
    conn.close()
    
    # בדיקת תיקיות מדיה קיימות
    print(f"\n📁 בדיקת תיקיות מדיה קיימות:")
    media_base_dir = "dist/blog/media"
    if os.path.exists(media_base_dir):
        media_dirs = [d for d in os.listdir(media_base_dir) if os.path.isdir(os.path.join(media_base_dir, d))]
        print(f"   • מספר תיקיות מדיה: {len(media_dirs)}")
        
        # בדיקת חפיפה עם פוסטים עם div.media ריק
        empty_media_set = set(empty_media_posts)
        media_dirs_set = set(media_dirs)
        
        overlap = empty_media_set.intersection(media_dirs_set)
        print(f"   • פוסטים עם div.media ריק שיש להם תיקיית מדיה: {len(overlap)}")
        
        if overlap:
            print(f"   • דוגמאות: {list(overlap)[:5]}")
    else:
        print(f"   ❌ תיקיית מדיה בסיסית לא קיימת")

if __name__ == "__main__":
    analyze_media_structure()
