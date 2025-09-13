#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
תיקון נתיבי מדיה בכל הפוסטים
"""

import re
from pathlib import Path
import shutil

def fix_all_media_paths():
    """תיקון נתיבי מדיה בכל הפוסטים"""
    print("🔧 מתקן נתיבי מדיה בכל הפוסטים...")
    
    posts_dir = Path("blog/posts")
    media_dir = Path("blog/media")
    
    # יצירת תיקיית מדיה אם לא קיימת
    media_dir.mkdir(exist_ok=True)
    
    # חיפוש קבצי מדיה קיימים
    existing_media = {}
    for media_file in media_dir.glob("*"):
        if media_file.is_file():
            existing_media[media_file.name] = media_file
    
    # חיפוש קבצי מדיה נוספים בתיקיית Facebook posts
    facebook_posts_dir = Path("Facebook posts")
    if facebook_posts_dir.exists():
        print("  🔍 מחפש קבצי וידאו...")
        for media_file in facebook_posts_dir.rglob("*.mp4"):
            dest_file = media_dir / media_file.name
            if not dest_file.exists():
                try:
                    shutil.copy2(media_file, dest_file)
                    existing_media[media_file.name] = dest_file
                    print(f"  📁 הועתק: {media_file.name}")
                except Exception as e:
                    print(f"  ❌ שגיאה בהעתקת {media_file.name}: {e}")
        
        print("  🔍 מחפש קבצי תמונות...")
        for media_file in facebook_posts_dir.rglob("*.jpg"):
            dest_file = media_dir / media_file.name
            if not dest_file.exists():
                try:
                    shutil.copy2(media_file, dest_file)
                    existing_media[media_file.name] = dest_file
                    print(f"  📁 הועתק: {media_file.name}")
                except Exception as e:
                    print(f"  ❌ שגיאה בהעתקת {media_file.name}: {e}")
    
    print(f"📊 נמצאו {len(existing_media)} קבצי מדיה")
    
    # תיקון נתיבי מדיה בכל הפוסטים
    updated_count = 0
    for html_file in posts_dir.glob("fb_*.html"):
        try:
            content = html_file.read_text(encoding='utf-8')
            original_content = content
            
            # תיקון נתיבי וידאו
            video_pattern = r'<source src="[^"]*/([^/"]+\.mp4)"'
            video_matches = re.findall(video_pattern, content)
            for video_file in video_matches:
                if video_file in existing_media:
                    content = re.sub(
                        r'<source src="[^"]*' + re.escape(video_file) + r'"',
                        f'<source src="{video_file}"',
                        content
                    )
            
            # תיקון נתיבי תמונות
            img_pattern = r'<img[^>]*src="[^"]*/([^/"]+\.(jpg|jpeg|png|gif))"'
            img_matches = re.findall(img_pattern, content)
            for img_file, ext in img_matches:
                full_name = f"{img_file}.{ext}" if not img_file.endswith(ext) else img_file
                if full_name in existing_media:
                    content = re.sub(
                        r'<img([^>]*)src="[^"]*' + re.escape(full_name) + r'"',
                        f'<img\\1src="{full_name}"',
                        content
                    )
            
            # שמירת הקובץ אם השתנה
            if content != original_content:
                html_file.write_text(content, encoding='utf-8')
                updated_count += 1
                print(f"  ✅ עודכן: {html_file.name}")
                
        except Exception as e:
            print(f"  ❌ שגיאה בעיבוד {html_file.name}: {e}")
    
    print(f"✅ עודכנו {updated_count} פוסטים!")

if __name__ == "__main__":
    fix_all_media_paths()

