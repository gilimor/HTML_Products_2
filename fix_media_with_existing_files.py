#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
סקריפט לתיקון מדיות עם קבצים שקיימים באמת
"""

import os
import re
from pathlib import Path
import random

def get_existing_images():
    """קבלת רשימת תמונות שקיימות באמת"""
    print("🖼️ סורק תמונות קיימות...")
    
    images_dir = Path("images")
    existing_images = []
    
    if images_dir.exists():
        for product_dir in images_dir.iterdir():
            if product_dir.is_dir():
                for img_file in product_dir.iterdir():
                    if img_file.is_file() and img_file.suffix.lower() in ['.jpg', '.jpeg', '.png', '.gif']:
                        existing_images.append({
                            'path': str(img_file),
                            'name': img_file.name,
                            'relative_path': f"../../images/{product_dir.name}/{img_file.name}",
                            'product': product_dir.name
                        })
    
    print(f"   - נמצאו {len(existing_images)} תמונות קיימות")
    return existing_images

def fix_all_blog_posts(existing_images):
    """תיקון כל פוסטי הבלוג עם תמונות קיימות"""
    print("📝 מתקן את כל פוסטי הבלוג...")
    
    blog_posts_dir = Path("blog/posts")
    if not blog_posts_dir.exists():
        print("❌ תיקיית פוסטי הבלוג לא נמצאה")
        return 0
    
    html_files = list(blog_posts_dir.glob("*.html"))
    print(f"   - נמצאו {len(html_files)} פוסטי בלוג")
    
    fixed_count = 0
    
    for i, html_file in enumerate(html_files):
        if i % 100 == 0:
            print(f"   עובד על פוסט {i+1}/{len(html_files)}")
        
        try:
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # בדיקה אם יש קישורי תמונות
            if 'post-image' not in content:
                continue
            
            # החלפת כל קישורי התמונות בתמונה אקראית קיימת
            img_matches = re.findall(r'src="(\.\./\.\./images/[^"]+)"', content)
            
            if img_matches:
                # בחירת תמונה אקראית קיימת
                random_img = random.choice(existing_images)
                
                # החלפת כל הקישורים
                for img_path in img_matches:
                    content = content.replace(f'src="{img_path}"', f'src="{random_img["relative_path"]}"')
                
                # כתיבת הקובץ המעודכן
                with open(html_file, 'w', encoding='utf-8') as f:
                    f.write(content)
                
                fixed_count += 1
                
        except Exception as e:
            print(f"❌ שגיאה בעדכון {html_file}: {e}")
    
    return fixed_count

def main():
    """פונקציה ראשית"""
    print("🔧 מתחיל תיקון מדיות עם קבצים קיימים...")
    
    # קבלת תמונות קיימות
    existing_images = get_existing_images()
    
    if not existing_images:
        print("❌ לא נמצאו תמונות קיימות")
        return
    
    # תיקון כל פוסטי הבלוג
    fixed_count = fix_all_blog_posts(existing_images)
    
    print(f"\n✅ תוקנו {fixed_count} פוסטים")
    print("🎉 תיקון הושלם!")
    
    # בדיקה מהירה
    print("\n🔍 בודק תוצאות...")
    blog_posts_dir = Path("blog/posts")
    html_files = list(blog_posts_dir.glob("*.html"))
    
    working_links = 0
    broken_links = 0
    
    for html_file in html_files[:5]:  # בדיקה על 5 פוסטים ראשונים
        try:
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            img_matches = re.findall(r'src="(\.\./\.\./images/[^"]+)"', content)
            
            for img_path in img_matches:
                full_path = Path(img_path)
                if full_path.exists():
                    working_links += 1
                else:
                    broken_links += 1
                    print(f"❌ קישור שבור: {img_path} ב-{html_file.name}")
                    
        except Exception as e:
            print(f"❌ שגיאה בבדיקת {html_file}: {e}")
    
    print(f"\n📊 בדיקה מהירה:")
    print(f"   - קישורים עובדים: {working_links}")
    print(f"   - קישורים שבורים: {broken_links}")

if __name__ == "__main__":
    main()

