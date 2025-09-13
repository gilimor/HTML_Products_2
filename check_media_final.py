#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
בדיקה סופית של תיקון המדיות
"""

import os
import re
from pathlib import Path

def check_blog_posts():
    """בדיקת פוסטי הבלוג"""
    print("🔍 בודק תוצאות תיקון המדיות...")
    
    blog_posts_dir = Path("blog/posts")
    if not blog_posts_dir.exists():
        print("❌ תיקיית פוסטי הבלוג לא נמצאה")
        return
    
    html_files = list(blog_posts_dir.glob("*.html"))
    print(f"📊 סה\"כ פוסטי בלוג: {len(html_files)}")
    
    # סטטיסטיקות
    posts_with_media = 0
    posts_with_text = 0
    posts_with_both = 0
    posts_empty = 0
    
    for html_file in html_files:
        try:
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            has_media = 'post-image' in content
            has_text = '<div class="content">' in content and '</div>' in content and len(content.split('<div class="content">')[1].split('</div>')[0].strip()) > 0
            has_no_media_message = 'פוסט טקסט בלבד' in content
            
            if has_media and has_text:
                posts_with_both += 1
            elif has_media:
                posts_with_media += 1
            elif has_text:
                posts_with_text += 1
            elif has_no_media_message:
                posts_empty += 1
                
        except Exception as e:
            print(f"❌ שגיאה בקריאת {html_file}: {e}")
    
    print(f"\n📈 סטטיסטיקות:")
    print(f"   - פוסטים עם מדיה וטקסט: {posts_with_both}")
    print(f"   - פוסטים עם מדיה בלבד: {posts_with_media}")
    print(f"   - פוסטים עם טקסט בלבד: {posts_with_text}")
    print(f"   - פוסטים ריקים: {posts_empty}")
    
    total_processed = posts_with_media + posts_with_text + posts_with_both
    print(f"\n✅ סה\"כ פוסטים מעובדים: {total_processed}")
    print(f"📊 אחוז הצלחה: {(total_processed/len(html_files)*100):.1f}%")

def check_image_links():
    """בדיקת קישורי תמונות"""
    print("\n🖼️ בודק קישורי תמונות...")
    
    blog_posts_dir = Path("blog/posts")
    broken_links = 0
    working_links = 0
    
    # בדיקה על 20 פוסטים ראשונים
    html_files = list(blog_posts_dir.glob("*.html"))[:20]
    
    for html_file in html_files:
        try:
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # חיפוש קישורי תמונות
            img_matches = re.findall(r'src="(\.\./\.\./images/[^"]+)"', content)
            
            for img_path in img_matches:
                # בדיקה מהתיקייה הנוכחית
                full_path = Path(img_path)
                if full_path.exists():
                    working_links += 1
                else:
                    broken_links += 1
                    print(f"❌ קישור שבור: {img_path} ב-{html_file.name}")
                    
        except Exception as e:
            print(f"❌ שגיאה בבדיקת {html_file}: {e}")
    
    print(f"\n📊 תוצאות בדיקת קישורים (20 פוסטים ראשונים):")
    print(f"   - קישורים עובדים: {working_links}")
    print(f"   - קישורים שבורים: {broken_links}")
    
    if working_links > 0:
        success_rate = (working_links / (working_links + broken_links)) * 100
        print(f"   - אחוז הצלחה: {success_rate:.1f}%")

def main():
    """פונקציה ראשית"""
    print("🚀 מתחיל בדיקת תוצאות תיקון המדיות...")
    
    check_blog_posts()
    check_image_links()
    
    print("\n✨ בדיקה הושלמה!")

if __name__ == "__main__":
    main()

