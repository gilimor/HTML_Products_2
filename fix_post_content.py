#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
תיקון תוכן הפוסטים - החלפת "אין תוכן" בתוכן אמיתי
"""

import csv
import os
import re
from pathlib import Path

def fix_post_content():
    """תיקון תוכן הפוסטים"""
    print("🔧 מתקן תוכן הפוסטים...")
    
    # קריאת בסיס הנתונים
    with open('facebook_posts_database.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        db_posts = {row['\ufeffpost_id']: row for row in reader}
    
    print(f"📊 נטענו {len(db_posts)} פוסטים מבסיס הנתונים")
    
    # עדכון פוסטים
    posts_dir = Path("blog/posts")
    updated_count = 0
    
    for html_file in posts_dir.glob("fb_*.html"):
        # חילוץ post_id מהשם
        match = re.match(r'fb_(\d+)_', html_file.name)
        if match:
            post_id = match.group(1)
            
            if post_id in db_posts:
                # קריאת התוכן הנוכחי
                content = html_file.read_text(encoding='utf-8')
                
                # חילוץ נתונים מבסיס הנתונים
                post_data = db_posts[post_id]
                title = post_data['title_decoded'] or post_data['title'] or "פוסט חדש"
                post_text = post_data['post_text_decoded'] or post_data['post_text'] or "אין תוכן."
                post_date = post_data['date'] or "01/01/2025"
                
                # החלפת "אין תוכן" בתוכן אמיתי
                if "אין תוכן." in content:
                    new_content = content.replace("אין תוכן.", post_text)
                    
                    # עדכון התאריך
                    new_content = re.sub(r'📅 \d{4}-\d{2}-\d{2}', f'📅 {post_date}', new_content)
                    
                    # עדכון הכותרת
                    new_content = re.sub(r'<h1 class="title">.*?</h1>', f'<h1 class="title">{title}</h1>', new_content)
                    
                    # שמירת הקובץ
                    html_file.write_text(new_content, encoding='utf-8')
                    updated_count += 1
                    
                    if updated_count % 100 == 0:
                        print(f"  ✅ עודכנו {updated_count} פוסטים...")
    
    print(f"✅ עודכנו {updated_count} פוסטים!")

if __name__ == "__main__":
    fix_post_content()

