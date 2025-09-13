#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
בדיקת בעיות בבלוג - דפי פוסטים חסרים
"""

import sqlite3
import os
from pathlib import Path

def check_blog_issues():
    print("🔍 בדיקת בעיות בבלוג")
    print("=" * 50)
    
    # חיבור לבסיס הנתונים
    db_path = "dist/blog/posts.db"
    if not os.path.exists(db_path):
        print("❌ בסיס הנתונים לא נמצא!")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # ספירת פוסטים כוללת
    cursor.execute("SELECT COUNT(*) FROM posts")
    total_posts = cursor.fetchone()[0]
    print(f"📊 סה\"כ פוסטים במסד הנתונים: {total_posts:,}")
    
    # בדיקת פוסטים ספציפיים מהלוג
    problem_posts = [
        "fb_1757259524_8999017752765531491",
        "fb_1756392496_-5096609498668776565"
    ]
    
    print("\n🔍 בדיקת פוסטים ספציפיים מהלוג:")
    for post_id in problem_posts:
        cursor.execute("SELECT post_id, title FROM posts WHERE post_id = ?", (post_id,))
        result = cursor.fetchone()
        if result:
            print(f"✅ {post_id}: {result[1][:50]}...")
        else:
            print(f"❌ {post_id}: לא נמצא במסד הנתונים")
    
    # בדיקת קבצי HTML
    posts_dir = Path("dist/blog/posts")
    if posts_dir.exists():
        html_files = list(posts_dir.glob("*.html"))
        print(f"\n📁 קבצי HTML קיימים: {len(html_files):,}")
        
        # בדיקת הפוסטים הבעייתיים
        print("\n🔍 בדיקת קבצי HTML לפוסטים הבעייתיים:")
        for post_id in problem_posts:
            html_file = posts_dir / f"{post_id}.html"
            if html_file.exists():
                print(f"✅ {post_id}.html: קיים")
            else:
                print(f"❌ {post_id}.html: חסר")
    else:
        print("❌ תיקיית posts לא נמצאה!")
    
    # בדיקת פוסטים עם מדיה
    cursor.execute("SELECT COUNT(*) FROM posts WHERE media_files IS NOT NULL AND media_files != ''")
    posts_with_media = cursor.fetchone()[0]
    print(f"\n🎬 פוסטים עם מדיה: {posts_with_media:,}")
    
    # בדיקת פוסטים ללא מדיה
    cursor.execute("SELECT COUNT(*) FROM posts WHERE media_files IS NULL OR media_files = ''")
    posts_without_media = cursor.fetchone()[0]
    print(f"📝 פוסטים ללא מדיה: {posts_without_media:,}")
    
    # בדיקת פוסטים לפי שנה
    cursor.execute("SELECT year, COUNT(*) FROM posts GROUP BY year ORDER BY year")
    year_stats = cursor.fetchall()
    print(f"\n📅 פוסטים לפי שנה:")
    for year, count in year_stats:
        print(f"  {year}: {count:,} פוסטים")
    
    conn.close()
    
    print("\n" + "=" * 50)
    print("✅ בדיקה הושלמה")

if __name__ == "__main__":
    check_blog_issues()
