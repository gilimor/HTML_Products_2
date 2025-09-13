#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
זיהוי כפילויות לפי תוכן טקסט - כדי לראות כמה פוסטים ייחודיים באמת יש
"""

import sqlite3
import hashlib
from collections import defaultdict
from datetime import datetime

def identify_duplicates_by_content():
    """זיהוי כפילויות לפי תוכן טקסט"""
    print("🔍 זיהוי כפילויות לפי תוכן טקסט")
    print("=" * 60)
    
    # חיבור למסד נתונים
    db_path = "dist/blog/posts.db"
    if not os.path.exists(db_path):
        print(f"❌ מסד נתונים לא נמצא: {db_path}")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # קבלת כל הפוסטים עם מדיה
    cursor.execute("""
        SELECT post_id, title, content, media_files, timestamp, published_on_site, tags, category, year, month, day
        FROM posts 
        WHERE media_files IS NOT NULL 
        AND media_files != '[]' 
        AND media_files != 'null'
        ORDER BY timestamp DESC
    """)
    
    posts = cursor.fetchall()
    print(f"📊 נמצאו {len(posts)} פוסטים עם מדיה")
    
    # יצירת hash לכל תוכן
    content_hashes = defaultdict(list)
    unique_posts = []
    
    for post in posts:
        post_id, title, content, media_files, timestamp, published_on_site, tags, category, year, month, day = post
        
        # יצירת hash מהתוכן והכותרת
        content_text = f"{title}|{content}".strip()
        content_hash = hashlib.md5(content_text.encode('utf-8')).hexdigest()
        
        # הוספה לקבוצת hash
        content_hashes[content_hash].append({
            'post_id': post_id,
            'title': title,
            'content': content,
            'media_files': media_files,
            'timestamp': timestamp,
            'published_on_site': published_on_site,
            'tags': tags,
            'category': category,
            'year': year,
            'month': month,
            'day': day,
            'content_hash': content_hash
        })
    
    # ניתוח התוצאות
    total_posts = len(posts)
    unique_content_groups = len(content_hashes)
    duplicate_groups = sum(1 for group in content_hashes.values() if len(group) > 1)
    total_duplicates = sum(len(group) - 1 for group in content_hashes.values() if len(group) > 1)
    
    print(f"\n📈 תוצאות ניתוח כפילויות:")
    print(f"📊 סה\"כ פוסטים עם מדיה: {total_posts}")
    print(f"🎯 קבוצות תוכן ייחודיות: {unique_content_groups}")
    print(f"🔄 קבוצות עם כפילויות: {duplicate_groups}")
    print(f"❌ כפילויות סה\"כ: {total_duplicates}")
    print(f"✅ פוסטים ייחודיים: {unique_content_groups}")
    
    # חישוב אחוזים
    duplicate_percentage = (total_duplicates / total_posts) * 100
    unique_percentage = (unique_content_groups / total_posts) * 100
    
    print(f"\n📊 אחוזים:")
    print(f"🔄 כפילויות: {duplicate_percentage:.1f}%")
    print(f"✅ ייחודיים: {unique_percentage:.1f}%")
    
    # דוגמאות לכפילויות
    print(f"\n🔍 דוגמאות לכפילויות (5 הראשונות):")
    example_count = 0
    for content_hash, group in content_hashes.items():
        if len(group) > 1 and example_count < 5:
            print(f"\n--- קבוצה {example_count + 1} ({len(group)} כפילויות) ---")
            print(f"תוכן: {group[0]['title'][:50]}...")
            for i, post in enumerate(group[:3]):  # רק 3 ראשונים
                print(f"  {i+1}. {post['post_id']} - {post['timestamp']}")
            if len(group) > 3:
                print(f"  ... ועוד {len(group) - 3} כפילויות")
            example_count += 1
    
    # יצירת רשימת פוסטים ייחודיים (הראשון מכל קבוצה)
    print(f"\n🎯 יצירת רשימת פוסטים ייחודיים...")
    for content_hash, group in content_hashes.items():
        # בחירת הפוסט הראשון (הכי חדש) מכל קבוצה
        representative_post = group[0]
        unique_posts.append(representative_post)
    
    print(f"✅ נוצרו {len(unique_posts)} פוסטים ייחודיים")
    
    # שמירת רשימת פוסטים ייחודיים
    save_unique_posts_list(unique_posts)
    
    conn.close()
    
    return {
        'total_posts': total_posts,
        'unique_posts': unique_content_groups,
        'duplicates': total_duplicates,
        'duplicate_percentage': duplicate_percentage,
        'unique_percentage': unique_percentage
    }

def save_unique_posts_list(unique_posts):
    """שמירת רשימת פוסטים ייחודיים לקובץ"""
    filename = f"unique_posts_list_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    
    with open(filename, 'w', encoding='utf-8') as f:
        f.write("רשימת פוסטים ייחודיים (ללא כפילויות)\n")
        f.write("=" * 50 + "\n\n")
        
        for i, post in enumerate(unique_posts, 1):
            f.write(f"{i:4d}. {post['post_id']}\n")
            f.write(f"     כותרת: {post['title'][:80]}...\n")
            f.write(f"     תאריך: {datetime.fromtimestamp(post['timestamp']).strftime('%d/%m/%Y %H:%M')}\n")
            f.write(f"     קטגוריה: {post['category'] or 'כללי'}\n")
            f.write(f"     Hash: {post['content_hash']}\n")
            f.write("-" * 50 + "\n")
    
    print(f"💾 רשימת פוסטים ייחודיים נשמרה ב: {filename}")

if __name__ == "__main__":
    results = identify_duplicates_by_content()
    print(f"\n🎉 ניתוח הושלם!")
    print(f"📊 סה\"כ: {results['total_posts']} פוסטים")
    print(f"✅ ייחודיים: {results['unique_posts']} פוסטים")
    print(f"🔄 כפילויות: {results['duplicates']} פוסטים")
    print(f"📈 {results['unique_percentage']:.1f}% ייחודיים, {results['duplicate_percentage']:.1f}% כפילויות")

