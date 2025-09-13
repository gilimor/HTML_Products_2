#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sqlite3
import os

def check_media_posts():
    """בודק פוסטים עם מדיה"""
    conn = sqlite3.connect('dist/blog/posts.db')
    cursor = conn.cursor()
    
    # חיפוש פוסטים עם מדיה
    cursor.execute("SELECT post_id, title, media_files FROM posts WHERE media_files != '[]' LIMIT 5")
    posts_with_media = cursor.fetchall()
    
    print("🔍 פוסטים עם מדיה:")
    for post_id, title, media_files in posts_with_media:
        print(f"  📄 {post_id}")
        print(f"     כותרת: {title[:50]}...")
        print(f"     מדיה: {media_files[:100]}...")
        
        # בדיקה אם קיים קובץ HTML
        html_file = f"dist/blog/posts/fb_{post_id}.html"
        if os.path.exists(html_file):
            print(f"     ✅ קובץ HTML קיים")
            
            # בדיקה אם יש מדיה בקובץ HTML
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
                if '<div class="media">' in content:
                    print(f"     ✅ יש תגית מדיה")
                    if '<img' in content or '<video' in content:
                        print(f"     ✅ יש תמונות/וידאו")
                    else:
                        print(f"     ❌ אין תמונות/וידאו בתגית מדיה")
                else:
                    print(f"     ❌ אין תגית מדיה")
        else:
            print(f"     ❌ קובץ HTML לא קיים")
        print()
    
    conn.close()

if __name__ == "__main__":
    check_media_posts()
