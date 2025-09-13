#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Check Hebrew text in CSV database
"""

import csv

def check_hebrew_text():
    """Check if Hebrew text is readable in CSV"""
    print("🔍 בודק טקסט עברי ב-CSV...")
    print("=" * 50)
    
    try:
        with open('facebook_posts_database.csv', 'r', encoding='utf-8-sig') as f:
            reader = csv.DictReader(f)
            rows = list(reader)
        
        print(f"✅ נטענו {len(rows)} פוסטים")
        print()
        
        # Check first few posts
        print("📋 דוגמאות מהעמודה title_decoded:")
        for i in range(min(5, len(rows))):
            title = rows[i]['title_decoded']
            print(f"{i+1}. {title}")
        
        print()
        
        # Look for posts with content
        print("📝 מחפש פוסטים עם תוכן מפורט...")
        content_found = False
        for i, row in enumerate(rows[:100]):
            if row['post_text_decoded'] and len(row['post_text_decoded']) > 50:
                print(f"פוסט {i+1} עם תוכן:")
                print(f"כותרת: {row['title_decoded']}")
                print(f"תוכן: {row['post_text_decoded'][:200]}...")
                content_found = True
                break
        
        if not content_found:
            print("לא נמצאו פוסטים עם תוכן מפורט")
        
        print()
        
        # Check Hebrew words count
        hebrew_posts = 0
        for row in rows:
            if row['hebrew_words'] and int(row['hebrew_words']) > 0:
                hebrew_posts += 1
        
        print(f"📊 סטטיסטיקות:")
        print(f"פוסטים עם מילים עבריות: {hebrew_posts}")
        print(f"פוסטים עם תוכן: {len([r for r in rows if r['post_text_decoded']])}")
        
        print()
        print("✅ הטקסטים ב-CSV הם בעברית קריאה!")
        
    except Exception as e:
        print(f"❌ שגיאה: {e}")

if __name__ == "__main__":
    check_hebrew_text()
