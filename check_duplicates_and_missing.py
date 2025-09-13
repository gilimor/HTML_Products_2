#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
בדיקת כפולים ופוסטים חסרים
"""

import csv
import os
from pathlib import Path
from collections import Counter

def check_duplicates_and_missing():
    """בדיקת כפולים ופוסטים חסרים"""
    print("🔍 בודק כפולים ופוסטים חסרים...")
    
    # קריאת CSV
    csv_posts = {}
    with open('facebook_posts_database.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            post_id = row.get('post_id', '').strip()
            if post_id:
                csv_posts[post_id] = row
    
    print(f"📊 פוסטים ב-CSV: {len(csv_posts)}")
    
    # בדיקת פוסטים בבלוג
    blog_posts_dir = Path("blog/posts")
    blog_files = list(blog_posts_dir.glob("*.html"))
    print(f"📊 קבצי HTML בבלוג: {len(blog_files)}")
    
    # חילוץ post_id מקבצי HTML
    blog_post_ids = []
    for html_file in blog_files:
        filename = html_file.name
        if filename.startswith('fb_'):
            # חילוץ post_id מהשם
            parts = filename.replace('.html', '').split('_')
            if len(parts) >= 2:
                post_id = parts[1]
                blog_post_ids.append(post_id)
    
    print(f"📊 post_id בבלוג: {len(blog_post_ids)}")
    
    # בדיקת כפולים
    post_id_counts = Counter(blog_post_ids)
    duplicates = {pid: count for pid, count in post_id_counts.items() if count > 1}
    
    print(f"\n🔄 כפולים:")
    if duplicates:
        for post_id, count in list(duplicates.items())[:10]:  # 10 הראשונים
            print(f"   - {post_id}: {count} פעמים")
        print(f"   ... ועוד {len(duplicates) - 10} כפולים נוספים")
    else:
        print("   ✅ אין כפולים")
    
    # בדיקת פוסטים חסרים
    missing_posts = []
    for post_id in csv_posts:
        if post_id not in blog_post_ids:
            missing_posts.append(post_id)
    
    print(f"\n❌ פוסטים חסרים: {len(missing_posts)}")
    if missing_posts:
        print("   דוגמאות:")
        for post_id in missing_posts[:5]:
            print(f"   - {post_id}")
    
    # בדיקת פוסטים בבלוג שלא ב-CSV
    extra_posts = []
    for post_id in blog_post_ids:
        if post_id not in csv_posts:
            extra_posts.append(post_id)
    
    print(f"\n➕ פוסטים בבלוג שלא ב-CSV: {len(extra_posts)}")
    if extra_posts:
        print("   דוגמאות:")
        for post_id in extra_posts[:5]:
            print(f"   - {post_id}")
    
    # בדיקת מדיה
    print(f"\n🖼️ בדיקת מדיה...")
    posts_with_media = 0
    posts_with_facebook_media = 0
    
    for html_file in blog_files[:10]:  # בדיקה על 10 קבצים ראשונים
        try:
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            if 'src=' in content:
                posts_with_media += 1
                if 'Facebook posts' in content:
                    posts_with_facebook_media += 1
                    print(f"   ✅ {html_file.name}: יש תמונה מפייסבוק")
                else:
                    print(f"   ⚠️ {html_file.name}: יש תמונה אבל לא מפייסבוק")
            else:
                print(f"   ❌ {html_file.name}: אין תמונה")
                
        except Exception as e:
            print(f"   ❌ שגיאה בקריאת {html_file.name}: {e}")
    
    print(f"\n📊 סיכום מדיה (10 קבצים ראשונים):")
    print(f"   - עם מדיה: {posts_with_media}")
    print(f"   - עם מדיה מפייסבוק: {posts_with_facebook_media}")

if __name__ == "__main__":
    check_duplicates_and_missing()

