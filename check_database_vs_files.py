#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
בדיקת התאמה בין בסיס הנתונים לקבצי HTML
"""

import csv
import os
from pathlib import Path

def check_database_vs_files():
    """בדיקת התאמה בין בסיס הנתונים לקבצי HTML"""
    print("🔍 בודק התאמה בין בסיס הנתונים לקבצי HTML...")
    
    # קריאת בסיס הנתונים
    with open('facebook_posts_database.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        db_posts = list(reader)
    
    print(f"📊 פוסטים בבסיס הנתונים: {len(db_posts)}")
    
    # בדיקת post_ids ייחודיים
    db_post_ids = set(row['\ufeffpost_id'] for row in db_posts)
    print(f"📊 post_ids ייחודיים בבסיס הנתונים: {len(db_post_ids)}")
    
    # דוגמאות post_ids
    print("\n📋 דוגמאות post_ids מבסיס הנתונים:")
    for i, post_id in enumerate(list(db_post_ids)[:10]):
        print(f"  {i+1}. {post_id}")
    
    # בדיקת קבצי HTML
    posts_dir = Path("blog/posts")
    html_files = list(posts_dir.glob("fb_*.html"))
    print(f"\n📊 קבצי HTML קיימים: {len(html_files)}")
    
    # חילוץ post_ids מקבצי HTML
    html_post_ids = set()
    for html_file in html_files:
        match = re.match(r'fb_(\d+)_', html_file.name)
        if match:
            html_post_ids.add(match.group(1))
    
    print(f"📊 post_ids בקבצי HTML: {len(html_post_ids)}")
    
    # השוואה
    print(f"\n📊 השוואה:")
    print(f"  - פוסטים בבסיס הנתונים: {len(db_post_ids)}")
    print(f"  - פוסטים בקבצי HTML: {len(html_post_ids)}")
    print(f"  - חסרים: {len(db_post_ids) - len(html_post_ids)}")
    
    # בדיקת חפיפה
    common_ids = db_post_ids.intersection(html_post_ids)
    print(f"  - משותפים: {len(common_ids)}")
    
    # פוסטים חסרים
    missing_ids = db_post_ids - html_post_ids
    print(f"  - חסרים: {len(missing_ids)}")
    
    if missing_ids:
        print(f"\n📋 דוגמאות post_ids חסרים:")
        for i, post_id in enumerate(list(missing_ids)[:10]):
            print(f"  {i+1}. {post_id}")

if __name__ == "__main__":
    import re
    check_database_vs_files()