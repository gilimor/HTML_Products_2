#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
הסרת כפולים מדף האינדקס - גרסה 2
"""

import re
from collections import OrderedDict

def remove_duplicates_from_index():
    """הסרת כפולים מדף האינדקס"""
    print("🗑️ מסיר כפולים מדף האינדקס...")
    
    # קריאת דף האינדקס
    with open("blog/index.html", 'r', encoding='utf-8') as f:
        content = f.read()
    
    # מציאת כל הפוסטים
    post_pattern = r'<div class="post-card">(.*?)</div>\s*</div>'
    posts = re.findall(post_pattern, content, re.DOTALL)
    
    print(f"📊 נמצאו {len(posts)} פוסטים")
    
    # שמירת פוסטים ייחודיים לפי post_id
    unique_posts = OrderedDict()
    
    for post in posts:
        # חילוץ post_id
        link_match = re.search(r'posts/fb_(\d+)_', post)
        if link_match:
            post_id = link_match.group(1)
            if post_id not in unique_posts:
                unique_posts[post_id] = post
                print(f"   ✅ שמור: {post_id}")
            else:
                print(f"   ❌ כפול: {post_id}")
    
    print(f"📊 פוסטים ייחודיים: {len(unique_posts)}")
    
    # בניית תוכן חדש - החלפת כל הפוסטים
    posts_section_start = content.find('<div class="posts-grid">')
    posts_section_end = content.find('</div>', posts_section_start + len('<div class="posts-grid">'))
    
    if posts_section_start != -1 and posts_section_end != -1:
        # בניית רשימת פוסטים חדשה
        new_posts_html = ""
        for post_id, post_content in unique_posts.items():
            new_posts_html += f'<div class="post-card">{post_content}</div>\n        '
        
        # החלפת החלק
        new_content = (
            content[:posts_section_start + len('<div class="posts-grid">')] +
            '\n        ' + new_posts_html + '\n        ' +
            content[posts_section_end:]
        )
        
        # שמירת הקובץ
        with open("blog/index.html", 'w', encoding='utf-8') as f:
            f.write(new_content)
        
        print("✅ הסרת כפולים הושלמה!")
    else:
        print("❌ לא נמצאה קטע הפוסטים")

if __name__ == "__main__":
    remove_duplicates_from_index()

