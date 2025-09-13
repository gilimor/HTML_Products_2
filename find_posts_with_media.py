#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
מציאת פוסטים עם מדיה במסד הנתונים
"""

import sqlite3

def find_posts_with_media():
    """מוצא פוסטים עם מדיה במסד הנתונים"""
    conn = sqlite3.connect('dist/blog/posts.db')
    cursor = conn.cursor()
    
    # מציאת פוסטים עם מדיה
    cursor.execute("""
        SELECT post_id, title, media_files 
        FROM posts 
        WHERE media_files IS NOT NULL 
        AND media_files != '[]' 
        AND media_files != 'null'
        ORDER BY post_id
        LIMIT 20
    """)
    
    posts = cursor.fetchall()
    
    print(f"פוסטים עם מדיה (ראשונים 20):")
    for i, (post_id, title, media_files) in enumerate(posts, 1):
        print(f"{i:2d}. {post_id}")
        print(f"    כותרת: {title[:50]}...")
        print(f"    מדיה: {media_files[:100]}...")
        print()
    
    conn.close()

if __name__ == "__main__":
    find_posts_with_media()