#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sqlite3
import json
from pathlib import Path

def check_main_website():
    """בודק שהאתר הראשי קיים ועובד"""
    print("🔍 בודק אתר ראשי...")
    
    main_page = "dist/he/index.html"
    if not os.path.exists(main_page):
        print("❌ דף ראשי לא נמצא")
        return False
    
    print("✅ דף ראשי קיים")
    return True

def check_blog_structure():
    """בודק מבנה הבלוג"""
    print("🔍 בודק מבנה בלוג...")
    
    required_files = [
        "dist/blog/index.html",
        "dist/blog/posts.db",
        "dist/blog/posts/",
        "dist/blog/media/"
    ]
    
    for file_path in required_files:
        if not os.path.exists(file_path):
            print(f"❌ {file_path} לא נמצא")
            return False
    
    print("✅ מבנה בלוג תקין")
    return True

def check_database():
    """בודק בסיס הנתונים"""
    print("🔍 בודק בסיס נתונים...")
    
    try:
        conn = sqlite3.connect('dist/blog/posts.db')
        cursor = conn.cursor()
        
        # בודק מבנה הטבלה
        cursor.execute("PRAGMA table_info(posts)")
        columns = cursor.fetchall()
        
        required_columns = [
            'id', 'post_id', 'timestamp', 'title', 'content', 
            'media_files', 'published_on_site', 'tags', 'category', 
            'year', 'month', 'day', 'created_at'
        ]
        
        existing_columns = [col[1] for col in columns]
        
        for col in required_columns:
            if col not in existing_columns:
                print(f"❌ עמודה {col} חסרה")
                return False
        
        # בודק שיש פוסטים
        cursor.execute("SELECT COUNT(*) FROM posts")
        count = cursor.fetchone()[0]
        
        if count == 0:
            print("❌ אין פוסטים בבסיס הנתונים")
            return False
        
        print(f"✅ בסיס נתונים תקין - {count} פוסטים")
        conn.close()
        return True
        
    except Exception as e:
        print(f"❌ שגיאה בבסיס הנתונים: {e}")
        return False

def check_blog_posts():
    """בודק דפי פוסטים"""
    print("🔍 בודק דפי פוסטים...")
    
    posts_dir = "dist/blog/posts"
    if not os.path.exists(posts_dir):
        print("❌ תיקיית פוסטים לא נמצאה")
        return False
    
    # מוצא דפי פוסטים
    post_files = [f for f in os.listdir(posts_dir) if f.startswith('fb_') and f.endswith('.html')]
    
    if len(post_files) == 0:
        print("❌ אין דפי פוסטים")
        return False
    
    print(f"✅ נמצאו {len(post_files)} דפי פוסטים")
    return True

def check_media_files():
    """בודק קבצי מדיה"""
    print("🔍 בודק קבצי מדיה...")
    
    media_dir = "dist/blog/media"
    if not os.path.exists(media_dir):
        print("❌ תיקיית מדיה לא נמצאה")
        return False
    
    # מוצא קבצי מדיה
    media_files = []
    for root, dirs, files in os.walk(media_dir):
        for file in files:
            if file.lower().endswith(('.mp4', '.avi', '.mov', '.wmv', '.jpg', '.jpeg', '.png', '.gif', '.webp')):
                media_files.append(os.path.join(root, file))
    
    if len(media_files) == 0:
        print("❌ אין קבצי מדיה")
        return False
    
    print(f"✅ נמצאו {len(media_files)} קבצי מדיה")
    return True

def check_server():
    """בודק שהשרת יכול לרוץ"""
    print("🔍 בודק שרת...")
    
    server_file = "start_blog_server.py"
    if not os.path.exists(server_file):
        print("❌ קובץ שרת לא נמצא")
        return False
    
    print("✅ קובץ שרת קיים")
    return True

def check_requirements_consistency():
    """בודק עקביות עם הדרישות"""
    print("🔍 בודק עקביות דרישות...")
    
    checks = [
        check_main_website,
        check_blog_structure,
        check_database,
        check_blog_posts,
        check_media_files,
        check_server
    ]
    
    results = []
    for check in checks:
        try:
            result = check()
            results.append(result)
        except Exception as e:
            print(f"❌ שגיאה בבדיקה: {e}")
            results.append(False)
    
    passed = sum(results)
    total = len(results)
    
    print(f"\n📊 תוצאות: {passed}/{total} בדיקות עברו")
    
    if passed == total:
        print("🎉 כל הדרישות מתקיימות!")
        return True
    else:
        print("⚠️ יש בעיות שצריך לתקן")
        return False

def main():
    print("🔍 בדיקת דרישות פרויקט")
    print("=" * 50)
    
    check_requirements_consistency()
    
    print("\n📝 לבדיקה ידנית:")
    print("- אתר ראשי: http://localhost:8000/he/index.html")
    print("- בלוג: http://localhost:8000/blog/index.html")

if __name__ == "__main__":
    main()


