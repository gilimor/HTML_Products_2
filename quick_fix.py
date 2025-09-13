#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
סקריפט מהיר לתיקון מדיה - 5 פוסטים בלבד
"""

import os
import sqlite3
import json

def main():
    print("🚀 מתחיל תיקון מהיר - 5 פוסטים")
    
    # בדיקה מהירה של המסד נתונים
    db_path = "dist/blog/posts.db"
    if not os.path.exists(db_path):
        print(f"❌ מסד נתונים לא נמצא: {db_path}")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # ספירה מהירה
    cursor.execute("SELECT COUNT(*) FROM posts WHERE media_files IS NOT NULL AND media_files != '[]' AND media_files != 'null'")
    total = cursor.fetchone()[0]
    print(f"📊 סה\"כ פוסטים עם מדיה: {total}")
    
    # 5 פוסטים ראשונים
    cursor.execute("""
        SELECT post_id, media_files 
        FROM posts 
        WHERE media_files IS NOT NULL 
        AND media_files != '[]'
        AND media_files != 'null'
        ORDER BY post_id
        LIMIT 5
    """)
    
    posts = cursor.fetchall()
    conn.close()
    
    print(f"🔧 מתקן {len(posts)} פוסטים...")
    
    for i, (post_id, media_files_json) in enumerate(posts, 1):
        print(f"\n--- פוסט {i}: {post_id} ---")
        
        try:
            media_files = json.loads(media_files_json)
            print(f"קבצי מדיה: {media_files}")
            
            # בדיקה אם קיים קובץ HTML
            html_file = f"dist/blog/posts/fb_{post_id}.html"
            if os.path.exists(html_file):
                print(f"✅ קובץ HTML קיים: {html_file}")
                
                # בדיקה אם כבר תוקן
                with open(html_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                if '<div class="media-item">' in content:
                    print("✅ כבר תוקן")
                else:
                    print("❌ צריך תיקון")
            else:
                print(f"❌ קובץ HTML לא קיים: {html_file}")
                
        except Exception as e:
            print(f"❌ שגיאה: {e}")

if __name__ == "__main__":
    main()
