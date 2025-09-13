#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
תיקון כפולים ופוסטים חסרים
"""

import os
import shutil
from pathlib import Path
from collections import Counter

def fix_duplicates_and_missing():
    """תיקון כפולים ופוסטים חסרים"""
    print("🔧 מתקן כפולים ופוסטים חסרים...")
    
    blog_posts_dir = Path("blog/posts")
    backup_dir = Path("blog/posts_backup")
    
    # יצירת גיבוי
    if not backup_dir.exists():
        print("📦 יוצר גיבוי...")
        shutil.copytree(blog_posts_dir, backup_dir)
        print("✅ גיבוי נוצר")
    
    # סריקת קבצים
    blog_files = list(blog_posts_dir.glob("*.html"))
    print(f"📊 סה\"כ קבצים: {len(blog_files)}")
    
    # חילוץ post_id מקבצי HTML
    post_id_to_files = {}
    for html_file in blog_files:
        filename = html_file.name
        if filename.startswith('fb_'):
            # חילוץ post_id מהשם
            parts = filename.replace('.html', '').split('_')
            if len(parts) >= 2:
                post_id = parts[1]
                if post_id not in post_id_to_files:
                    post_id_to_files[post_id] = []
                post_id_to_files[post_id].append(html_file)
    
    # מציאת כפולים
    duplicates = {pid: files for pid, files in post_id_to_files.items() if len(files) > 1}
    print(f"🔄 נמצאו {len(duplicates)} כפולים")
    
    # מחיקת כפולים (שומר רק את הראשון)
    removed_count = 0
    for post_id, files in duplicates.items():
        # שומר את הקובץ הראשון, מוחק את השאר
        keep_file = files[0]
        for file_to_remove in files[1:]:
            try:
                file_to_remove.unlink()
                removed_count += 1
                print(f"   🗑️ הוסר: {file_to_remove.name}")
            except Exception as e:
                print(f"   ❌ שגיאה בהסרת {file_to_remove.name}: {e}")
    
    print(f"✅ הוסרו {removed_count} קבצים כפולים")
    
    # בדיקת קבצים שלא עובדים
    print(f"\n🔍 בודק קבצים שלא עובדים...")
    broken_files = []
    
    for html_file in blog_posts_dir.glob("*.html"):
        try:
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # בדיקה אם הקובץ תקין
            if len(content) < 1000:  # קבצים קטנים מדי
                broken_files.append(html_file)
                continue
                
            # בדיקה אם יש תוכן
            if 'content' not in content.lower() and 'post' not in content.lower():
                broken_files.append(html_file)
                continue
                
        except Exception as e:
            broken_files.append(html_file)
            print(f"   ❌ שגיאה בקריאת {html_file.name}: {e}")
    
    print(f"❌ נמצאו {len(broken_files)} קבצים לא תקינים")
    
    # תיקון קבצים לא תקינים
    for broken_file in broken_files[:10]:  # תיקון 10 ראשונים
        try:
            print(f"   🔧 מתקן: {broken_file.name}")
            # יצירת קובץ בסיסי
            basic_content = f"""<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>פוסט {broken_file.stem}</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; }}
        .container {{ max-width: 800px; margin: 0 auto; }}
        .error {{ color: red; background: #ffe6e6; padding: 20px; border-radius: 5px; }}
    </style>
</head>
<body>
    <div class="container">
        <h1>פוסט {broken_file.stem}</h1>
        <div class="error">
            <h2>⚠️ פוסט זה דורש תיקון</h2>
            <p>הפוסט הזה לא נטען כראוי. אנא פנה למנהל המערכת.</p>
        </div>
        <a href="../index.html">← חזרה לבלוג</a>
    </div>
</body>
</html>"""
            
            with open(broken_file, 'w', encoding='utf-8') as f:
                f.write(basic_content)
                
        except Exception as e:
            print(f"   ❌ שגיאה בתיקון {broken_file.name}: {e}")
    
    # ספירה סופית
    final_files = list(blog_posts_dir.glob("*.html"))
    print(f"\n📊 תוצאות:")
    print(f"   - קבצים לפני: {len(blog_files)}")
    print(f"   - קבצים אחרי: {len(final_files)}")
    print(f"   - הוסרו: {len(blog_files) - len(final_files)}")
    
    print(f"\n✅ תיקון הושלם!")

if __name__ == "__main__":
    fix_duplicates_and_missing()

