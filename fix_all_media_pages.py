#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sqlite3
import os
from pathlib import Path
import json

def fix_all_media_pages():
    """תיקון כל דפי המדיה - ללא הגבלה!"""
    
    print("🔧 תיקון כל דפי המדיה - ללא הגבלה!")
    print("=" * 50)
    
    conn = sqlite3.connect('dist/blog/posts.db')
    cursor = conn.cursor()
    
    # קבלת כל הפוסטים עם מדיה
    cursor.execute("""
        SELECT post_id, title, content, timestamp, media_files 
        FROM posts 
        WHERE media_files != '[]' AND media_files IS NOT NULL 
        ORDER BY timestamp DESC
    """)
    
    all_posts_with_media = cursor.fetchall()
    print(f"📊 נמצאו {len(all_posts_with_media)} פוסטים עם מדיה במסד הנתונים")
    
    fixed_count = 0
    already_fixed = 0
    no_media_files = 0
    errors = 0
    
    for i, (post_id, title, content, timestamp, media_files_json) in enumerate(all_posts_with_media):
        html_file = f"dist/blog/posts/{post_id}.html"
        
        if os.path.exists(html_file):
            try:
                # קריאת הקובץ הקיים
                with open(html_file, 'r', encoding='utf-8') as f:
                    html_content = f.read()
                
                # בדיקה אם כבר יש מדיה
                if '<video' in html_content or 'src="../media/' in html_content:
                    already_fixed += 1
                    if already_fixed <= 5:
                        print(f"  ✅ כבר תקין: {post_id}")
                    elif already_fixed == 6:
                        print(f"  📊 ממשיך לבדוק...")
                    continue
                
                # יצירת תוכן מדיה
                try:
                    media_files = json.loads(media_files_json)
                except:
                    media_files = []
                
                media_html = create_media_html_for_post(post_id, media_files)
                
                if media_html:
                    # הוספת המדיה לתוכן
                    insertion_point = html_content.rfind('</div>', 0, html_content.rfind('</div>'))
                    if insertion_point != -1:
                        new_content = (html_content[:insertion_point] + 
                                     '\n            ' + media_html + '\n        ' +
                                     html_content[insertion_point:])
                        
                        # כתיבת הקובץ המתוקן
                        with open(html_file, 'w', encoding='utf-8') as f:
                            f.write(new_content)
                        
                        fixed_count += 1
                        if fixed_count <= 10:
                            print(f"  🔧 תוקן: {post_id}")
                        elif fixed_count == 11:
                            print(f"  📊 ממשיך לתקן...")
                        elif fixed_count % 100 == 0:
                            print(f"  📈 תוקנו כבר {fixed_count} דפים...")
                else:
                    no_media_files += 1
                    if no_media_files <= 3:
                        print(f"  ⚠️ אין קבצי מדיה: {post_id}")
            
            except Exception as e:
                errors += 1
                if errors <= 3:
                    print(f"  ❌ שגיאה ב-{post_id}: {e}")
        
        # דיווח התקדמות כל 500 פוסטים
        if (i + 1) % 500 == 0:
            print(f"\n📊 התקדמות: {i+1}/{len(all_posts_with_media)}")
            print(f"   ✅ תוקנו: {fixed_count}")
            print(f"   ✅ כבר תקינים: {already_fixed}")
            print(f"   ⚠️ ללא קבצי מדיה: {no_media_files}")
            print(f"   ❌ שגיאות: {errors}\n")
    
    conn.close()
    
    print(f"\n🎉 סיכום תיקון כל דפי המדיה:")
    print(f"   📊 סה\"כ פוסטים עם מדיה: {len(all_posts_with_media)}")
    print(f"   🔧 תוקנו עכשיו: {fixed_count}")
    print(f"   ✅ היו כבר תקינים: {already_fixed}")
    print(f"   ⚠️ ללא קבצי מדיה בדיסק: {no_media_files}")
    print(f"   ❌ שגיאות: {errors}")
    print(f"   📈 סה\"כ דפים עם מדיה פעילה: {fixed_count + already_fixed}")

def create_media_html_for_post(post_id, media_files):
    """יצירת HTML למדיה לפוסט ספציפי"""
    
    # בדיקת קיום תיקיית מדיה
    media_dir = f"dist/blog/media/{post_id}"
    if not os.path.exists(media_dir):
        return ""
    
    actual_files = os.listdir(media_dir)
    if not actual_files:
        return ""
    
    media_html = '<div class="media">\n<h2>📁 קבצי מדיה:</h2>\n'
    
    for filename in actual_files:
        file_ext = Path(filename).suffix.lower()
        
        if file_ext in ['.mp4', '.mov', '.avi']:
            media_html += f'''<div class="media-item">
    <h3>📹 סרטון: {filename}</h3>
    <video controls style="max-width: 100%; height: auto; border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.1);">
        <source src="../media/{post_id}/{filename}" type="video/mp4">
        הדפדפן שלך לא תומך בווידאו.
    </video>
</div>
'''
        elif file_ext in ['.jpg', '.jpeg', '.png', '.gif', '.webp']:
            media_html += f'''<div class="media-item">
    <h3>🖼️ תמונה: {filename}</h3>
    <img src="../media/{post_id}/{filename}" alt="{filename}" style="max-width: 100%; height: auto; border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.1);">
</div>
'''
    
    media_html += '</div>\n'
    return media_html

def check_final_media_status():
    """בדיקה סופית של מצב המדיה בכל הדפים"""
    
    print(f"\n🔍 בדיקה סופית של מצב המדיה...")
    
    conn = sqlite3.connect('dist/blog/posts.db')
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT COUNT(*) 
        FROM posts 
        WHERE media_files != '[]' AND media_files IS NOT NULL
    """)
    
    total_with_media = cursor.fetchone()[0]
    
    # בדיקת דוגמה של 100 דפים
    cursor.execute("""
        SELECT post_id 
        FROM posts 
        WHERE media_files != '[]' AND media_files IS NOT NULL 
        LIMIT 100
    """)
    
    sample_posts = cursor.fetchall()
    
    pages_with_media_display = 0
    pages_missing = 0
    
    for (post_id,) in sample_posts:
        html_file = f"dist/blog/posts/{post_id}.html"
        
        if os.path.exists(html_file):
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            if '<video' in content or 'src="../media/' in content:
                pages_with_media_display += 1
        else:
            pages_missing += 1
    
    coverage_percentage = (pages_with_media_display / len(sample_posts)) * 100
    
    print(f"   📊 פוסטים עם מדיה במסד: {total_with_media}")
    print(f"   📊 דוגמה נבדקה: {len(sample_posts)} פוסטים")
    print(f"   ✅ דפים עם מדיה מוצגת: {pages_with_media_display}/{len(sample_posts)}")
    print(f"   ❌ דפי HTML חסרים: {pages_missing}")
    print(f"   📈 אחוז כיסוי מדיה: {coverage_percentage:.1f}%")
    
    conn.close()

if __name__ == "__main__":
    fix_all_media_pages()
    check_final_media_status()
