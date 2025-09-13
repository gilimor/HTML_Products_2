#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
סקריפט לתיקון 20 פוסטים בכל פעם - רק אלו שלא תקינים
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

def is_post_already_correct(html_file):
    """בדיקה אם הפוסט כבר תקין"""
    try:
        with open(html_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # בדיקה אם יש תמונות מפייסבוק
        if "Facebook posts" in content:
            return True
        
        # בדיקה אם יש תמונות מקוריות
        img_matches = re.findall(r'src="([^"]+)"', content)
        if not img_matches:
            return False
        
        # בדיקה אם התמונות קיימות
        for img_path in img_matches:
            if not img_path.startswith("../../"):
                continue
            full_path = Path(img_path)
            if not full_path.exists():
                return False
        
        return True
        
    except Exception:
        return False

def get_posts_with_media_batch(start_index=0, batch_size=20):
    """קבלת 20 פוסטים עם מדיות"""
    print(f"🔍 מחפש פוסטים {start_index}-{start_index + batch_size}...")
    
    posts_with_media = []
    
    with open('facebook_posts_database.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        
        current_index = 0
        for row in reader:
            if current_index < start_index:
                current_index += 1
                continue
            
            if len(posts_with_media) >= batch_size:
                break
            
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
            
            current_index += 1
    
    print(f"   - נמצאו {len(posts_with_media)} פוסטים עם מדיות")
    return posts_with_media

def update_single_post(post, blog_posts_dir):
    """עדכון פוסט בודד"""
    post_id = post['post_id']
    
    # חיפוש קובץ HTML המתאים
    html_files = []
    for html_file in blog_posts_dir.glob("*.html"):
        if post_id in html_file.name:
            html_files.append(html_file)
    
    if not html_files:
        return False
    
    html_file = html_files[0]
    
    # בדיקה אם הפוסט כבר תקין
    if is_post_already_correct(html_file):
        print(f"   ✅ פוסט {post_id} כבר תקין")
        return False
    
    try:
        with open(html_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # מציאת תמונות קיימות
        img_matches = re.findall(r'src="([^"]+)"', content)
        
        if not img_matches:
            return False
        
        # חיפוש המדיות הנכונות לפוסט הזה
        found_media = []
        for media_filename in post['media_filenames']:
            media_info = find_media_in_facebook_folders(media_filename, "Facebook posts")
            found_media.append(media_info)
        
        if not found_media:
            return False
        
        # החלפת התמונות במדיות הנכונות
        updated = False
        for i, img_path in enumerate(img_matches):
            if i < len(found_media):
                media_info = found_media[i]
                if media_info['found']:
                    content = content.replace(f'src="{img_path}"', f'src="{media_info['relative_path']}"')
                    updated = True
                    print(f"     ✅ הוחלף: {os.path.basename(img_path)} -> {os.path.basename(media_info['relative_path'])}")
        
        if updated:
            # כתיבת הקובץ המעודכן
            with open(html_file, 'w', encoding='utf-8') as f:
                f.write(content)
            return True
        
    except Exception as e:
        print(f"   ❌ שגיאה בעדכון {html_file}: {e}")
    
    return False

def main():
    """פונקציה ראשית"""
    print("🚀 מתחיל תיקון 20 פוסטים בכל פעם...")
    
    blog_posts_dir = Path("blog/posts")
    start_index = 0
    batch_size = 20
    total_updated = 0
    
    while True:
        print(f"\n📝 עובד על קבוצה {start_index//batch_size + 1}...")
        
        # קבלת 20 פוסטים
        posts_with_media = get_posts_with_media_batch(start_index, batch_size)
        
        if not posts_with_media:
            print("✅ סיימנו את כל הפוסטים!")
            break
        
        updated_count = 0
        
        for post in posts_with_media:
            print(f"   📄 בודק פוסט: {post['post_id']}")
            if update_single_post(post, blog_posts_dir):
                updated_count += 1
        
        total_updated += updated_count
        print(f"   📊 עדכנו {updated_count} פוסטים בקבוצה זו")
        
        start_index += batch_size
        
        # הפסקה קצרה
        if start_index % 100 == 0:
            print(f"   ⏸️ הפסקה קצרה...")
    
    print(f"\n📊 תוצאות סופיות:")
    print(f"   - פוסטים מעודכנים: {total_updated}")
    
    print("\n🎉 תיקון הושלם!")

if __name__ == "__main__":
    main()

