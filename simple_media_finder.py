#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
חיפוש פשוט של כל הנתיבים האפשריים לקבצי מדיה
"""

import os
from pathlib import Path
import re

def find_all_media_paths():
    """חיפוש כל הנתיבים האפשריים לקבצי מדיה"""
    print("🔍 מחפש כל הנתיבים האפשריים לקבצי מדיה...")
    
    facebook_posts_dir = Path("Facebook posts")
    
    # חיפוש כל קבצי המדיה
    all_media_files = {}
    
    for media_file in facebook_posts_dir.rglob("*.mp4"):
        filename = media_file.name
        if filename not in all_media_files:
            all_media_files[filename] = []
        all_media_files[filename].append(str(media_file))
    
    for media_file in facebook_posts_dir.rglob("*.jpg"):
        filename = media_file.name
        if filename not in all_media_files:
            all_media_files[filename] = []
        all_media_files[filename].append(str(media_file))
    
    for media_file in facebook_posts_dir.rglob("*.jpeg"):
        filename = media_file.name
        if filename not in all_media_files:
            all_media_files[filename] = []
        all_media_files[filename].append(str(media_file))
    
    for media_file in facebook_posts_dir.rglob("*.png"):
        filename = media_file.name
        if filename not in all_media_files:
            all_media_files[filename] = []
        all_media_files[filename].append(str(media_file))
    
    print(f"📊 נמצאו {len(all_media_files)} קבצי מדיה ייחודיים")
    
    return all_media_files

def create_media_html(media_name, media_type="video"):
    """יצירת HTML עם כל הנתיבים האפשריים"""
    all_media_files = find_all_media_paths()
    
    if media_name not in all_media_files:
        return f'<p>❌ המדיה {media_name} לא נמצאה</p>'
    
    paths = all_media_files[media_name]
    
    # המרת נתיבים ליחסיים
    relative_paths = []
    for path in paths:
        relative_path = path.replace("Facebook posts/", "../../Facebook posts/")
        relative_paths.append(relative_path)
    
    if media_type == "video":
        html = f'''
        <div class="media-container">
            <video controls style="max-width: 100%; height: auto; border-radius: 10px; margin: 10px 0; box-shadow: 0 4px 8px rgba(0,0,0,0.1);">
                <source src="{relative_paths[0]}" type="video/mp4">
                <source src="{relative_paths[1] if len(relative_paths) > 1 else relative_paths[0]}" type="video/mp4">
                <source src="{relative_paths[2] if len(relative_paths) > 2 else relative_paths[0]}" type="video/mp4">
                <p>הדפדפן שלך אינו תומך בתג הווידאו.</p>
            </video>
        </div>
        '''
    else:
        html = f'''
        <div class="media-container">
            <img src="{relative_paths[0]}" alt="תמונה" style="max-width: 100%; height: auto; border-radius: 10px; margin: 10px 0; box-shadow: 0 4px 8px rgba(0,0,0,0.1);" onerror="this.src='{relative_paths[1] if len(relative_paths) > 1 else relative_paths[0]}'; this.onerror=null;">
        </div>
        '''
    
    return html

def update_posts_with_all_paths():
    """עדכון כל הפוסטים עם כל הנתיבים האפשריים"""
    print("🔄 מעדכן פוסטים עם כל הנתיבים האפשריים...")
    
    posts_dir = Path("blog/posts")
    all_media_files = find_all_media_paths()
    
    updated_posts = 0
    for html_file in posts_dir.glob("fb_*.html"):
        try:
            content = html_file.read_text(encoding='utf-8')
            original_content = content
            
            # חיפוש תגי וידאו
            video_matches = re.findall(r'<source src="([^"]+\.mp4)"', content)
            for video_path in video_matches:
                if video_path.startswith("../../Facebook posts/"):
                    filename = os.path.basename(video_path)
                    
                    if filename in all_media_files:
                        paths = all_media_files[filename]
                        relative_paths = [path.replace("Facebook posts/", "../../Facebook posts/") for path in paths]
                        
                        # יצירת HTML עם כל הנתיבים
                        new_video_html = f'''
                <div class="media-container">
                    <video controls style="max-width: 100%; height: auto; border-radius: 10px; margin: 10px 0; box-shadow: 0 4px 8px rgba(0,0,0,0.1);">
                        <source src="{relative_paths[0]}" type="video/mp4">
                        {''.join([f'<source src="{path}" type="video/mp4">' for path in relative_paths[1:]])}
                        <p>הדפדפן שלך אינו תומך בתג הווידאו.</p>
                    </video>
                </div>'''
                        
                        # החלפת תג הווידאו
                        old_video_tag = re.search(r'<video[^>]*>.*?</video>', content, re.DOTALL)
                        if old_video_tag:
                            content = content.replace(old_video_tag.group(0), new_video_html)
            
            # חיפוש תגי תמונה
            img_matches = re.findall(r'<img src="([^"]+\.(?:jpg|jpeg|png|gif))"', content, re.IGNORECASE)
            for img_path in img_matches:
                if img_path.startswith("../../Facebook posts/"):
                    filename = os.path.basename(img_path)
                    
                    if filename in all_media_files:
                        paths = all_media_files[filename]
                        relative_paths = [path.replace("Facebook posts/", "../../Facebook posts/") for path in paths]
                        
                        # יצירת HTML עם כל הנתיבים
                        new_img_html = f'''
                <div class="media-container">
                    <img src="{relative_paths[0]}" alt="תמונה" style="max-width: 100%; height: auto; border-radius: 10px; margin: 10px 0; box-shadow: 0 4px 8px rgba(0,0,0,0.1);" onerror="this.src='{relative_paths[1] if len(relative_paths) > 1 else relative_paths[0]}'; this.onerror=null;">
                </div>'''
                        
                        # החלפת תג התמונה
                        old_img_tag = f'<img src="{img_path}"'
                        content = content.replace(old_img_tag, new_img_html)
            
            if content != original_content:
                html_file.write_text(content, encoding='utf-8')
                updated_posts += 1
                print(f"  ✅ עודכן: {html_file.name}")
                
        except Exception as e:
            print(f"  ❌ שגיאה בעדכון {html_file.name}: {e}")
    
    print(f"📊 עודכנו {updated_posts} פוסטים עם כל הנתיבים האפשריים")
    print("✅ סיום עדכון פוסטים")

if __name__ == "__main__":
    update_posts_with_all_paths()
