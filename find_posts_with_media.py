#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
סקריפט למציאת פוסטים עם מדיות ב-CSV
"""

import csv
import os
from pathlib import Path

def find_posts_with_media():
    """מציאת פוסטים עם מדיות ב-CSV"""
    print("🔍 מחפש פוסטים עם מדיות ב-CSV...")
    
    posts_with_media = []
    
    with open('facebook_posts_database.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        
        for i, row in enumerate(reader):
            if i % 1000 == 0:
                print(f"   עובד על שורה {i}")
            
            # בדיקה אם יש מדיה
            has_image = row.get('has_image', '').strip().lower() == 'true'
            has_video = row.get('has_video', '').strip().lower() == 'true'
            
            if has_image or has_video:
                # בדיקה אם יש URL של מדיה
                media_urls = []
                for i in range(1, 6):
                    media_url = row.get(f'media_url_{i}', '').strip()
                    if media_url:
                        media_urls.append(media_url)
                
                if media_urls:
                    posts_with_media.append({
                        'post_id': row.get('post_id', ''),
                        'title': row.get('title_decoded', ''),
                        'text': row.get('post_text_decoded', ''),
                        'media_urls': media_urls,
                        'has_image': has_image,
                        'has_video': has_video
                    })
    
    print(f"   - נמצאו {len(posts_with_media)} פוסטים עם מדיות")
    return posts_with_media

def find_facebook_images():
    """מציאת תמונות בתיקיות הפייסבוק"""
    print("🖼️ סורק תמונות בתיקיות הפייסבוק...")
    
    facebook_dir = Path("Facebook posts")
    facebook_images = []
    
    if facebook_dir.exists():
        for root, dirs, files in os.walk(facebook_dir):
            for file in files:
                if file.lower().endswith(('.jpg', '.jpeg', '.png', '.gif')):
                    full_path = os.path.join(root, file)
                    facebook_images.append({
                        'filename': file,
                        'path': full_path,
                        'relative_path': f"../../{full_path.replace(os.sep, '/')}"
                    })
    
    print(f"   - נמצאו {len(facebook_images)} תמונות בפייסבוק")
    return facebook_images

def match_media_to_posts(posts_with_media, facebook_images):
    """מיפוי מדיות לפוסטים"""
    print("🔗 מייצר מיפוי מדיות לפוסטים...")
    
    matched_posts = []
    
    for post in posts_with_media[:10]:  # נבדוק רק 10 פוסטים ראשונים
        print(f"   בודק פוסט: {post['title'][:50]}...")
        
        # חיפוש תמונות מתאימות
        matched_images = []
        
        for media_url in post['media_urls']:
            # חילוץ שם הקובץ מה-URL
            filename = os.path.basename(media_url)
            
            # חיפוש התמונה בתיקיות הפייסבוק
            for img in facebook_images:
                if filename in img['filename'] or img['filename'] in filename:
                    matched_images.append(img)
                    break
        
        if matched_images:
            post['matched_images'] = matched_images
            matched_posts.append(post)
            print(f"     ✅ נמצאו {len(matched_images)} תמונות")
        else:
            print(f"     ❌ לא נמצאו תמונות")
    
    return matched_posts

def main():
    """פונקציה ראשית"""
    print("🚀 מתחיל חיפוש מדיות...")
    
    # מציאת פוסטים עם מדיות
    posts_with_media = find_posts_with_media()
    
    if not posts_with_media:
        print("❌ לא נמצאו פוסטים עם מדיות")
        return
    
    # מציאת תמונות בפייסבוק
    facebook_images = find_facebook_images()
    
    if not facebook_images:
        print("❌ לא נמצאו תמונות בפייסבוק")
        return
    
    # מיפוי מדיות לפוסטים
    matched_posts = match_media_to_posts(posts_with_media, facebook_images)
    
    print(f"\n📊 תוצאות:")
    print(f"   - פוסטים עם מדיות: {len(posts_with_media)}")
    print(f"   - תמונות בפייסבוק: {len(facebook_images)}")
    print(f"   - פוסטים מותאמים: {len(matched_posts)}")
    
    # הצגת דוגמאות
    print(f"\n📝 דוגמאות פוסטים מותאמים:")
    for i, post in enumerate(matched_posts[:3]):
        print(f"   {i+1}. {post['title'][:50]}...")
        print(f"      תמונות: {len(post['matched_images'])}")
        for img in post['matched_images']:
            print(f"        - {img['filename']}")

if __name__ == "__main__":
    main()