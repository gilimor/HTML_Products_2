#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
בדיקת כפולים בדף האינדקס
"""

import re
from collections import Counter

def check_duplicates_in_index():
    """בדיקת כפולים בדף האינדקס"""
    print("🔍 בודק כפולים בדף האינדקס...")
    
    # קריאת דף האינדקס
    with open("blog/index.html", 'r', encoding='utf-8') as f:
        content = f.read()
    
    # מציאת כל הקישורים
    links = re.findall(r'posts/fb_(\d+)_', content)
    print(f"📊 סה\"כ קישורים: {len(links)}")
    
    # ספירת כפולים
    duplicates = Counter(links)
    unique_count = len(duplicates)
    duplicate_count = sum(1 for count in duplicates.values() if count > 1)
    
    print(f"📊 post_ids ייחודיים: {unique_count}")
    print(f"📊 post_ids כפולים: {duplicate_count}")
    
    if duplicate_count > 0:
        print("\n🔍 10 הכפולים הנפוצים ביותר:")
        for post_id, count in duplicates.most_common(10):
            print(f"   {post_id}: {count} פעמים")
    
    return duplicate_count

if __name__ == "__main__":
    check_duplicates_in_index()

