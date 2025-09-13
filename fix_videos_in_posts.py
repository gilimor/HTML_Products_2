#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
תיקון סרטונים בפוסטים - החלפת img ב-video עבור קבצי mp4
"""

import os
import re
from pathlib import Path

def fix_videos_in_posts():
    """תיקון סרטונים בפוסטים"""
    print("🎬 מתקן סרטונים בפוסטים...")
    
    blog_posts_dir = Path("blog/posts")
    fixed_count = 0
    
    for html_file in blog_posts_dir.glob("*.html"):
        try:
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # חיפוש img tags עם mp4
            img_pattern = r'<img\s+src="([^"]*\.mp4)"[^>]*>'
            matches = re.findall(img_pattern, content)
            
            if matches:
                print(f"   🎬 מתקן: {html_file.name}")
                
                # החלפת img ב-video עבור mp4
                def replace_img_with_video(match):
                    src = match.group(1)
                    alt = match.group(0)
                    # חילוץ alt text אם קיים
                    alt_match = re.search(r'alt="([^"]*)"', alt)
                    alt_text = alt_match.group(1) if alt_match else "סרטון"
                    
                    return f'<video controls style="max-width: 100%; height: auto; border-radius: 10px; margin: 10px 0; box-shadow: 0 4px 8px rgba(0,0,0,0.1);">\n        <source src="{src}" type="video/mp4">\n        {alt_text}\n    </video>'
                
                # החלפה
                new_content = re.sub(img_pattern, replace_img_with_video, content)
                
                # כתיבת הקובץ המעודכן
                with open(html_file, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                
                fixed_count += 1
                print(f"     ✅ תוקן: {len(matches)} סרטון(ים)")
        
        except Exception as e:
            print(f"   ❌ שגיאה ב-{html_file.name}: {e}")
    
    print(f"\n📊 תוצאות:")
    print(f"   - פוסטים שתוקנו: {fixed_count}")
    print(f"   ✅ תיקון סרטונים הושלם!")

if __name__ == "__main__":
    fix_videos_in_posts()

