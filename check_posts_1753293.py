#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
בדיקת פוסטים עם ID שמתחיל ב-fb_1753293
"""

import sqlite3

def check_posts_1753293():
    """בודק פוסטים עם ID שמתחיל ב-fb_1753293"""
    conn = sqlite3.connect('dist/blog/posts.db')
    cursor = conn.cursor()
    
    # בדיקת פוסטים עם ID שמתחיל ב-fb_1753293
    cursor.execute("SELECT post_id FROM posts WHERE post_id LIKE 'fb_1753293%' LIMIT 10")
    posts_1753293 = cursor.fetchall()
    
    print("פוסטים עם ID שמתחיל ב-fb_1753293:")
    for post in posts_1753293:
        print(f"  {post[0]}")
    
    # בדיקת פוסטים עם מדיה
    cursor.execute("SELECT post_id FROM posts WHERE media_files IS NOT NULL AND media_files != '[]' AND media_files != 'null' AND post_id LIKE 'fb_1753293%' LIMIT 10")
    posts_with_media = cursor.fetchall()
    
    print(f"\nפוסטים עם מדיה שמתחילים ב-fb_1753293: {len(posts_with_media)}")
    for post in posts_with_media:
        print(f"  {post[0]}")
    
    conn.close()

if __name__ == "__main__":
    check_posts_1753293()

