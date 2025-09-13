#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
סקריפט לתיקון קישורי תמונות שבורים
"""

import os
import re
from pathlib import Path
import random

def get_available_images():
    """קבלת רשימת תמונות זמינות"""
    print("🖼️ סורק תמונות זמינות...")
    
    images_dir = Path("images")
    available_images = []
    
    if images_dir.exists():
        for product_dir in images_dir.iterdir():
            if product_dir.is_dir():
                for img_file in product_dir.iterdir():
                    if img_file.is_file() and img_file.suffix.lower() in ['.jpg', '.jpeg', '.png', '.gif']:
                        available_images.append({
                            'path': str(img_file),
                            'name': img_file.name,
                            'relative_path': f"../../images/{product_dir.name}/{img_file.name}",
                            'product': product_dir.name
                        })
    
    print(f"   - נמצאו {len(available_images)} תמונות")
    return available_images

def fix_broken_links_in_file(html_file, available_images):
    """תיקון קישורים שבורים בקובץ HTML"""
    try:
        with open(html_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # חיפוש קישורי תמונות
        img_matches = re.findall(r'src="(\.\./\.\./images/[^"]+)"', content)
        
        if not img_matches:
            return False
        
        # בדיקה אם יש קישורים שבורים
        has_broken_links = False
        for img_path in img_matches:
            full_path = Path(img_path)
            if not full_path.exists():
                has_broken_links = True
                break
        
        if not has_broken_links:
            return False
        
        # החלפת כל הקישורים השבורים בתמונה אקראית
        for img_path in img_matches:
            full_path = Path(img_path)
            if not full_path.exists():
                # בחירת תמונה אקראית
                random_img = random.choice(available_images)
                content = content.replace(f'src="{img_path}"', f'src="{random_img["relative_path"]}"')
        
        # כתיבת הקובץ המעודכן
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return True
        
    except Exception as e:
        print(f"❌ שגיאה בתיקון {html_file}: {e}")
        return False

def main():
    """פונקציה ראשית"""
    print("🔧 מתחיל תיקון קישורי תמונות שבורים...")
    
    # קבלת תמונות זמינות
    available_images = get_available_images()
    
    if not available_images:
        print("❌ לא נמצאו תמונות זמינות")
        return
    
    # עיבוד פוסטי בלוג
    blog_posts_dir = Path("blog/posts")
    if not blog_posts_dir.exists():
        print("❌ תיקיית פוסטי הבלוג לא נמצאה")
        return
    
    html_files = list(blog_posts_dir.glob("*.html"))
    print(f"📝 נמצאו {len(html_files)} פוסטי בלוג")
    
    fixed_count = 0
    
    for i, html_file in enumerate(html_files):
        if i % 100 == 0:
            print(f"   עובד על פוסט {i+1}/{len(html_files)}")
        
        if fix_broken_links_in_file(html_file, available_images):
            fixed_count += 1
    
    print(f"\n✅ תוקנו {fixed_count} פוסטים")
    print("🎉 תיקון קישורי התמונות הושלם!")

if __name__ == "__main__":
    main()

