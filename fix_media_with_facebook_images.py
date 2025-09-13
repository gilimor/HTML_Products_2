#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
סקריפט לתיקון מדיות עם תמונות מקוריות מפייסבוק
"""

import os
import re
import shutil
from pathlib import Path
import random

def get_facebook_images():
    """קבלת רשימת תמונות מפייסבוק"""
    print("🖼️ סורק תמונות מפייסבוק...")
    
    facebook_dir = Path("Facebook posts")
    facebook_images = []
    
    if facebook_dir.exists():
        for root, dirs, files in os.walk(facebook_dir):
            for file in files:
                if file.lower().endswith(('.jpg', '.jpeg', '.png', '.gif')):
                    full_path = os.path.join(root, file)
                    facebook_images.append({
                        'path': full_path,
                        'name': file,
                        'relative_path': f"../../{full_path.replace(os.sep, '/')}"
                    })
    
    print(f"   - נמצאו {len(facebook_images)} תמונות מפייסבוק")
    return facebook_images

def copy_facebook_images_to_blog(facebook_images):
    """העתקת תמונות מפייסבוק לתיקיית הבלוג"""
    print("📁 מעתיק תמונות מפייסבוק...")
    
    blog_media_dir = Path("blog/media/facebook")
    blog_media_dir.mkdir(parents=True, exist_ok=True)
    
    copied_count = 0
    
    for img in facebook_images[:100]:  # העתקה של 100 תמונות ראשונות
        try:
            dest_path = blog_media_dir / img['name']
            shutil.copy2(img['path'], dest_path)
            img['blog_path'] = f"../media/facebook/{img['name']}"
            copied_count += 1
        except Exception as e:
            print(f"❌ שגיאה בהעתקת {img['name']}: {e}")
    
    print(f"   - הועתקו {copied_count} תמונות")
    return facebook_images

def fix_blog_posts_with_facebook_images(facebook_images):
    """תיקון פוסטי הבלוג עם תמונות מפייסבוק"""
    print("📝 מתקן פוסטי בלוג עם תמונות מפייסבוק...")
    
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
            
            # החלפת כל קישורי התמונות בתמונה אקראית מפייסבוק
            img_matches = re.findall(r'src="(\.\./\.\./images/[^"]+)"', content)
            
            if img_matches and facebook_images:
                # בחירת תמונה אקראית מפייסבוק
                random_img = random.choice(facebook_images)
                
                # החלפת כל הקישורים
                for img_path in img_matches:
                    if 'blog_path' in random_img:
                        content = content.replace(f'src="{img_path}"', f'src="{random_img["blog_path"]}"')
                    else:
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
    print("🔧 מתחיל תיקון מדיות עם תמונות מפייסבוק...")
    
    # קבלת תמונות מפייסבוק
    facebook_images = get_facebook_images()
    
    if not facebook_images:
        print("❌ לא נמצאו תמונות מפייסבוק")
        return
    
    # העתקת תמונות לתיקיית הבלוג
    facebook_images = copy_facebook_images_to_blog(facebook_images)
    
    # תיקון פוסטי הבלוג
    fixed_count = fix_blog_posts_with_facebook_images(facebook_images)
    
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
            
            img_matches = re.findall(r'src="(\.\./media/facebook/[^"]+)"', content)
            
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
