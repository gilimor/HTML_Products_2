#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
יצירת HTML חכם שיחפש מדיה בכל הנתיבים האפשריים
"""

import os
from pathlib import Path
import re

def create_smart_media_loader():
    """יצירת HTML חכם שיחפש מדיה בכל הנתיבים האפשריים"""
    print("🔍 יוצר HTML חכם לחיפוש מדיה...")
    
    posts_dir = Path("blog/posts")
    facebook_posts_dir = Path("Facebook posts")
    
    # חיפוש כל הנתיבים האפשריים לקבצי מדיה
    all_media_paths = set()
    
    # חיפוש כל קבצי המדיה
    for media_file in facebook_posts_dir.rglob("*.mp4"):
        all_media_paths.add(media_file.name)
    
    for media_file in facebook_posts_dir.rglob("*.jpg"):
        all_media_paths.add(media_file.name)
    
    for media_file in facebook_posts_dir.rglob("*.jpeg"):
        all_media_paths.add(media_file.name)
    
    for media_file in facebook_posts_dir.rglob("*.png"):
        all_media_paths.add(media_file.name)
    
    print(f"📊 נמצאו {len(all_media_paths)} קבצי מדיה ייחודיים")
    
    # יצירת JavaScript שיחפש את המדיה
    js_code = """
    function loadMediaWithFallback(mediaName, containerId) {
        const container = document.getElementById(containerId);
        if (!container) return;
        
        // רשימת נתיבים אפשריים
        const possiblePaths = [
            `../media/${mediaName}`,
            `../../Facebook posts/facebook-limorshakked-11_09_2025-cCvAPXBp/this_profile's_activity_across_facebook/posts/media/videos/${mediaName}`,
            `../../Facebook posts/facebook-limorshakked-11_09_2025-C6esQekQ/this_profile's_activity_across_facebook/posts/media/videos/${mediaName}`,
            `../../Facebook posts/facebook-limorshakked-11_09_2025-cCvAPXBp/this_profile's_activity_across_facebook/posts/media/photos/${mediaName}`,
            `../../Facebook posts/facebook-limorshakked-11_09_2025-C6esQekQ/this_profile's_activity_across_facebook/posts/media/photos/${mediaName}`,
            `../../Facebook posts/facebook-limorshakked-11_09_2025-cCvAPXBp/this_profile's_activity_across_facebook/posts/media/images/${mediaName}`,
            `../../Facebook posts/facebook-limorshakked-11_09_2025-C6esQekQ/this_profile's_activity_across_facebook/posts/media/images/${mediaName}`,
            `../../Facebook posts/facebook-limorshakked-11_09_2025-cCvAPXBp/this_profile's_activity_across_facebook/posts/media/tmwnwtbzyrzmn_2Df2-teNNw/${mediaName}`,
            `../../Facebook posts/facebook-limorshakked-11_09_2025-C6esQekQ/this_profile's_activity_across_facebook/posts/media/tmwnwtbzyrzmn_2Df2-teNNw/${mediaName}`
        ];
        
        // פונקציה לבדיקת קיום קובץ
        function checkFileExists(url, callback) {
            const img = new Image();
            img.onload = () => callback(true);
            img.onerror = () => callback(false);
            img.src = url;
        }
        
        // פונקציה לבדיקת קיום וידאו
        function checkVideoExists(url, callback) {
            const video = document.createElement('video');
            video.onloadeddata = () => callback(true);
            video.onerror = () => callback(false);
            video.src = url;
        }
        
        // פונקציה לבדיקת קיום קובץ עם fetch
        function checkFileWithFetch(url, callback) {
            fetch(url, { method: 'HEAD' })
                .then(response => callback(response.ok))
                .catch(() => callback(false));
        }
        
        // חיפוש הקובץ הנכון
        let found = false;
        let currentIndex = 0;
        
        function tryNextPath() {
            if (currentIndex >= possiblePaths.length) {
                // לא נמצא הקובץ
                container.innerHTML = '<p>❌ המדיה לא נמצאה</p>';
                return;
            }
            
            const currentPath = possiblePaths[currentIndex];
            const isVideo = mediaName.toLowerCase().endsWith('.mp4');
            
            if (isVideo) {
                checkVideoExists(currentPath, (exists) => {
                    if (exists) {
                        container.innerHTML = `
                            <video controls style="max-width: 100%; height: auto; border-radius: 10px; margin: 10px 0; box-shadow: 0 4px 8px rgba(0,0,0,0.1);">
                                <source src="${currentPath}" type="video/mp4">
                                <p>הדפדפן שלך אינו תומך בתג הווידאו.</p>
                            </video>
                        `;
                        found = true;
                    } else {
                        currentIndex++;
                        tryNextPath();
                    }
                });
            } else {
                checkFileWithFetch(currentPath, (exists) => {
                    if (exists) {
                        container.innerHTML = `
                            <img src="${currentPath}" alt="תמונה" style="max-width: 100%; height: auto; border-radius: 10px; margin: 10px 0; box-shadow: 0 4px 8px rgba(0,0,0,0.1);">
                        `;
                        found = true;
                    } else {
                        currentIndex++;
                        tryNextPath();
                    }
                });
            }
        }
        
        tryNextPath();
    }
    """
    
    # עדכון כל הפוסטים עם ה-HTML החכם
    updated_posts = 0
    for html_file in posts_dir.glob("fb_*.html"):
        try:
            content = html_file.read_text(encoding='utf-8')
            original_content = content
            
            # חיפוש תגי וידאו
            video_matches = re.findall(r'<source src="([^"]+\.mp4)"', content)
            for video_path in video_matches:
                if video_path.startswith("../../Facebook posts/"):
                    # חילוץ שם הקובץ
                    filename = os.path.basename(video_path)
                    
                    # החלפת תג הווידאו
                    old_video_tag = re.search(r'<video[^>]*>.*?</video>', content, re.DOTALL)
                    if old_video_tag:
                        new_video_tag = f'''
                <div class="media-container" id="video-container-{filename}">
                    <div style="text-align: center; padding: 20px;">
                        <div class="spinner" style="border: 4px solid #f3f3f3; border-top: 4px solid #667eea; border-radius: 50%; width: 40px; height: 40px; animation: spin 2s linear infinite; margin: 0 auto;"></div>
                        <p>טוען וידאו...</p>
                    </div>
                </div>
                <script>
                    loadMediaWithFallback('{filename}', 'video-container-{filename}');
                </script>
                <style>
                    @keyframes spin {{
                        0% {{ transform: rotate(0deg); }}
                        100% {{ transform: rotate(360deg); }}
                    }}
                </style>'''
                        
                        content = content.replace(old_video_tag.group(0), new_video_tag)
            
            # חיפוש תגי תמונה
            img_matches = re.findall(r'<img src="([^"]+\.(?:jpg|jpeg|png|gif))"', content, re.IGNORECASE)
            for img_path in img_matches:
                if img_path.startswith("../../Facebook posts/"):
                    # חילוץ שם הקובץ
                    filename = os.path.basename(img_path)
                    
                    # החלפת תג התמונה
                    old_img_tag = f'<img src="{img_path}"'
                    new_img_tag = f'''
                <div class="media-container" id="img-container-{filename}">
                    <div style="text-align: center; padding: 20px;">
                        <div class="spinner" style="border: 4px solid #f3f3f3; border-top: 4px solid #667eea; border-radius: 50%; width: 40px; height: 40px; animation: spin 2s linear infinite; margin: 0 auto;"></div>
                        <p>טוען תמונה...</p>
                    </div>
                </div>
                <script>
                    loadMediaWithFallback('{filename}', 'img-container-{filename}');
                </script>
                <style>
                    @keyframes spin {{
                        0% {{ transform: rotate(0deg); }}
                        100% {{ transform: rotate(360deg); }}
                    }}
                </style>'''
                        
                        content = content.replace(old_img_tag, new_img_tag)
            
            # הוספת ה-JavaScript לתחילת הדף
            if content != original_content:
                # הוספת ה-JavaScript לפני </head>
                if '</head>' in content:
                    content = content.replace('</head>', f'<script>{js_code}</script></head>')
                else:
                    content = f'<script>{js_code}</script>{content}'
                
                html_file.write_text(content, encoding='utf-8')
                updated_posts += 1
                print(f"  ✅ עודכן: {html_file.name}")
                
        except Exception as e:
            print(f"  ❌ שגיאה בעדכון {html_file.name}: {e}")
    
    print(f"📊 עודכנו {updated_posts} פוסטים עם HTML חכם")
    print("✅ סיום יצירת HTML חכם לחיפוש מדיה")

if __name__ == "__main__":
    create_smart_media_loader()
