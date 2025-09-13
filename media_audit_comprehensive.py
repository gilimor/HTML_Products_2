#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
בדיקה מקיפה של מצב המדיה בפוסטים
יוצר טבלת ניהול מפורטת של כל הבעיות
"""

import sqlite3
import json
import os
from pathlib import Path
from datetime import datetime

def audit_media_comprehensive():
    """בדיקה מקיפה של מצב המדיה"""
    print("🔍 בדיקה מקיפה של מצב המדיה בפוסטים")
    print("=" * 60)
    
    # חיבור למסד נתונים
    db_path = "dist/blog/posts.db"
    if not os.path.exists(db_path):
        print(f"❌ מסד נתונים לא נמצא: {db_path}")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # סטטיסטיקות כלליות
    cursor.execute("SELECT COUNT(*) FROM posts")
    total_posts = cursor.fetchone()[0]
    
    cursor.execute("""
        SELECT COUNT(*) FROM posts 
        WHERE media_files IS NOT NULL 
        AND media_files != '[]' 
        AND media_files != 'null'
    """)
    posts_with_media = cursor.fetchone()[0]
    
    print(f"📊 סה\"כ פוסטים: {total_posts}")
    print(f"📷 פוסטים עם מדיה: {posts_with_media}")
    
    # קבלת כל הפוסטים עם מדיה
    cursor.execute("""
        SELECT post_id, title, content, media_files, timestamp
        FROM posts 
        WHERE media_files IS NOT NULL 
        AND media_files != '[]' 
        AND media_files != 'null'
        ORDER BY post_id
    """)
    
    posts = cursor.fetchall()
    
    # קטגוריות בעיות
    issues = {
        'missing_html': [],           # אין קובץ HTML
        'missing_media_dir': [],      # אין תיקיית מדיה
        'missing_media_files': [],    # קבצי מדיה חסרים
        'empty_media_div': [],        # div.media ריק
        'already_fixed': [],          # כבר תוקן
        'json_parse_error': [],       # שגיאת פענוח JSON
        'working_correctly': []       # עובד תקין
    }
    
    print(f"\n🔍 בודק {len(posts)} פוסטים...")
    
    for i, (post_id, title, content, media_files_json, timestamp) in enumerate(posts):
        if (i + 1) % 100 == 0:
            print(f"📊 התקדמות: {i+1}/{len(posts)}")
        
        # בדיקת קובץ HTML
        html_file = f"dist/blog/posts/fb_{post_id}.html"
        if not os.path.exists(html_file):
            issues['missing_html'].append({
                'post_id': post_id,
                'title': title[:50] + "..." if len(title) > 50 else title,
                'issue': 'קובץ HTML חסר'
            })
            continue
        
        # פענוח JSON
        try:
            media_files = json.loads(media_files_json)
            if not media_files:
                issues['working_correctly'].append({
                    'post_id': post_id,
                    'title': title[:50] + "..." if len(title) > 50 else title,
                    'status': 'אין קבצי מדיה'
                })
                continue
        except:
            issues['json_parse_error'].append({
                'post_id': post_id,
                'title': title[:50] + "..." if len(title) > 50 else title,
                'issue': 'שגיאת פענוח JSON'
            })
            continue
        
        # בדיקת תיקיית מדיה
        media_dir = f"dist/blog/media/{post_id}"
        if not os.path.exists(media_dir):
            issues['missing_media_dir'].append({
                'post_id': post_id,
                'title': title[:50] + "..." if len(title) > 50 else title,
                'media_count': len(media_files),
                'issue': 'תיקיית מדיה חסרה'
            })
            continue
        
        # בדיקת קבצי מדיה
        missing_files = []
        for media_file in media_files:
            if isinstance(media_file, dict) and 'uri' in media_file:
                file_path = media_file['uri']
            else:
                file_path = media_file
            
            file_name = os.path.basename(file_path)
            media_file_path = os.path.join(media_dir, file_name)
            
            if not os.path.exists(media_file_path):
                missing_files.append(file_name)
        
        if missing_files:
            issues['missing_media_files'].append({
                'post_id': post_id,
                'title': title[:50] + "..." if len(title) > 50 else title,
                'missing_files': missing_files,
                'total_media': len(media_files),
                'issue': f'חסרים {len(missing_files)} קבצי מדיה'
            })
            continue
        
        # בדיקת קובץ HTML
        try:
            with open(html_file, 'r', encoding='utf-8') as f:
                html_content = f.read()
            
            # בדיקה אם כבר תוקן
            if '<div class="media-item">' in html_content:
                issues['already_fixed'].append({
                    'post_id': post_id,
                    'title': title[:50] + "..." if len(title) > 50 else title,
                    'status': 'כבר תוקן'
                })
                continue
            
            # בדיקה אם יש div.media ריק
            if '<div class="media"></div>' in html_content:
                issues['empty_media_div'].append({
                    'post_id': post_id,
                    'title': title[:50] + "..." if len(title) > 50 else title,
                    'media_count': len(media_files),
                    'issue': 'div.media ריק - צריך תיקון'
                })
            else:
                issues['working_correctly'].append({
                    'post_id': post_id,
                    'title': title[:50] + "..." if len(title) > 50 else title,
                    'status': 'עובד תקין'
                })
        
        except Exception as e:
            issues['json_parse_error'].append({
                'post_id': post_id,
                'title': title[:50] + "..." if len(title) > 50 else title,
                'issue': f'שגיאה בקריאת HTML: {str(e)}'
            })
    
    conn.close()
    
    # הדפסת סיכום
    print("\n" + "=" * 60)
    print("📊 סיכום בדיקת מדיה")
    print("=" * 60)
    
    total_issues = 0
    for category, items in issues.items():
        count = len(items)
        total_issues += count
        status_icon = "✅" if category == 'working_correctly' or category == 'already_fixed' else "❌"
        print(f"{status_icon} {category}: {count}")
    
    print(f"\n📊 סה\"כ בעיות: {total_issues}")
    print(f"✅ עובד תקין: {len(issues['working_correctly']) + len(issues['already_fixed'])}")
    
    # שמירת דוח מפורט
    save_detailed_report(issues)
    
    return issues

def save_detailed_report(issues):
    """שמירת דוח מפורט לקובץ"""
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    report_file = f"media_audit_report_{timestamp}.txt"
    
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write("דוח בדיקת מדיה מפורט\n")
        f.write("=" * 50 + "\n\n")
        
        for category, items in issues.items():
            if not items:
                continue
                
            f.write(f"\n{category.upper()} ({len(items)} פריטים):\n")
            f.write("-" * 30 + "\n")
            
            for item in items:
                f.write(f"ID: {item['post_id']}\n")
                f.write(f"כותרת: {item['title']}\n")
                if 'issue' in item:
                    f.write(f"בעיה: {item['issue']}\n")
                if 'status' in item:
                    f.write(f"סטטוס: {item['status']}\n")
                if 'media_count' in item:
                    f.write(f"מספר קבצי מדיה: {item['media_count']}\n")
                if 'missing_files' in item:
                    f.write(f"קבצים חסרים: {', '.join(item['missing_files'])}\n")
                f.write("\n")
    
    print(f"📄 דוח מפורט נשמר: {report_file}")

if __name__ == "__main__":
    issues = audit_media_comprehensive()
    
    # הצגת פוסטים שצריכים תיקון
    fix_needed = []
    for category in ['missing_html', 'missing_media_dir', 'missing_media_files', 'empty_media_div']:
        fix_needed.extend(issues[category])
    
    if fix_needed:
        print(f"\n🔧 פוסטים שצריכים תיקון: {len(fix_needed)}")
        print("הראשונים 10:")
        for i, item in enumerate(fix_needed[:10]):
            print(f"{i+1}. {item['post_id']} - {item['title']}")
    else:
        print("\n🎉 כל הפוסטים עובדים תקין!")

