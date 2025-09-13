#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sqlite3
import os
from pathlib import Path
import json
import time

def progressive_media_fix():
    """תיקון מדיה עם דיווחי התקדמות מפורטים"""
    
    print("🚀 תיקון מדיה עם דיווחי התקדמות מלאים")
    print("=" * 60)
    
    # שלב 1: בדיקה ראשונית
    print("📊 שלב 1: בדיקה ראשונית...")
    conn = sqlite3.connect('dist/blog/posts.db')
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM posts WHERE media_files != '[]' AND media_files IS NOT NULL")
    total_posts_with_media = cursor.fetchone()[0]
    print(f"   ✅ נמצאו {total_posts_with_media:,} פוסטים עם מדיה במסד הנתונים")
    
    # שלב 2: תכנון העבודה
    print(f"\n📋 שלב 2: תכנון העבודה...")
    batch_size = 20  # נעבד 20 פוסטים בכל פעם
    total_batches = (total_posts_with_media + batch_size - 1) // batch_size
    print(f"   📦 נחלק ל-{total_batches} קבוצות של {batch_size} פוסטים")
    print(f"   ⏱️ זמן משוער: {total_batches * 2} שניות")
    
    # שלב 3: עיבוד בקבוצות
    print(f"\n🔧 שלב 3: עיבוד בקבוצות...")
    
    total_fixed = 0
    total_already_good = 0
    total_no_media_files = 0
    total_errors = 0
    
    for batch_num in range(min(total_batches, 50)):  # מגביל ל-50 קבוצות ראשונות
        print(f"\n📦 קבוצה {batch_num + 1}/{min(total_batches, 50)}:")
        
        # שליפת קבוצה
        offset = batch_num * batch_size
        cursor.execute("""
            SELECT post_id, title, media_files 
            FROM posts 
            WHERE media_files != '[]' AND media_files IS NOT NULL 
            ORDER BY timestamp DESC
            LIMIT ? OFFSET ?
        """, (batch_size, offset))
        
        batch_posts = cursor.fetchall()
        print(f"   📋 מעבד {len(batch_posts)} פוסטים...")
        
        batch_fixed = 0
        batch_already_good = 0
        batch_no_media = 0
        batch_errors = 0
        
        for i, (post_id, title, media_files_json) in enumerate(batch_posts):
            html_file = f"dist/blog/posts/{post_id}.html"
            
            try:
                if os.path.exists(html_file):
                    # קריאת הקובץ
                    with open(html_file, 'r', encoding='utf-8') as f:
                        content = f.read()
                    
                    # בדיקה אם כבר יש מדיה
                    if '<video' in content or 'src="../media/' in content:
                        batch_already_good += 1
                        print(f"     ✅ {i+1:2d}/{'20':2s} כבר תקין: {post_id}")
                    else:
                        # ניסיון תיקון
                        media_dir = f"dist/blog/media/{post_id}"
                        if os.path.exists(media_dir):
                            files = [f for f in os.listdir(media_dir) if f.lower().endswith(('.mp4', '.jpg', '.png', '.gif'))]
                            
                            if files:
                                # יצירת HTML למדיה
                                media_html = '<div class="media">\n'
                                for filename in files:
                                    if filename.lower().endswith('.mp4'):
                                        media_html += f'  <video controls style="max-width:100%; margin:10px 0;"><source src="../media/{post_id}/{filename}" type="video/mp4"></video>\n'
                                    else:
                                        media_html += f'  <img src="../media/{post_id}/{filename}" style="max-width:100%; margin:10px 0; border-radius:10px;">\n'
                                media_html += '</div>\n'
                                
                                # הוספה לתוכן
                                if '</div>\n        \n        <div class="navigation">' in content:
                                    new_content = content.replace(
                                        '</div>\n        \n        <div class="navigation">',
                                        f'{media_html}</div>\n        \n        <div class="navigation">'
                                    )
                                    
                                    with open(html_file, 'w', encoding='utf-8') as f:
                                        f.write(new_content)
                                    
                                    batch_fixed += 1
                                    print(f"     🔧 {i+1:2d}/{'20':2s} תוקן: {post_id} ({len(files)} קבצים)")
                                else:
                                    batch_errors += 1
                                    print(f"     ❌ {i+1:2d}/{'20':2s} שגיאת מבנה: {post_id}")
                            else:
                                batch_no_media += 1
                                print(f"     ⚠️ {i+1:2d}/{'20':2s} אין קבצים: {post_id}")
                        else:
                            batch_no_media += 1
                            print(f"     ⚠️ {i+1:2d}/{'20':2s} אין תיקיה: {post_id}")
                else:
                    batch_errors += 1
                    print(f"     ❌ {i+1:2d}/{'20':2s} HTML חסר: {post_id}")
            
            except Exception as e:
                batch_errors += 1
                print(f"     ❌ {i+1:2d}/{'20':2s} שגיאה: {post_id} - {str(e)[:50]}")
        
        # סיכום קבוצה
        total_fixed += batch_fixed
        total_already_good += batch_already_good
        total_no_media_files += batch_no_media
        total_errors += batch_errors
        
        print(f"   📊 סיכום קבוצה: ✅ {batch_fixed} תוקנו, ✅ {batch_already_good} תקינים, ⚠️ {batch_no_media} ללא קבצים, ❌ {batch_errors} שגיאות")
        
        # סיכום מצטבר
        processed_so_far = (batch_num + 1) * batch_size
        print(f"   📈 מצטבר עד כה: {processed_so_far}/{min(total_posts_with_media, 1000)} | תוקנו: {total_fixed} | תקינים: {total_already_good}")
        
        # הפסקה קצרה לשליטה
        time.sleep(0.5)
    
    conn.close()
    
    # סיכום סופי
    print(f"\n🎉 סיכום סופי:")
    print(f"   📊 פוסטים שנבדקו: {min(total_posts_with_media, 1000):,}")
    print(f"   🔧 תוקנו עכשיו: {total_fixed:,}")
    print(f"   ✅ היו כבר תקינים: {total_already_good:,}")
    print(f"   ⚠️ ללא קבצי מדיה: {total_no_media_files:,}")
    print(f"   ❌ שגיאות: {total_errors:,}")
    print(f"   📈 סה\"כ פוסטים עם מדיה פעילה: {total_fixed + total_already_good:,}")
    
    return {
        'total_checked': min(total_posts_with_media, 1000),
        'fixed': total_fixed,
        'already_good': total_already_good,
        'no_media': total_no_media_files,
        'errors': total_errors,
        'success_rate': ((total_fixed + total_already_good) / min(total_posts_with_media, 1000)) * 100 if total_posts_with_media > 0 else 0
    }

if __name__ == "__main__":
    results = progressive_media_fix()
    
    print(f"\n🚀 התוצאות מוכנות לעדכון דרישות הפרויקט:")
    print(f"   📊 אחוז הצלחה: {results['success_rate']:.1f}%")
    print(f"   🎯 פוסטים פעילים: {results['fixed'] + results['already_good']:,}")
