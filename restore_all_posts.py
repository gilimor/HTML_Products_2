#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
שחזור כל הפוסטים בצורה נכונה
"""

import re
from pathlib import Path

def restore_all_posts():
    """שחזור כל הפוסטים בצורה נכונה"""
    print("🔄 משחזר את כל הפוסטים...")
    
    # קבלת רשימת כל הפוסטים הקיימים
    posts_dir = Path("blog/posts")
    existing_posts = []
    
    for html_file in posts_dir.glob("fb_*.html"):
        # חילוץ post_id מהשם
        match = re.match(r'fb_(\d+)_', html_file.name)
        if match:
            post_id = match.group(1)
            existing_posts.append({
                'post_id': post_id,
                'filename': html_file.name,
                'path': html_file
            })
    
    print(f"📊 נמצאו {len(existing_posts)} פוסטים קיימים")
    
    # קריאת דף האינדקס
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
    after = content[end_pos:]
    
    # בניית רשימת פוסטים חדשה
    new_posts_section = ''
    
    for post_info in existing_posts[:42]:  # נקח רק 42 פוסטים
        post_id = post_info['post_id']
        filename = post_info['filename']
        
        # יצירת HTML לפוסט
        post_html = f'''        <div class="post-card">
            <div class="post-header">
                <h3><a href="posts/{filename}">לימור שקד - קוסמטיקה מתקדמת הוסיף/הוסיפה תמונה חדשה.</a></h3>
            </div>
            <div class="post-meta">
                <span class="date">📅 09/09/2025</span>
                <span class="category">🏷️ כללי</span>
                <span class="media">📷</span>
            </div>
        </div>
        </div>'''
        
        new_posts_section += post_html + '\n'
    
    new_content = before + new_posts_section + after
    
    # שמירת הקובץ
    index_file.write_text(new_content, encoding='utf-8')
    print(f"✅ שוחזרו {len(existing_posts[:42])} פוסטים!")

if __name__ == "__main__":
    restore_all_posts()

