#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
מציאת פוסטים עם div.media ריק
"""

import os
import glob

def find_empty_media():
    print("🔍 חיפוש פוסטים עם div.media ריק")
    print("=" * 50)
    
    # חיפוש כל קבצי HTML
    html_files = glob.glob("dist/blog/posts/*.html")
    print(f"📁 נמצאו {len(html_files)} קבצי HTML")
    
    empty_media_posts = []
    
    for html_file in html_files:
        try:
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # חיפוש div.media ריק
            if '<div class="media"></div>' in content:
                post_id = os.path.basename(html_file).replace('.html', '').replace('fb_', '')
                empty_media_posts.append((html_file, post_id))
                
        except Exception as e:
            print(f"❌ שגיאה בקריאת {html_file}: {e}")
    
    print(f"\n📊 נמצאו {len(empty_media_posts)} פוסטים עם div.media ריק")
    
    if empty_media_posts:
        print("\n📝 רשימת הפוסטים הראשונים:")
        for i, (file_path, post_id) in enumerate(empty_media_posts[:10], 1):
            print(f"   {i}. {post_id}")
            print(f"      קובץ: {file_path}")
        
        if len(empty_media_posts) > 10:
            print(f"   ... ועוד {len(empty_media_posts) - 10} פוסטים")
    
    return empty_media_posts

if __name__ == "__main__":
    find_empty_media()
