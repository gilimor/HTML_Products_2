#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
תיקון מדיה חסרה - חיפוש והעתקה של קבצי מדיה חסרים
"""

import os
import shutil
from pathlib import Path
import re

def fix_missing_media():
    """תיקון מדיה חסרה"""
    print("🔍 מחפש מדיה חסרה...")
    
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
            
            # חיפוש תמונות
            img_matches = re.findall(r'<img[^>]*src="([^"]+)"', content)
            for img_src in img_matches:
                # הסרת נתיב יחסי
                img_name = os.path.basename(img_src)
                if img_name and not img_name.startswith('http') and img_name not in existing_media:
                    missing_media.add(img_name)
            
            # חיפוש וידאו
            video_matches = re.findall(r'<source[^>]*src="([^"]+)"', content)
            for video_src in video_matches:
                video_name = os.path.basename(video_src)
                if video_name and not video_name.startswith('http') and video_name not in existing_media:
                    missing_media.add(video_name)
                    
        except Exception as e:
            print(f"  ❌ שגיאה בעיבוד {html_file.name}: {e}")
    
    print(f"🔍 נמצאו {len(missing_media)} קבצי מדיה חסרים")
    
    # חיפוש והעתקה של קבצים חסרים
    copied_count = 0
    for missing_file in missing_media:
        found = False
        
        # חיפוש בתיקיית Facebook posts
        if facebook_posts_dir.exists():
            for media_file in facebook_posts_dir.rglob(missing_file):
                try:
                    dest_file = media_dir / missing_file
                    shutil.copy2(media_file, dest_file)
                    existing_media.add(missing_file)
                    copied_count += 1
                    print(f"  ✅ הועתק: {missing_file}")
                    found = True
                    break
                except Exception as e:
                    print(f"  ❌ שגיאה בהעתקת {missing_file}: {e}")
        
        if not found:
            print(f"  ⚠️ לא נמצא: {missing_file}")
    
    print(f"✅ הועתקו {copied_count} קבצי מדיה")
    
    # תיקון נתיבי מדיה בפוסטים
    print("🔧 מתקן נתיבי מדיה...")
    updated_count = 0
    
    for html_file in posts_dir.glob("fb_*.html"):
        try:
            content = html_file.read_text(encoding='utf-8')
            original_content = content
            
            # תיקון נתיבי תמונות
            def fix_img_path(match):
                src = match.group(1)
                img_name = os.path.basename(src)
                if img_name in existing_media and not src.startswith('../media/'):
                    return f'src="../media/{img_name}"'
                return match.group(0)
            
            content = re.sub(r'src="([^"]+)"', fix_img_path, content)
            
            # שמירת הקובץ אם השתנה
            if content != original_content:
                html_file.write_text(content, encoding='utf-8')
                updated_count += 1
                print(f"  ✅ עודכן: {html_file.name}")
                
        except Exception as e:
            print(f"  ❌ שגיאה בעיבוד {html_file.name}: {e}")
    
    print(f"✅ עודכנו {updated_count} פוסטים!")
    print(f"📊 סה\"כ {len(existing_media)} קבצי מדיה זמינים")

if __name__ == "__main__":
    fix_missing_media()
