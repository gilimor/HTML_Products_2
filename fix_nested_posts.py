#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
תיקון פוסטים מקוננים בדף האינדקס
"""

import re
from pathlib import Path

def fix_nested_posts():
    """תיקון פוסטים מקוננים בדף האינדקס"""
    print("🔧 מתקן פוסטים מקוננים...")
    
    index_file = Path("blog/index.html")
    content = index_file.read_text(encoding='utf-8')
    
    # מציאת תחילת וסוף הרשימה
    start_marker = '<div class="posts-grid">'
    end_marker = '    </div>\n\n    <script>'
    
    start_pos = content.find(start_marker)
    end_pos = content.find(end_marker, start_pos)
    
    if start_pos == -1 or end_pos == -1:
        print("❌ לא נמצא הקטע הנכון בדף")
        return
    
    # חילוק התוכן לחלקים
    before = content[:start_pos + len(start_marker)]
    posts_section = content[start_pos + len(start_marker):end_pos]
    after = content[end_pos:]
    
    # מציאת כל הפוסטים - נחפש רק פוסטים ברמה הראשונה
    # נחפש <div class="post-card"> שלא נמצא בתוך פוסט אחר
    post_pattern = r'<div class="post-card">(?!.*<div class="post-card">.*?</div>\s*</div>.*?<div class="post-card">)(.*?)</div>\s*</div>'
    posts = re.findall(post_pattern, posts_section, re.DOTALL)
    
    print(f"📊 נמצאו {len(posts)} פוסטים ברמה הראשונה")
    
    # בניית התוכן החדש - רק הפוסטים ברמה הראשונה
    new_posts_section = ''
    for post in posts:
        new_posts_section += f'<div class="post-card">{post}</div>\n        </div>\n'
    
    new_content = before + new_posts_section + after
    
    # שמירת הקובץ
    index_file.write_text(new_content, encoding='utf-8')
    print("✅ פוסטים מקוננים תוקנו!")

if __name__ == "__main__":
    fix_nested_posts()

