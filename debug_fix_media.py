#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
תיקון מדיה עם DEBUG LIVE - נראה מה קורה בזמן אמת
"""

import os
import json
import sqlite3
from pathlib import Path
import time

def debug_fix_media():
    print("🚀 תיקון מדיה עם DEBUG LIVE")
    print("=" * 60)
    
    # חיבור למסד נתונים
    db_path = "dist/blog/posts.db"
    print(f"🔍 בודק מסד נתונים: {db_path}")
    
    if not os.path.exists(db_path):
        print(f"❌ מסד נתונים לא נמצא: {db_path}")
        return
    
    print("✅ מסד נתונים נמצא")
    
    try:
        conn = sqlite3.connect(db_path)
        print("✅ חיבור למסד נתונים הצליח")
        
        cursor = conn.cursor()
        
        # ספירה כללית
        print("📊 סופר פוסטים...")
        cursor.execute("SELECT COUNT(*) FROM posts")
        total_posts = cursor.fetchone()[0]
        print(f"📊 סה\"כ פוסטים במסד נתונים: {total_posts}")
        
        # פוסטים עם מדיה
        print("🔍 מחפש פוסטים עם מדיה...")
        cursor.execute("""
            SELECT post_id, media_files 
            FROM posts 
            WHERE media_files IS NOT NULL 
            AND media_files != '[]'
            AND media_files != 'null'
            ORDER BY post_id
        """)
        
        posts_with_media = cursor.fetchall()
        print(f"📷 פוסטים עם מדיה: {len(posts_with_media)}")
        
        if not posts_with_media:
            print("❌ לא נמצאו פוסטים עם מדיה")
            conn.close()
            return
        
        # תיקון כל הפוסטים
        fixed_count = 0
        skipped_count = 0
        error_count = 0
        
        start_time = time.time()
        
        for i, (post_id, media_files_json) in enumerate(posts_with_media, 1):
            print(f"\n--- פוסט {i}/{len(posts_with_media)}: {post_id} ---")
            
            try:
                # פענוח JSON
                print(f"🔍 מפענח JSON...")
                media_files = json.loads(media_files_json)
                print(f"📁 קבצי מדיה: {media_files}")
                
                if not media_files:
                    print("⏭️ אין קבצי מדיה - דולג")
                    skipped_count += 1
                    continue
                
                # בדיקת קיום תיקיית מדיה
                media_dir = f"dist/blog/media/{post_id}"
                print(f"🔍 בודק תיקיית מדיה: {media_dir}")
                
                if not os.path.exists(media_dir):
                    print(f"❌ תיקיית מדיה לא נמצאה - דולג")
                    skipped_count += 1
                    continue
                
                print("✅ תיקיית מדיה קיימת")
                
                # בדיקת קיום קובץ HTML
                html_file = f"dist/blog/posts/fb_{post_id}.html"
                print(f"🔍 בודק קובץ HTML: {html_file}")
                
                if not os.path.exists(html_file):
                    print(f"❌ קובץ HTML לא נמצא - דולג")
                    skipped_count += 1
                    continue
                
                print("✅ קובץ HTML קיים")
                
                # קריאת קובץ HTML
                print("📖 קורא קובץ HTML...")
                with open(html_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                print(f"📏 גודל קובץ: {len(content)} תווים")
                
                # בדיקה אם כבר תוקן
                if '<div class="media-item">' in content:
                    print("✅ כבר תוקן - דולג")
                    skipped_count += 1
                    continue
                
                # בדיקה אם יש div.media ריק
                if '<div class="media"></div>' not in content:
                    print("❌ לא נמצא div.media ריק - דולג")
                    skipped_count += 1
                    continue
                
                print("✅ נמצא div.media ריק - מתקן...")
                
                # בניית HTML של מדיה
                print("🔨 בונה HTML של מדיה...")
                media_html = build_media_html(post_id, media_files)
                print(f"📏 גודל HTML חדש: {len(media_html)} תווים")
                
                # החלפת התוכן
                print("🔄 מחליף תוכן...")
                new_content = content.replace('<div class="media"></div>', media_html)
                
                # שמירת הקובץ
                print("💾 שומר קובץ...")
                with open(html_file, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                
                print(f"✅ תוקן בהצלחה - {len(media_files)} קבצי מדיה")
                fixed_count += 1
                
                # הדפסת התקדמות כל 10 פוסטים
                if i % 10 == 0:
                    elapsed = time.time() - start_time
                    print(f"\n📊 התקדמות: {i}/{len(posts_with_media)} ({(i/len(posts_with_media)*100):.1f}%) - {elapsed:.1f} שניות")
                    print(f"✅ תוקנו: {fixed_count}, ⏭️ דולגו: {skipped_count}, ❌ שגיאות: {error_count}")
                
            except Exception as e:
                error_count += 1
                print(f"❌ שגיאה בפוסט {post_id}: {e}")
                
                # אם יש יותר מ-5 שגיאות, עצור
                if error_count > 5:
                    print("🛑 יותר מדי שגיאות - עוצר")
                    break
        
        conn.close()
        print("✅ חיבור למסד נתונים נסגר")
        
        # סיכום
        total_time = time.time() - start_time
        print("\n" + "=" * 60)
        print("✅ תיקון הושלם!")
        print("=" * 60)
        print(f"📊 סה\"כ פוסטים: {len(posts_with_media)}")
        print(f"✅ תוקנו: {fixed_count}")
        print(f"⏭️ דולגו: {skipped_count}")
        print(f"❌ שגיאות: {error_count}")
        print(f"⏱️ זמן כולל: {total_time:.1f} שניות")
        
        if total_time > 0:
            print(f"🚀 מהירות ממוצעת: {len(posts_with_media)/total_time:.1f} פוסטים/שנייה")
        
        if fixed_count > 0:
            print(f"🎉 {fixed_count} פוסטים תוקנו בהצלחה!")
        
    except Exception as e:
        print(f"❌ שגיאה כללית: {e}")
        import traceback
        traceback.print_exc()

def build_media_html(post_id, media_files):
    """בניית HTML של מדיה"""
    print(f"🔨 בונה HTML עבור {len(media_files)} קבצי מדיה")
    
    media_html = '<div class="media">\n'
    media_html += '    <div class="media-item">\n'
    
    # קביעת סוג המדיה
    has_video = any(f.endswith(('.mp4', '.avi', '.mov', '.wmv')) for f in media_files)
    has_image = any(f.endswith(('.jpg', '.jpeg', '.png', '.gif', '.bmp')) for f in media_files)
    
    print(f"🎬 יש סרטונים: {has_video}")
    print(f"🖼️ יש תמונות: {has_image}")
    
    if has_video and has_image:
        media_html += '        <h3>📷📹 מדיה:</h3>\n'
    elif has_video:
        media_html += '        <h3>📹 סרטון:</h3>\n'
    else:
        media_html += '        <h3>📷 תמונה:</h3>\n'
    
    # הוספת קבצי המדיה
    for i, media_file in enumerate(media_files):
        print(f"📁 מעבד קובץ {i+1}/{len(media_files)}: {media_file}")
        
        if media_file.endswith(('.mp4', '.avi', '.mov', '.wmv')):
            # סרטון
            media_html += f'        <video controls style="max-width: 100%; height: auto; border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.1);{" margin-bottom: 10px;" if i < len(media_files) - 1 else ""}">\n'
            media_html += f'            <source src="../media/{post_id}/{media_file}" type="video/mp4">\n'
            media_html += '            הדפדפן שלך לא תומך בווידאו.\n'
            media_html += '        </video>\n'
        else:
            # תמונה
            media_html += f'        <img src="../media/{post_id}/{media_file}" alt="טיפול קוסמטי" style="max-width: 100%; height: auto; border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.1);{" margin-bottom: 10px;" if i < len(media_files) - 1 else ""}" onclick="openImageModal(this.src)">\n'
    
    media_html += '    </div>\n'
    media_html += '</div>'
    
    return media_html

if __name__ == "__main__":
    debug_fix_media()
