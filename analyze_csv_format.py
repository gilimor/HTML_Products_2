#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
סקריפט לניתוח פורמט ה-CSV
"""

import csv

def analyze_csv_format():
    """ניתוח פורמט ה-CSV"""
    print("🔍 מנתח פורמט ה-CSV...")
    
    with open('facebook_posts_database.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        
        # בדיקת 10 שורות ראשונות
        for i, row in enumerate(reader):
            if i >= 10:
                break
                
            print(f"\n--- שורה {i+1} ---")
            print(f"has_video: '{row.get('has_video', '')}'")
            print(f"has_image: '{row.get('has_image', '')}'")
            print(f"has_link: '{row.get('has_link', '')}'")
            
            # בדיקת מדיות
            media_urls = []
            for j in range(1, 6):
                url = row.get(f'media_url_{j}', '').strip()
                if url:
                    media_urls.append(url)
            
            if media_urls:
                print(f"media_urls: {media_urls}")
            
            # בדיקת טקסט
            title = row.get('title_decoded', '')[:100]
            text = row.get('post_text_decoded', '')[:100]
            print(f"title: {title}...")
            print(f"text: {text}...")

def find_posts_with_media_detailed():
    """חיפוש מדויק של פוסטים עם מדיות"""
    print("\n🔍 מחפש פוסטים עם מדיות בצורה מדויקת...")
    
    posts_with_media = []
    
    with open('facebook_posts_database.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        
        for i, row in enumerate(reader):
            if i % 5000 == 0:
                print(f"   עובד על שורה {i}")
            
            # בדיקה מדויקת של has_image
            has_image = row.get('has_image', '').strip()
            has_video = row.get('has_video', '').strip()
            
            if has_image.lower() == 'true' or has_video.lower() == 'true':
                # בדיקת מדיות
                media_urls = []
                for j in range(1, 6):
                    url = row.get(f'media_url_{j}', '').strip()
                    if url:
                        media_urls.append(url)
                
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

def main():
    """פונקציה ראשית"""
    print("🚀 מתחיל ניתוח CSV...")
    
    # ניתוח פורמט
    analyze_csv_format()
    
    # חיפוש מדויק
    posts_with_media = find_posts_with_media_detailed()
    
    if posts_with_media:
        print(f"\n📊 דוגמאות פוסטים עם מדיות:")
        for i, post in enumerate(posts_with_media[:3]):
            print(f"\n  {i+1}. פוסט {post['post_id']}")
            print(f"     כותרת: {post['title'][:80]}...")
            print(f"     מדיות: {len(post['media_urls'])} URLs")
            for j, url in enumerate(post['media_urls']):
                print(f"       {j+1}. {url[:100]}...")

if __name__ == "__main__":
    main()

