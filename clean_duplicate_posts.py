#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sqlite3
from pathlib import Path

def clean_duplicate_posts():
    """מנקה פוסטים כפולים ומשאיר רק אחד מכל פוסט"""
    
    print("🧹 מנקה פוסטים כפולים...")
    
    # מביא את כל הפוסטים הייחודיים מבסיס הנתונים
    conn = sqlite3.connect('dist/blog/posts.db')
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT DISTINCT post_id 
        FROM posts 
        WHERE content IS NOT NULL 
        AND content != '' 
        AND content != 'None'
        AND LENGTH(content) > 50
        ORDER BY timestamp DESC
    """)
    
    unique_posts = [row[0] for row in cursor.fetchall()]
    conn.close()
    
    print(f"נמצאו {len(unique_posts)} פוסטים ייחודיים בבסיס הנתונים")
    
    # מוצא את כל קבצי ה-HTML
    posts_dir = Path("dist/blog/posts")
    all_html_files = list(posts_dir.glob("fb_*.html"))
    
    print(f"נמצאו {len(all_html_files)} קבצי HTML")
    
    # מחפש קבצים כפולים
    files_to_keep = set()
    files_to_delete = []
    
    for post_id in unique_posts:
        # מחפש קבצים עבור הפוסט הזה
        matching_files = []
        
        # מחפש קבצים רגילים (fb_post_id.html)
        normal_file = posts_dir / f"fb_{post_id}.html"
        if normal_file.exists():
            matching_files.append(normal_file)
        
        # מחפש קבצים כפולים (fb_fb_post_id.html)
        double_file = posts_dir / f"fb_fb_{post_id}.html"
        if double_file.exists():
            matching_files.append(double_file)
        
        if matching_files:
            # שומר את הקובץ הראשון (הרגיל אם קיים, אחרת הכפול)
            if normal_file.exists():
                files_to_keep.add(normal_file)
                # מוחק את הקבצים הכפולים
                for file in matching_files[1:]:
                    files_to_delete.append(file)
            else:
                # אם אין קובץ רגיל, שומר את הכפול ומשנה את השם
                files_to_keep.add(matching_files[0])
                for file in matching_files[1:]:
                    files_to_delete.append(file)
    
    print(f"יקח {len(files_to_keep)} קבצים")
    print(f"ימחק {len(files_to_delete)} קבצים כפולים")
    
    # מוחק קבצים כפולים
    deleted_count = 0
    for file_path in files_to_delete:
        try:
            file_path.unlink()
            deleted_count += 1
            if deleted_count % 100 == 0:
                print(f"נמחקו {deleted_count} קבצים...")
        except Exception as e:
            print(f"❌ שגיאה במחיקת {file_path}: {e}")
    
    print(f"✅ נמחקו {deleted_count} קבצים כפולים")
    
    # בודק כמה קבצים נשארו
    remaining_files = list(posts_dir.glob("fb_*.html"))
    print(f"📊 נשארו {len(remaining_files)} קבצי פוסטים")
    
    return len(remaining_files)

def main():
    print("🧹 ניקוי פוסטים כפולים")
    print("=" * 40)
    
    remaining_count = clean_duplicate_posts()
    
    print(f"\n🎉 סיום ניקוי!")
    print(f"📊 נשארו {remaining_count} פוסטים ייחודיים")
    print("🌐 הבלוג זמין ב: http://localhost:8000/blog/index.html")

if __name__ == "__main__":
    main()


