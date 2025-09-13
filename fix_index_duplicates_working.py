#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
הסרת כפולים מדף האינדקס - שיטה עובדת
"""

import re
from collections import OrderedDict
from pathlib import Path

def fix_index_duplicates():
    """הסרת כפולים מדף האינדקס"""
    print("🗑️ מסיר כפולים מדף האינדקס...")
    
    index_file = Path("blog/index.html")
    content = index_file.read_text(encoding='utf-8')
    
    # מציאת תחילת וסוף הרשימה
    start_marker = '<div class="posts-grid">'
    end_marker = '    </div>\n\n    <script>'
    
    start_pos = content.find(start_marker)
    end_pos = content.find(end_marker, start_pos)
    
    if start_pos == -1 or end_pos == -1:
        print("❌ לא נמצא הקטע הנכון בדף")
        print(f"start_pos: {start_pos}, end_pos: {end_pos}")
        return
    
    # חילוק התוכן לחלקים
    before = content[:start_pos + len(start_marker)]
    posts_section = content[start_pos + len(start_marker):end_pos]
    after = content[end_pos:]
    
    # מציאת כל הפוסטים
    post_pattern = r'(\s*<div class="post-card">.*?</div>\s*</div>)'
    posts = re.findall(post_pattern, posts_section, re.DOTALL)
    
    print(f"📊 נמצאו {len(posts)} פוסטים")
    
    # שמירת פוסטים ייחודיים
    unique_posts = OrderedDict()
    
    for post in posts:
        # חילוץ post_id
        link_match = re.search(r'posts/fb_(\d+)_', post)
        if link_match:
            post_id = link_match.group(1)
            if post_id not in unique_posts:
                unique_posts[post_id] = post
    
    print(f"📊 פוסטים ייחודיים: {len(unique_posts)}")
    print(f"📊 כפולים שהוסרו: {len(posts) - len(unique_posts)}")
    
    # בניית התוכן החדש
    new_posts_section = ''.join(unique_posts.values())
    new_content = before + new_posts_section + after
    
    # שמירת הקובץ
    index_file.write_text(new_content, encoding='utf-8')
    print("✅ דף האינדקס עודכן!")

if __name__ == "__main__":
    fix_index_duplicates()

