#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
תיקון מקיף לכל הפוסטים - תמונות וסרטונים
"""

import csv
import os
import re
from pathlib import Path
from collections import Counter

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

def fix_media_in_html(content, media_files):
    """תיקון מדיה ב-HTML"""
    # מציאת כל תגי img ו-video
    img_pattern = r'<img\s+src="([^"]+)"[^>]*>'
    video_pattern = r'<video[^>]*>.*?</video>'
    
    # מציאת תמונות קיימות
    img_matches = re.findall(img_pattern, content)
    
    # החלפת תמונות
    updated_content = content
    for i, img_path in enumerate(img_matches):
        if i < len(media_files):
            media_info = media_files[i]
            if media_info['found']:
                # בדיקה אם זה סרטון
                if media_info['filename'].lower().endswith(('.mp4', '.mov', '.avi')):
                    # החלפה ב-video
                    video_tag = f'''<video controls style="max-width: 100%; height: auto; border-radius: 10px; margin: 10px 0; box-shadow: 0 4px 8px rgba(0,0,0,0.1);">
        <source src="{media_info['relative_path']}" type="video/mp4">
        הדפדפן שלך לא תומך בווידאו.
    </video>'''
                    updated_content = updated_content.replace(f'src="{img_path}"', f'src="{media_info['relative_path']}"')
                    # החלפת img ב-video
                    img_tag_pattern = f'<img\\s+src="{re.escape(img_path)}"[^>]*>'
                    updated_content = re.sub(img_tag_pattern, video_tag, updated_content)
                else:
                    # החלפה ב-img רגיל
                    updated_content = updated_content.replace(f'src="{img_path}"', f'src="{media_info['relative_path']}"')
    
    return updated_content

def get_posts_with_media_from_csv():
    """קבלת פוסטים עם מדיה מה-CSV"""
    posts_with_media = []
    
    with open('facebook_posts_database.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        
        for row in reader:
            # בדיקה אם יש מדיות
            media_urls = []
            for j in range(1, 6):
                url = row.get(f'media_url_{j}', '').strip()
                if url:
                    media_urls.append(url)
            
            if media_urls:
                # חילוץ שמות קבצים
                media_filenames = []
                for url in media_urls:
                    filename = os.path.basename(url)
                    if filename:
                        media_filenames.append(filename)
                
                if media_filenames:
                    posts_with_media.append({
                        'post_id': row.get('post_id', ''),
                        'title': row.get('title_decoded', '') or row.get('title', ''),
                        'text': row.get('post_text_decoded', '') or row.get('post_text', ''),
                        'media_urls': media_urls,
                        'media_filenames': media_filenames
                    })
    
    return posts_with_media

def fix_all_posts():
    """תיקון מקיף לכל הפוסטים"""
    print("🔧 מתחיל תיקון מקיף לכל הפוסטים...")
    
    blog_posts_dir = Path("blog/posts")
    fixed_count = 0
    video_count = 0
    image_count = 0
    
    # קבלת פוסטים עם מדיה
    posts_with_media = get_posts_with_media_from_csv()
    print(f"📊 נמצאו {len(posts_with_media)} פוסטים עם מדיה ב-CSV")
    
    # עיבוד כל פוסט
    for post in posts_with_media:
        post_id = post['post_id']
        
        # חיפוש קובץ HTML
        html_files = list(blog_posts_dir.glob(f"fb_{post_id}*.html"))
        
        if not html_files:
            continue
        
        html_file = html_files[0]
        
        try:
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # חיפוש המדיות הנכונות
            found_media = []
            for media_filename in post['media_filenames']:
                media_info = find_media_in_facebook_folders(media_filename, "Facebook posts")
                found_media.append(media_info)
            
            if not found_media:
                continue
            
            # תיקון המדיה
            updated_content = fix_media_in_html(content, found_media)
            
            if updated_content != content:
                # כתיבת הקובץ המעודכן
                with open(html_file, 'w', encoding='utf-8') as f:
                    f.write(updated_content)
                
                fixed_count += 1
                
                # ספירת סוגי מדיה
                for media_info in found_media:
                    if media_info['found']:
                        if media_info['filename'].lower().endswith(('.mp4', '.mov', '.avi')):
                            video_count += 1
                        else:
                            image_count += 1
                
                print(f"   ✅ תוקן: {html_file.name}")
        
        except Exception as e:
            print(f"   ❌ שגיאה ב-{html_file.name}: {e}")
    
    print(f"\n📊 תוצאות:")
    print(f"   - פוסטים שתוקנו: {fixed_count}")
    print(f"   - תמונות: {image_count}")
    print(f"   - סרטונים: {video_count}")
    print(f"   ✅ תיקון מקיף הושלם!")

if __name__ == "__main__":
    fix_all_posts()

