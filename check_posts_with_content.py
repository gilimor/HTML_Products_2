#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
בדיקת פוסטים עם תוכן
"""

import csv

def check_posts_with_content():
    """בדיקת פוסטים עם תוכן"""
    with open('facebook_posts_database.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        posts = list(reader)
    
    print(f"📊 סה\"כ פוסטים: {len(posts)}")
    
    # בדיקת פוסטים עם תוכן
    posts_with_content = []
    for i, row in enumerate(posts):
        content = row['post_text_decoded'] or row['post_text']
        if content and content.strip() and content != "אין תוכן.":
            posts_with_content.append((row['\ufeffpost_id'], content[:100] + "..." if len(content) > 100 else content))
            if len(posts_with_content) >= 10:
                break
    
    print(f"📋 פוסטים עם תוכן (דוגמאות):")
    for i, (post_id, content) in enumerate(posts_with_content):
        print(f"  {i+1}. ID {post_id}: {content}")

if __name__ == "__main__":
    check_posts_with_content()

