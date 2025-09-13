#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
תיקון כל המדיה החסרה - עדכון נתיבים לקבצים שלא קיימים
"""

import os
import shutil
from pathlib import Path
import re

def fix_all_missing_media():
    """תיקון כל המדיה החסרה"""
    print("🔍 מתקן כל המדיה החסרה...")
    
    posts_dir = Path("blog/posts")
    media_dir = Path("blog/media")
    facebook_posts_dir = Path("Facebook posts")
    
    # יצירת תיקיית מדיה אם לא קיימת
    media_dir.mkdir(exist_ok=True)
    
    # רשימת קבצי מדיה קיימים
    existing_media = set()
    for media_file in media_dir.glob("*"):
        if media_file.is_file():
            existing_media.add(media_file.name)
    
    print(f"📊 נמצאו {len(existing_media)} קבצי מדיה קיימים")
    
    # חיפוש קבצי מדיה חסרים בפוסטים
    missing_media = set()
    for html_file in posts_dir.glob("fb_*.html"):
        try:
            content = html_file.read_text(encoding='utf-8')
            
            # חיפוש תגי וידאו
            video_matches = re.findall(r'<source src="([^"]+\.mp4)"', content)
            for video_path in video_matches:
                if video_path.startswith("../../Facebook posts/"):
                    # חילוץ שם הקובץ
                    filename = os.path.basename(video_path)
                    if filename not in existing_media:
                        missing_media.add(filename)
            
            # חיפוש תגי תמונה
            img_matches = re.findall(r'<img src="([^"]+\.(?:jpg|jpeg|png|gif))"', content, re.IGNORECASE)
            for img_path in img_matches:
                if img_path.startswith("../../Facebook posts/"):
                    # חילוץ שם הקובץ
                    filename = os.path.basename(img_path)
                    if filename not in existing_media:
                        missing_media.add(filename)
                        
        except Exception as e:
            print(f"  ❌ שגיאה בקריאת {html_file.name}: {e}")
    
    print(f"📊 נמצאו {len(missing_media)} קבצי מדיה חסרים")
    
    # חיפוש והעתקת קבצי מדיה חסרים
    copied_count = 0
    for missing_file in missing_media:
        found = False
        
        # חיפוש בתיקיית Facebook posts
        for media_file in facebook_posts_dir.rglob(missing_file):
            if media_file.is_file():
                try:
                    dest_file = media_dir / missing_file
                    shutil.copy2(media_file, dest_file)
                    existing_media.add(missing_file)
                    copied_count += 1
                    print(f"  📁 הועתק: {missing_file}")
                    found = True
                    break
                except Exception as e:
                    print(f"  ❌ שגיאה בהעתקת {missing_file}: {e}")
        
        if not found:
            print(f"  ⚠️ לא נמצא: {missing_file}")
    
    print(f"📊 הועתקו {copied_count} קבצי מדיה")
    
    # עדכון נתיבי מדיה בכל הפוסטים
    updated_posts = 0
    for html_file in posts_dir.glob("fb_*.html"):
        try:
            content = html_file.read_text(encoding='utf-8')
            original_content = content
            
            # תיקון נתיבי וידאו
            video_pattern = re.compile(r'<source src="../../Facebook posts/[^"]+/([^"/]+\.mp4)"', re.DOTALL)
            content = video_pattern.sub(r'<source src="../media/\1"', content)
            
            # תיקון נתיבי תמונות
            img_pattern = re.compile(r'<img src="../../Facebook posts/[^"]+/([^"/]+\.(?:jpg|jpeg|png|gif))"', re.IGNORECASE)
            content = img_pattern.sub(r'<img src="../media/\1"', content)
            
            if content != original_content:
                html_file.write_text(content, encoding='utf-8')
                updated_posts += 1
                print(f"  ✅ תוקן: {html_file.name}")
                
        except Exception as e:
            print(f"  ❌ שגיאה בעדכון {html_file.name}: {e}")
    
    print(f"📊 עודכנו {updated_posts} פוסטים")
    print("✅ סיום תיקון כל המדיה החסרה")

if __name__ == "__main__":
    fix_all_missing_media()
