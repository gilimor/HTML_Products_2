#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
סקריפט ישיר לתיקון מדיה - עובד ישירות עם קבצים
"""

import os
import json
import sqlite3
from pathlib import Path

def fix_media_direct():
    print("🚀 תיקון מדיה ישיר - 5 פוסטים")
    print("=" * 50)
    
    # רשימת פוסטים ידנית (5 פוסטים ראשונים עם מדיה)
    posts_to_fix = [
        "fb_1577305536_-7363194835714338102",
        "fb_1578257199_-8577856413690093877", 
        "fb_1579973214_-610203560045158258",
        "fb_1584277530_-3441945875826953915",
        "fb_1584631451_7248698647569064457"
    ]
    
    fixed_count = 0
    
    for i, post_id in enumerate(posts_to_fix, 1):
        print(f"\n--- פוסט {i}: {post_id} ---")
        
        try:
            # בדיקת קיום תיקיית מדיה
            media_dir = f"dist/blog/media/{post_id}"
            if not os.path.exists(media_dir):
                print(f"❌ תיקיית מדיה לא נמצאה: {media_dir}")
                continue
            
            # רשימת קבצי מדיה
            media_files = [f for f in os.listdir(media_dir) if os.path.isfile(os.path.join(media_dir, f))]
            print(f"קבצי מדיה: {media_files}")
            
            if not media_files:
                print("❌ אין קבצי מדיה")
                continue
            
            # בדיקת קיום קובץ HTML
            html_file = f"dist/blog/posts/fb_{post_id}.html"
            if not os.path.exists(html_file):
                print(f"❌ קובץ HTML לא נמצא: {html_file}")
                continue
            
            # קריאת קובץ HTML
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # בדיקה אם כבר תוקן
            if '<div class="media-item">' in content:
                print("✅ כבר תוקן")
                fixed_count += 1
                continue
            
            # בניית HTML של מדיה
            media_html = build_media_html(post_id, media_files)
            
            # החלפת התוכן
            old_media = '<div class="media"></div>'
            if old_media in content:
                new_content = content.replace(old_media, media_html)
                
                # שמירת הקובץ
                with open(html_file, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                
                print(f"✅ תוקן - {len(media_files)} קבצי מדיה")
                fixed_count += 1
            else:
                print("❌ לא נמצא div.media ריק")
                
        except Exception as e:
            print(f"❌ שגיאה: {e}")
    
    print(f"\n✅ סיום: {fixed_count}/{len(posts_to_fix)} פוסטים תוקנו")

def build_media_html(post_id, media_files):
    """בניית HTML של מדיה"""
    media_html = '<div class="media">\n'
    media_html += '    <div class="media-item">\n'
    
    # קביעת סוג המדיה
    has_video = any(f.endswith(('.mp4', '.avi', '.mov', '.wmv')) for f in media_files)
    has_image = any(f.endswith(('.jpg', '.jpeg', '.png', '.gif', '.bmp')) for f in media_files)
    
    if has_video and has_image:
        media_html += '        <h3>📷📹 מדיה:</h3>\n'
    elif has_video:
        media_html += '        <h3>📹 סרטון:</h3>\n'
    else:
        media_html += '        <h3>📷 תמונה:</h3>\n'
    
    # הוספת קבצי המדיה
    for i, media_file in enumerate(media_files):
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
    fix_media_direct()
