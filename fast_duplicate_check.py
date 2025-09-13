#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
בדיקה מהירה של כפילויות
"""

import sqlite3
import hashlib

def fast_duplicate_check():
    """בדיקה מהירה של כפילויות"""
    print("🔍 בדיקה מהירה של כפילויות...")
    
    conn = sqlite3.connect('dist/blog/posts.db')
    cursor = conn.cursor()
    
    # רק hash של תוכן
    cursor.execute("""
        SELECT content, COUNT(*) as count
        FROM posts 
        WHERE media_files IS NOT NULL 
        AND media_files != '[]' 
        AND media_files != 'null'
        GROUP BY content
        ORDER BY count DESC
    """)
    
    results = cursor.fetchall()
    
    total_posts = sum(row[1] for row in results)
    unique_content = len(results)
    duplicates = total_posts - unique_content
    
    print(f"📊 סה\"כ פוסטים: {total_posts}")
    print(f"✅ תוכן ייחודי: {unique_content}")
    print(f"🔄 כפילויות: {duplicates}")
    print(f"📈 {unique_content/total_posts*100:.1f}% ייחודיים")
    
    conn.close()
    return unique_content

if __name__ == "__main__":
    unique = fast_duplicate_check()
    print(f"\n🎯 צריך ליצור: {unique} פוסטים ייחודיים")

