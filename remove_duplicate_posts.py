#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
הסרת פוסטים כפולים לפי תוכן טקסט
"""

import sqlite3
import hashlib
from collections import defaultdict

def remove_duplicate_posts():
    print("🔍 זיהוי והסרת פוסטים כפולים לפי תוכן טקסט")
    print("=" * 60)
    
    # חיבור לבסיס הנתונים
    db_path = "dist/blog/posts.db"
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # קבלת כל הפוסטים
    cursor.execute("SELECT post_id, title, content FROM posts ORDER BY timestamp DESC")
    all_posts = cursor.fetchall()
    
    print(f"📊 סה\"כ פוסטים במסד: {len(all_posts):,}")
    
    # יצירת hash לכל תוכן
    content_hashes = defaultdict(list)
    content_to_keep = {}
    
    for post_id, title, content in all_posts:
        # יצירת hash מהתוכן והכותרת
        content_text = f"{title}|{content}".strip()
        content_hash = hashlib.md5(content_text.encode('utf-8')).hexdigest()
        
        content_hashes[content_hash].append({
            'post_id': post_id,
            'title': title,
            'content': content
        })
    
    print(f"🔍 זוהו {len(content_hashes)} תוכן ייחודי")
    
    # זיהוי כפילויות
    duplicates_found = 0
    posts_to_remove = []
    
    for content_hash, posts in content_hashes.items():
        if len(posts) > 1:
            duplicates_found += len(posts) - 1
            # שמירת הפוסט הראשון (החדש ביותר)
            keep_post = posts[0]
            content_to_keep[content_hash] = keep_post
            
            # סימון השאר למחיקה
            for post in posts[1:]:
                posts_to_remove.append(post['post_id'])
        else:
            # תוכן ייחודי - שמירה
            content_to_keep[content_hash] = posts[0]
    
    print(f"❌ נמצאו {duplicates_found} פוסטים כפולים")
    print(f"✅ יישמרו {len(content_to_keep)} פוסטים ייחודיים")
    
    if not posts_to_remove:
        print("✅ אין פוסטים כפולים להסרה!")
        conn.close()
        return
    
    # מחיקת הפוסטים הכפולים
    print(f"\n🗑️ מוחק {len(posts_to_remove)} פוסטים כפולים...")
    
    # מחיקה באצוות
    batch_size = 1000
    for i in range(0, len(posts_to_remove), batch_size):
        batch = posts_to_remove[i:i + batch_size]
        placeholders = ','.join(['?' for _ in batch])
        cursor.execute(f"DELETE FROM posts WHERE post_id IN ({placeholders})", batch)
        
        if i % 5000 == 0:
            print(f"   מחק {i + len(batch)} מתוך {len(posts_to_remove)}...")
    
    conn.commit()
    
    # סטטיסטיקות סופיות
    cursor.execute("SELECT COUNT(*) FROM posts")
    final_count = cursor.fetchone()[0]
    
    print(f"\n✅ הושלם!")
    print(f"📊 פוסטים לפני: {len(all_posts):,}")
    print(f"📊 פוסטים אחרי: {final_count:,}")
    print(f"🗑️ פוסטים שנמחקו: {len(posts_to_remove):,}")
    print(f"📈 שיפור: {((len(all_posts) - final_count) / len(all_posts) * 100):.1f}%")
    
    conn.close()

if __name__ == "__main__":
    remove_duplicate_posts()
