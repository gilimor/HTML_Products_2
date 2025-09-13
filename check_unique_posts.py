#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sqlite3

def check_unique_posts():
    """בודק כמה פוסטים ייחודיים יש בבסיס הנתונים"""
    
    conn = sqlite3.connect('dist/blog/posts.db')
    cursor = conn.cursor()
    
    # בודק כמה פוסטים ייחודיים יש
    cursor.execute("""
        SELECT COUNT(DISTINCT post_id) 
        FROM posts 
        WHERE content IS NOT NULL 
        AND content != '' 
        AND content != 'None'
        AND LENGTH(content) > 50
    """)
    
    unique_count = cursor.fetchone()[0]
    
    # בודק כמה פוסטים יש בסך הכל
    cursor.execute("SELECT COUNT(*) FROM posts")
    total_count = cursor.fetchone()[0]
    
    conn.close()
    
    print(f"📊 סך הכל פוסטים בבסיס הנתונים: {total_count}")
    print(f"📊 פוסטים ייחודיים עם תוכן: {unique_count}")
    
    return unique_count

if __name__ == "__main__":
    check_unique_posts()


