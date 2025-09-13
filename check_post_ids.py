#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
בדיקת post_ids בבסיס הנתונים
"""

import csv

def check_post_ids():
    """בדיקת post_ids בבסיס הנתונים"""
    with open('facebook_posts_database.csv', 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        posts = list(reader)
    
    print(f"📊 סה\"כ פוסטים: {len(posts)}")
    print("📋 דוגמאות post_ids:")
    for i, row in enumerate(posts[:10]):
        print(f"  {i+1}. {row['\ufeffpost_id']}")
    
    # בדיקה אם 1013 קיים
    post_1013 = next((row for row in posts if row['\ufeffpost_id'] == '1013'), None)
    if post_1013:
        print(f"\n✅ פוסט 1013 נמצא:")
        print(f"  כותרת: {post_1013['title_decoded'] or post_1013['title']}")
        print(f"  תוכן: {post_1013['post_text_decoded'] or post_1013['post_text']}")
    else:
        print("\n❌ פוסט 1013 לא נמצא")

if __name__ == "__main__":
    check_post_ids()

