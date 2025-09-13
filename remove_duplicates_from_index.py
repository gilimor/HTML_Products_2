#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
הסרת כפולים מדף האינדקס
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
    post_pattern = r'<div class="post-item">(.*?)</div>\s*</div>'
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
    
    # בניית תוכן חדש
    new_content = content
    for post_id, post_content in unique_posts.items():
        # החלפת הפוסט הראשון
        new_content = re.sub(
            f'<div class="post-item">.*?posts/fb_{post_id}_.*?</div>\s*</div>',
            f'<div class="post-item">{post_content}</div>\n    </div>',
            new_content,
            count=1,
            flags=re.DOTALL
        )
    
    # הסרת כל הפוסטים הכפולים
    for post_id in unique_posts:
        # הסרת כל המופעים הנוספים
        pattern = f'<div class="post-item">.*?posts/fb_{post_id}_.*?</div>\s*</div>'
        matches = list(re.finditer(pattern, new_content, re.DOTALL))
        if len(matches) > 1:
            # השארת רק הראשון
            for match in reversed(matches[1:]):
                new_content = new_content[:match.start()] + new_content[match.end():]
    
    # שמירת הקובץ
    with open("blog/index.html", 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print("✅ הסרת כפולים הושלמה!")

if __name__ == "__main__":
    remove_duplicates_from_index()

