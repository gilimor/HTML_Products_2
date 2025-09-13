#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
סקריפט לתיקון כל הפוסטים עם המדיות הנכונות
"""

import csv
import os
import re
from pathlib import Path

def find_media_in_facebook_folders(media_filename, facebook_base_dir):
    """חיפוש מדיה בתיקיות הפייסבוק"""
    for root, dirs, files in os.walk(facebook_base_dir):
        for file in files:
            if media_filename in file or file in media_filename:
                full_path = os.path.join(root, file)
                relative_path = f"../../{full_path.replace(os.sep, '/')}"
                return {
                    'filename': file,
                    'path': full_path,
                    'relative_path': relative_path,
                    'found': True
                }
    
    return {
        'filename': media_filename,
        'path': None,
        'relative_path': None,
        'found': False
    }

def process_all_posts_with_media():
    """עיבוד כל הפוסטים עם מדיות"""
    print("🔍 מחפש כל הפוסטים עם מדיות ב-CSV...")
    
    posts_with_media = []
    facebook_base_dir = "Facebook posts"
    
    with open('facebook_posts_database.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        
        for i, row in enumerate(reader):
            if i % 1000 == 0:
                print(f"   עובד על שורה {i}")
            
            # בדיקה אם יש מדיות
            media_urls = []
            for j in range(1, 6):
                url = row.get(f'media_url_{j}', '').strip()
                if url:
                    media_urls.append(url)
            
            if media_urls:
                # חילוץ שם הקובץ מה-URL
                media_filenames = []
                for url in media_urls:
                    filename = os.path.basename(url)
                    if filename:
                        media_filenames.append(filename)
                
                if media_filenames:
                    posts_with_media.append({
                        'post_id': row.get('post_id', ''),
                        'title': row.get('title_decoded', ''),
                        'text': row.get('post_text_decoded', ''),
                        'media_urls': media_urls,
                        'media_filenames': media_filenames
                    })
    
    print(f"   - נמצאו {len(posts_with_media)} פוסטים עם מדיות")
    return posts_with_media

def map_media_to_facebook_batch(posts_with_media, batch_size=100):
    """מיפוי מדיות לפייסבוק בקבוצות"""
    print("🔗 מייצר מיפוי מדיות לפייסבוק...")
    
    facebook_base_dir = "Facebook posts"
    mapped_posts = []
    
    for i in range(0, len(posts_with_media), batch_size):
        batch = posts_with_media[i:i+batch_size]
        print(f"   עובד על קבוצה {i//batch_size + 1}/{(len(posts_with_media) + batch_size - 1)//batch_size}")
        
        for post in batch:
            found_media = []
            
            for media_filename in post['media_filenames']:
                media_info = find_media_in_facebook_folders(media_filename, facebook_base_dir)
                found_media.append(media_info)
            
            post['found_media'] = found_media
            mapped_posts.append(post)
    
    return mapped_posts

def update_blog_posts_with_correct_media(mapped_posts):
    """עדכון פוסטי הבלוג עם המדיות הנכונות"""
    print("📝 מעדכן פוסטי בלוג עם מדיות נכונות...")
    
    blog_posts_dir = Path("blog/posts")
    updated_count = 0
    processed_files = set()  # כדי למנוע כפילות
    
    for post in mapped_posts:
        # חיפוש קובץ HTML המתאים
        post_id = post['post_id']
        
        # חיפוש קבצים שמכילים את ה-post_id
        html_files = []
        for html_file in blog_posts_dir.glob("*.html"):
            if post_id in html_file.name:
                html_files.append(html_file)
        
        if not html_files:
            continue
        
        html_file = html_files[0]
        
        # בדיקה אם כבר עבדנו על הקובץ הזה
        if str(html_file) in processed_files:
            continue
        
        processed_files.add(str(html_file))
        
        print(f"   📄 מעדכן: {html_file.name}")
        
        try:
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # מציאת תמונות קיימות
            img_matches = re.findall(r'src="([^"]+)"', content)
            
            if img_matches and post['found_media']:
                # החלפת התמונות במדיות הנכונות
                for i, img_path in enumerate(img_matches):
                    if i < len(post['found_media']):
                        media_info = post['found_media'][i]
                        if media_info['found']:
                            content = content.replace(f'src="{img_path}"', f'src="{media_info['relative_path']}"')
                            print(f"     ✅ הוחלף: {os.path.basename(img_path)} -> {os.path.basename(media_info['relative_path'])}")
                
                # כתיבת הקובץ המעודכן
                with open(html_file, 'w', encoding='utf-8') as f:
                    f.write(content)
                
                updated_count += 1
                
        except Exception as e:
            print(f"   ❌ שגיאה בעדכון {html_file}: {e}")
    
    return updated_count

def main():
    """פונקציה ראשית"""
    print("🚀 מתחיל תיקון כל הפוסטים עם מדיות נכונות...")
    
    # עיבוד כל הפוסטים עם מדיות
    posts_with_media = process_all_posts_with_media()
    
    if not posts_with_media:
        print("❌ לא נמצאו פוסטים עם מדיות")
        return
    
    # מיפוי מדיות לפייסבוק
    mapped_posts = map_media_to_facebook_batch(posts_with_media)
    
    # עדכון פוסטי הבלוג
    updated_count = update_blog_posts_with_correct_media(mapped_posts)
    
    print(f"\n📊 תוצאות:")
    print(f"   - פוסטים עם מדיות: {len(posts_with_media)}")
    print(f"   - פוסטים מותאמים: {len(mapped_posts)}")
    print(f"   - פוסטי בלוג מעודכנים: {updated_count}")
    
    print("\n🎉 תיקון כל הפוסטים הושלם!")

if __name__ == "__main__":
    main()

