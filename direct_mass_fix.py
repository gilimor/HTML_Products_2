#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
תיקון ישיר של כל הפוסטים עם מדיה
"""

import os
import json
from pathlib import Path

def direct_mass_fix():
    print("🚀 תיקון ישיר של כל הפוסטים עם מדיה")
    print("=" * 60)
    
    # סריקת כל קובצי HTML
    posts_dir = Path("dist/blog/posts")
    if not posts_dir.exists():
        print("❌ תיקיית פוסטים לא נמצאה")
        return
    
    html_files = list(posts_dir.glob("fb_*.html"))
    print(f"📊 נמצאו {len(html_files)} קובצי HTML")
    
    fixed_count = 0
    skipped_count = 0
    error_count = 0
    
    for i, html_file in enumerate(html_files, 1):
        if i % 100 == 0:
            print(f"⏳ עובד... {i}/{len(html_files)} ({(i/len(html_files)*100):.1f}%)")
        
        try:
            # חילוץ post_id
            post_id = html_file.stem.replace("fb_", "")
            
            # בדיקת קיום תיקיית מדיה
            media_dir = Path(f"dist/blog/media/{post_id}")
            if not media_dir.exists():
                skipped_count += 1
                continue
            
            # רשימת קבצי מדיה
            media_files = [f.name for f in media_dir.iterdir() if f.is_file()]
            if not media_files:
                skipped_count += 1
                continue
            
            # קריאת קובץ HTML
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # בדיקה אם כבר תוקן
            if '<div class="media-item">' in content:
                skipped_count += 1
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
                
                fixed_count += 1
            else:
                skipped_count += 1
                
        except Exception as e:
            error_count += 1
            if error_count <= 10:  # הדפס רק 10 שגיאות ראשונות
                print(f"❌ שגיאה בקובץ {html_file.name}: {e}")
    
    # סיכום
    print("\n" + "=" * 60)
    print("✅ תיקון הושלם!")
    print("=" * 60)
    print(f"📊 סה\"כ קבצים: {len(html_files)}")
    print(f"✅ תוקנו: {fixed_count}")
    print(f"⏭️ דולגו: {skipped_count}")
    print(f"❌ שגיאות: {error_count}")
    
    if fixed_count > 0:
        print(f"🎉 {fixed_count} פוסטים תוקנו בהצלחה!")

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
    direct_mass_fix()
