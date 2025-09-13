#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sqlite3

def check_post_content():
    conn = sqlite3.connect('dist/blog/posts.db')
    cursor = conn.cursor()
    
    # מביא 3 פוסטים שונים
    cursor.execute("""
        SELECT post_id, title, content, media_files
        FROM posts 
        WHERE content IS NOT NULL 
        AND content != '' 
        AND content != 'None'
        AND LENGTH(content) > 50
        ORDER BY timestamp DESC
        LIMIT 3
    """)
    
    posts = cursor.fetchall()
    
    for i, post in enumerate(posts):
        post_id, title, content, media_files = post
        print(f"\n=== פוסט {i+1} ===")
        print(f"ID: {post_id}")
        print(f"כותרת: {title}")
        print(f"תוכן (100 תווים ראשונים): {content[:100]}...")
        print(f"מדיה: {media_files}")
        print("-" * 50)
    
    conn.close()

if __name__ == "__main__":
    check_post_content()


