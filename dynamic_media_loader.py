#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
יצירת סקריפט דינמי שיחפש מדיה בתיקיות ויציג אותה
"""

import os
from pathlib import Path
import re

def create_dynamic_media_loader():
    """יצירת סקריפט דינמי שיחפש מדיה בתיקיות ויציג אותה"""
    print("🔍 יוצר סקריפט דינמי לחיפוש מדיה...")
    
    # JavaScript שיחפש מדיה בתיקיות
    js_code = """
    function findAndLoadMedia(mediaName, containerId) {
        const container = document.getElementById(containerId);
        if (!container) return;
        
        // רשימת תיקיות לחיפוש
        const searchPaths = [
            '../media/',
            '../../Facebook posts/facebook-limorshakked-11_09_2025-cCvAPXBp/this_profile\'s_activity_across_facebook/posts/media/videos/',
            '../../Facebook posts/facebook-limorshakked-11_09_2025-C6esQekQ/this_profile\'s_activity_across_facebook/posts/media/videos/',
            '../../Facebook posts/facebook-limorshakked-11_09_2025-cCvAPXBp/this_profile\'s_activity_across_facebook/posts/media/photos/',
            '../../Facebook posts/facebook-limorshakked-11_09_2025-C6esQekQ/this_profile\'s_activity_across_facebook/posts/media/photos/',
            '../../Facebook posts/facebook-limorshakked-11_09_2025-cCvAPXBp/this_profile\'s_activity_across_facebook/posts/media/images/',
            '../../Facebook posts/facebook-limorshakked-11_09_2025-C6esQekQ/this_profile\'s_activity_across_facebook/posts/media/images/',
            '../../Facebook posts/facebook-limorshakked-11_09_2025-cCvAPXBp/this_profile\'s_activity_across_facebook/posts/media/tmwnwtbzyrzmn_2Df2-teNNw/',
            '../../Facebook posts/facebook-limorshakked-11_09_2025-C6esQekQ/this_profile\'s_activity_across_facebook/posts/media/tmwnwtbzyrzmn_2Df2-teNNw/'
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
        let currentIndex = 0;
        const isVideo = mediaName.toLowerCase().endsWith('.mp4');
        
        function tryNextPath() {
            if (currentIndex >= searchPaths.length) {
                // לא נמצא הקובץ
                container.innerHTML = '<p>❌ המדיה לא נמצאה</p>';
                return;
            }
            
            const currentPath = searchPaths[currentIndex] + mediaName;
            
            if (isVideo) {
                checkVideoExists(currentPath, (exists) => {
                    if (exists) {
                        container.innerHTML = `
                            <video controls style="max-width: 100%; height: auto; border-radius: 10px; margin: 10px 0; box-shadow: 0 4px 8px rgba(0,0,0,0.1);">
                                <source src="${currentPath}" type="video/mp4">
                                <p>הדפדפן שלך אינו תומך בתג הווידאו.</p>
                            </video>
                        `;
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
    
    return js_code

def update_posts_with_dynamic_loader():
    """עדכון כל הפוסטים עם הטוען הדינמי"""
    print("🔄 מעדכן פוסטים עם טוען דינמי...")
    
    posts_dir = Path("blog/posts")
    js_code = create_dynamic_media_loader()
    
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
                    findAndLoadMedia('{filename}', 'video-container-{filename}');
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
                    findAndLoadMedia('{filename}', 'img-container-{filename}');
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
    
    print(f"📊 עודכנו {updated_posts} פוסטים עם טוען דינמי")
    print("✅ סיום עדכון פוסטים עם טוען דינמי")

if __name__ == "__main__":
    update_posts_with_dynamic_loader()
