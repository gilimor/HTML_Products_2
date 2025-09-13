#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
תיקון קישורים בדף האינדקס
"""

import os
import re
from pathlib import Path

def get_existing_posts():
    """קבלת רשימת פוסטים קיימים"""
    posts_dir = Path("blog/posts")
    posts = {}
    
    for html_file in posts_dir.glob("fb_*.html"):
        # חילוץ post_id מהשם
        match = re.match(r'fb_(\d+)_', html_file.name)
        if match:
            post_id = match.group(1)
            posts[post_id] = html_file.name
    
    return posts

def fix_index_links():
    """תיקון קישורים בדף האינדקס"""
    print("🔧 מתקן קישורים בדף האינדקס...")
    
    # קבלת פוסטים קיימים
    existing_posts = get_existing_posts()
    print(f"📊 נמצאו {len(existing_posts)} פוסטים קיימים")
    
    # קריאת דף האינדקס
    with open("blog/index.html", 'r', encoding='utf-8') as f:
        content = f.read()
    
    # מציאת כל הקישורים
    link_pattern = r'href="posts/(fb_\d+_[^"]+\.html)"'
    matches = list(re.finditer(link_pattern, content))
    
    print(f"🔍 נמצאו {len(matches)} קישורים בדף האינדקס")
    
    fixed_count = 0
    
    for match in reversed(matches):  # עיבוד מהסוף להתחלה
        old_link = match.group(1)
        
        # חילוץ post_id מהקישור
        post_id_match = re.match(r'fb_(\d+)_', old_link)
        if not post_id_match:
            continue
            
        post_id = post_id_match.group(1)
        
        # בדיקה אם יש פוסט עם post_id זה
        if post_id in existing_posts:
            correct_filename = existing_posts[post_id]
            if old_link != correct_filename:
                # החלפת הקישור
                content = content[:match.start(1)] + correct_filename + content[match.end(1):]
                fixed_count += 1
                print(f"   ✅ תוקן: {old_link} -> {correct_filename}")
        else:
            print(f"   ❌ לא נמצא פוסט עבור post_id: {post_id}")
    
    # כתיבת הקובץ המעודכן
    if fixed_count > 0:
        with open("blog/index.html", 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"\n📊 תוצאות:")
        print(f"   - קישורים שתוקנו: {fixed_count}")
        print(f"   ✅ תיקון קישורים הושלם!")
    else:
        print("   ℹ️ לא נמצאו קישורים שצריכים תיקון")

if __name__ == "__main__":
    fix_index_links()

