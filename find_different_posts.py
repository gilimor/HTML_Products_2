#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sqlite3

def find_different_posts():
    conn = sqlite3.connect('dist/blog/posts.db')
    cursor = conn.cursor()
    
    # מביא פוסטים עם תוכן שונה
    cursor.execute("""
        SELECT post_id, title, content, media_files, timestamp
        FROM posts 
        WHERE content IS NOT NULL 
        AND content != '' 
        AND content != 'None'
        AND LENGTH(content) > 50
        ORDER BY timestamp DESC
    """)
    
    posts = cursor.fetchall()
    
    print(f"נמצאו {len(posts)} פוסטים בסך הכל")
    
    # מחפש פוסטים עם תוכן שונה
    unique_contents = {}
    different_posts = []
    
    for post in posts:
        post_id, title, content, media_files, timestamp = post
        content_preview = content[:100]  # 100 תווים ראשונים
        
        if content_preview not in unique_contents:
            unique_contents[content_preview] = post
            different_posts.append(post)
            
            if len(different_posts) >= 5:  # מספיק 5 פוסטים שונים
                break
    
    print(f"נמצאו {len(different_posts)} פוסטים עם תוכן שונה")
    
    for i, post in enumerate(different_posts):
        post_id, title, content, media_files, timestamp = post
        print(f"\n=== פוסט {i+1} ===")
        print(f"ID: {post_id}")
        print(f"כותרת: {title}")
        print(f"תוכן (200 תווים ראשונים): {content[:200]}...")
        print(f"מדיה: {media_files}")
        print("-" * 50)
    
    conn.close()
    return different_posts

if __name__ == "__main__":
    find_different_posts()


