#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
הסרת כפולים מדף האינדקס - גרסה סופית
"""

import re
from collections import OrderedDict
from pathlib import Path

def remove_duplicates_from_index():
    """הסרת כפולים מדף האינדקס"""
    print("🗑️ מסיר כפולים מדף האינדקס...")
    
    index_file = Path("blog/index.html")
    
    # קריאת דף האינדקס
    content = index_file.read_text(encoding='utf-8')
    
    # מציאת כל הפוסטים - נחפש כל post-card עם התוכן שלו
    post_pattern = r'<div class="post-card">(.*?)<a href="([^"]+)" class="read-more">[^<]+</a>\s*</div>\s*</div>'
    matches = re.findall(post_pattern, content, re.DOTALL)
    
    print(f"📊 נמצאו {len(matches)} פוסטים")
    
    # שמירת פוסטים ייחודיים לפי post_id
    unique_posts = OrderedDict()
    
    for post_content, post_link in matches:
        # חילוץ post_id מהקישור
        link_match = re.search(r'posts/fb_(\d+)_', post_link)
        if link_match:
            post_id = link_match.group(1)
            if post_id not in unique_posts:
                # שמירת הפוסט המלא
                full_post = f'<div class="post-card">{post_content}<a href="{post_link}" class="read-more">קרא עוד →</a>\n            </div>\n        </div>'
                unique_posts[post_id] = full_post
                print(f"   ✅ שמור: {post_id}")
            else:
                print(f"   ❌ כפול: {post_id}")
    
    print(f"📊 פוסטים ייחודיים: {len(unique_posts)}")
    
    # מחליפים את כל האזור של הפוסטים
    # מחפשים את התחלה ואת הסוף של האזור
    start_marker = '<div class="posts-grid">'
    end_marker = '</div>\n    </div>\n\n    <script>'
    
    start_pos = content.find(start_marker)
    end_pos = content.find(end_marker)
    
    if start_pos != -1 and end_pos != -1:
        # בניית תוכן הפוסטים החדש
        new_posts_html = "\n        "
        for post_id, post_html in unique_posts.items():
            new_posts_html += post_html + "\n        "
        
        # בניית התוכן החדש
        new_content = (
            content[:start_pos + len(start_marker)] +
            new_posts_html +
            content[end_pos:]
        )
        
        # שמירת הקובץ
        index_file.write_text(new_content, encoding='utf-8')
        
        print("✅ הסרת כפולים הושלמה!")
        return True
    else:
        print("❌ לא נמצא את נקודות ההתחלה והסיום של אזור הפוסטים")
        print(f"start_pos: {start_pos}, end_pos: {end_pos}")
        return False

if __name__ == "__main__":
    remove_duplicates_from_index()

