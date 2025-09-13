#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sqlite3
import os
from pathlib import Path
import json

def quick_check_and_fix():
    """בדיקה מהירה וקטעי תיקון"""
    
    print("⚡ תיקון מהיר בקטעים")
    
    conn = sqlite3.connect('dist/blog/posts.db')
    cursor = conn.cursor()
    
    # ספירה כללית
    cursor.execute("SELECT COUNT(*) FROM posts WHERE media_files != '[]' AND media_files IS NOT NULL")
    total_with_media = cursor.fetchone()[0]
    print(f"📊 סה\"כ פוסטים עם מדיה: {total_with_media}")
    
    # בדיקת 200 פוסטים ראשונים
    cursor.execute("""
        SELECT post_id, media_files 
        FROM posts 
        WHERE media_files != '[]' AND media_files IS NOT NULL 
        ORDER BY timestamp DESC
        LIMIT 200
    """)
    
    posts_to_check = cursor.fetchall()
    
    fixed = 0
    already_good = 0
    missing = 0
    
    for post_id, media_files_json in posts_to_check:
        html_file = f"dist/blog/posts/{post_id}.html"
        
        if os.path.exists(html_file):
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            if '<video' in content or 'src="../media/' in content:
                already_good += 1
            else:
                # תיקון מהיר
                media_dir = f"dist/blog/media/{post_id}"
                if os.path.exists(media_dir):
                    files = os.listdir(media_dir)
                    if files:
                        # הוספה פשוטה של מדיה
                        media_html = ""
                        for f in files:
                            if f.endswith('.mp4'):
                                media_html += f'<video controls src="../media/{post_id}/{f}"></video>'
                            elif f.endswith(('.jpg', '.png')):
                                media_html += f'<img src="../media/{post_id}/{f}" style="max-width:100%">'
                        
                        if media_html:
                            # הוספה לפני סוף div
                            new_content = content.replace('</div>\n        \n        <div class="navigation">', 
                                                        f'{media_html}\n</div>\n        \n        <div class="navigation">')
                            
                            with open(html_file, 'w', encoding='utf-8') as f:
                                f.write(new_content)
                            
                            fixed += 1
        else:
            missing += 1
    
    print(f"✅ תוקנו: {fixed}")
    print(f"✅ כבר תקינים: {already_good}")
    print(f"❌ HTML חסר: {missing}")
    
    # בדיקה מהירה של תוצאות
    sample_fixed = min(5, fixed)
    if sample_fixed > 0:
        print(f"\n🔍 בדיקת {sample_fixed} דפים שתוקנו:")
        cursor.execute("""
            SELECT post_id 
            FROM posts 
            WHERE media_files != '[]' AND media_files IS NOT NULL 
            ORDER BY timestamp DESC
            LIMIT ?
        """, (sample_fixed,))
        
        for (post_id,) in cursor.fetchall():
            html_file = f"dist/blog/posts/{post_id}.html"
            if os.path.exists(html_file):
                with open(html_file, 'r', encoding='utf-8') as f:
                    content = f.read()
                has_media = '<video' in content or '<img src="../media/' in content
                print(f"  {'✅' if has_media else '❌'} {post_id}")
    
    conn.close()

if __name__ == "__main__":
    quick_check_and_fix()
