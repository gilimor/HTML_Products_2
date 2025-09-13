#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
סקריפט בדיקה פשוט - נראה מה קורה
"""

import os
import sys
import time

def main():
    print("🚀 בדיקה פשוטה - מתחיל...")
    print(f"📁 תיקייה נוכחית: {os.getcwd()}")
    print(f"🐍 גרסת Python: {sys.version}")
    
    # בדיקה בסיסית
    print("\n🔍 בודק קבצים...")
    
    # בדיקת מסד נתונים
    db_path = "dist/blog/posts.db"
    print(f"📊 בודק מסד נתונים: {db_path}")
    
    if os.path.exists(db_path):
        print("✅ מסד נתונים קיים")
        size = os.path.getsize(db_path)
        print(f"📏 גודל מסד נתונים: {size:,} bytes")
    else:
        print("❌ מסד נתונים לא קיים")
        return
    
    # בדיקת תיקיית פוסטים
    posts_dir = "dist/blog/posts"
    print(f"\n📁 בודק תיקיית פוסטים: {posts_dir}")
    
    if os.path.exists(posts_dir):
        print("✅ תיקיית פוסטים קיימת")
        html_files = [f for f in os.listdir(posts_dir) if f.endswith('.html')]
        print(f"📄 מספר קובצי HTML: {len(html_files)}")
        
        if len(html_files) > 0:
            print(f"📝 דוגמה לקובץ: {html_files[0]}")
    else:
        print("❌ תיקיית פוסטים לא קיימת")
        return
    
    # בדיקת תיקיית מדיה
    media_dir = "dist/blog/media"
    print(f"\n📁 בודק תיקיית מדיה: {media_dir}")
    
    if os.path.exists(media_dir):
        print("✅ תיקיית מדיה קיימת")
        media_dirs = [d for d in os.listdir(media_dir) if os.path.isdir(os.path.join(media_dir, d))]
        print(f"📷 מספר תיקיות מדיה: {len(media_dirs)}")
        
        if len(media_dirs) > 0:
            print(f"📁 דוגמה לתיקיית מדיה: {media_dirs[0]}")
            
            # בדיקת תוכן תיקיית מדיה
            sample_media_dir = os.path.join(media_dir, media_dirs[0])
            media_files = [f for f in os.listdir(sample_media_dir) if os.path.isfile(os.path.join(sample_media_dir, f))]
            print(f"🖼️ קבצי מדיה בדוגמה: {media_files}")
    else:
        print("❌ תיקיית מדיה לא קיימת")
        return
    
    # בדיקת חיבור למסד נתונים
    print(f"\n🔌 בודק חיבור למסד נתונים...")
    try:
        import sqlite3
        conn = sqlite3.connect(db_path)
        print("✅ חיבור למסד נתונים הצליח")
        
        cursor = conn.cursor()
        
        # ספירה כללית
        cursor.execute("SELECT COUNT(*) FROM posts")
        total = cursor.fetchone()[0]
        print(f"📊 סה\"כ פוסטים: {total}")
        
        # פוסטים עם מדיה
        cursor.execute("""
            SELECT COUNT(*) FROM posts 
            WHERE media_files IS NOT NULL 
            AND media_files != '[]'
            AND media_files != 'null'
        """)
        with_media = cursor.fetchone()[0]
        print(f"📷 פוסטים עם מדיה: {with_media}")
        
        # דוגמה לפוסט עם מדיה
        cursor.execute("""
            SELECT post_id, media_files 
            FROM posts 
            WHERE media_files IS NOT NULL 
            AND media_files != '[]'
            AND media_files != 'null'
            LIMIT 1
        """)
        sample = cursor.fetchone()
        if sample:
            print(f"📝 דוגמה לפוסט: {sample[0]}")
            print(f"📁 קבצי מדיה: {sample[1][:100]}...")
        
        conn.close()
        print("✅ חיבור נסגר")
        
    except Exception as e:
        print(f"❌ שגיאה במסד נתונים: {e}")
        return
    
    print(f"\n✅ בדיקה הושלמה בהצלחה!")
    print(f"⏱️ זמן כולל: {time.time():.2f} שניות")

if __name__ == "__main__":
    main()
