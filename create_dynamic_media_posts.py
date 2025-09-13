#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
יצירת פוסטים עם JavaScript דינמי לחיפוש מדיה
"""

import os
from pathlib import Path
import re

def create_dynamic_media_posts():
    """יצירת פוסטים עם JavaScript דינמי לחיפוש מדיה"""
    print("🔧 יוצר פוסטים עם JavaScript דינמי לחיפוש מדיה...")
    
    posts_dir = Path("blog/posts")
    
    # JavaScript לחיפוש דינמי של מדיה
    media_search_js = """
    function findAndLoadMedia(mediaName, containerId, mediaType = 'auto') {
        const container = document.getElementById(containerId);
        if (!container) return;
        
        // הצגת מעמיס
        container.innerHTML = `
            <div style="text-align: center; padding: 20px;">
                <div class="loader" style="border: 4px solid #f3f3f3; border-top: 4px solid #667eea; border-radius: 50%; width: 40px; height: 40px; animation: spin 2s linear infinite; margin: 0 auto;"></div>
                <p style="margin-top: 10px;">מחפש מדיה...</p>
            </div>
        `;
        
        // רשימת נתיבים אפשריים
        const basePaths = [
            '../media/',
            '../../Facebook posts/facebook-limorshakked-11_09_2025-cCvAPXBp/this_profile\\'s_activity_across_facebook/posts/media/videos/',
            '../../Facebook posts/facebook-limorshakked-11_09_2025-C6esQekQ/this_profile\\'s_activity_across_facebook/posts/media/videos/',
            '../../Facebook posts/facebook-limorshakked-11_09_2025-FsCcC2EZ/this_profile\\'s_activity_across_facebook/posts/media/videos/',
            '../../Facebook posts/facebook-limorshakked-11_09_2025-TgTG1qGz/this_profile\\'s_activity_across_facebook/posts/media/videos/',
            '../../Facebook posts/facebook-limorshakked-11_09_2025-cCvAPXBp/this_profile\\'s_activity_across_facebook/posts/media/photos/',
            '../../Facebook posts/facebook-limorshakked-11_09_2025-C6esQekQ/this_profile\\'s_activity_across_facebook/posts/media/photos/',
            '../../Facebook posts/facebook-limorshakked-11_09_2025-FsCcC2EZ/this_profile\\'s_activity_across_facebook/posts/media/photos/',
            '../../Facebook posts/facebook-limorshakked-11_09_2025-TgTG1qGz/this_profile\\'s_activity_across_facebook/posts/media/photos/',
            '../../Facebook posts/facebook-limorshakked-11_09_2025-cCvAPXBp/this_profile\\'s_activity_across_facebook/posts/media/images/',
            '../../Facebook posts/facebook-limorshakked-11_09_2025-C6esQekQ/this_profile\\'s_activity_across_facebook/posts/media/images/',
            '../../Facebook posts/facebook-limorshakked-11_09_2025-FsCcC2EZ/this_profile\\'s_activity_across_facebook/posts/media/images/',
            '../../Facebook posts/facebook-limorshakked-11_09_2025-TgTG1qGz/this_profile\\'s_activity_across_facebook/posts/media/images/',
            '../../Facebook posts/facebook-limorshakked-11_09_2025-cCvAPXBp/this_profile\\'s_activity_across_facebook/posts/media/tmwnwtbzyrzmn_2Df2-teNNw/',
            '../../Facebook posts/facebook-limorshakked-11_09_2025-C6esQekQ/this_profile\\'s_activity_across_facebook/posts/media/tmwnwtbzyrzmn_2Df2-teNNw/',
            '../../Facebook posts/facebook-limorshakked-11_09_2025-FsCcC2EZ/this_profile\\'s_activity_across_facebook/posts/media/tmwnwtbzyrzmn_2Df2-teNNw/',
            '../../Facebook posts/facebook-limorshakked-11_09_2025-TgTG1qGz/this_profile\\'s_activity_across_facebook/posts/media/tmwnwtbzyrzmn_2Df2-teNNw/'
        ];
        
        let currentPathIndex = 0;
        let found = false;
        
        function tryNextPath() {
            if (currentPathIndex >= basePaths.length) {
                container.innerHTML = `
                    <div style="text-align: center; padding: 20px; color: #666;">
                        <p>❌ המדיה ${mediaName} לא נמצאה</p>
                        <p style="font-size: 0.9em;">נבדקו ${basePaths.length} נתיבים אפשריים</p>
                    </div>
                `;
                return;
            }
            
            const currentPath = basePaths[currentPathIndex] + mediaName;
            const isVideo = mediaName.toLowerCase().endsWith('.mp4');
            
            // בדיקת קיום הקובץ
            fetch(currentPath, { method: 'HEAD' })
                .then(response => {
                    if (response.ok) {
                        // הקובץ נמצא!
                        found = true;
                        if (isVideo || mediaType === 'video') {
                            container.innerHTML = `
                                <div class="media-container">
                                    <video controls style="max-width: 100%; height: auto; border-radius: 10px; margin: 10px 0; box-shadow: 0 4px 8px rgba(0,0,0,0.1);">
                                        <source src="${currentPath}" type="video/mp4">
                                        <p>הדפדפן שלך אינו תומך בתג הווידאו.</p>
                                    </video>
                                    <p style="font-size: 0.8em; color: #666; text-align: center;">נמצא ב: ${basePaths[currentPathIndex]}</p>
                                </div>
                            `;
                        } else {
                            container.innerHTML = `
                                <div class="media-container">
                                    <img src="${currentPath}" alt="תמונה" style="max-width: 100%; height: auto; border-radius: 10px; margin: 10px 0; box-shadow: 0 4px 8px rgba(0,0,0,0.1);">
                                    <p style="font-size: 0.8em; color: #666; text-align: center;">נמצא ב: ${basePaths[currentPathIndex]}</p>
                                </div>
                            `;
                        }
                    } else {
                        // הקובץ לא נמצא בנתיב הזה, נסה את הבא
                        currentPathIndex++;
                        tryNextPath();
                    }
                })
                .catch(() => {
                    // שגיאה בבדיקה, נסה את הנתיב הבא
                    currentPathIndex++;
                    tryNextPath();
                });
        }
        
        tryNextPath();
    }
    
    // CSS למעמיס
    const style = document.createElement('style');
    style.textContent = `
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        .loader {
            border: 4px solid #f3f3f3;
            border-top: 4px solid #667eea;
            border-radius: 50%;
            width: 40px;
            height: 40px;
            animation: spin 2s linear infinite;
            margin: 0 auto;
        }
    `;
    document.head.appendChild(style);
    """
    
    # עדכון כל הפוסטים עם JavaScript דינמי
    updated_posts = 0
    for html_file in posts_dir.glob("fb_*.html"):
        try:
            content = html_file.read_text(encoding='utf-8')
            original_content = content
            
            # חיפוש תגי וידאו ותמונות עם נתיבים שבורים
            media_patterns = [
                (r'<source src="([^"]+\.mp4)"', 'video'),
                (r'<img src="([^"]+\.(?:jpg|jpeg|png|gif))"', 'image')
            ]
            
            for pattern, media_type in media_patterns:
                matches = re.findall(pattern, content, re.IGNORECASE)
                for media_path in matches:
                    if media_path.startswith("../../Facebook posts/") or media_path.startswith("../media/"):
                        filename = os.path.basename(media_path)
                        
                        # יצירת ID ייחודי
                        container_id = f"{media_type}-{filename.replace('.', '_')}"
                        
                        # החלפת התג הישן
                        if media_type == 'video':
                            old_tag = re.search(r'<video[^>]*>.*?</video>', content, re.DOTALL)
                            if old_tag:
                                new_tag = f'''
                <div id="{container_id}"></div>
                <script>
                    findAndLoadMedia('{filename}', '{container_id}', 'video');
                </script>'''
                                content = content.replace(old_tag.group(0), new_tag)
                        else:
                            old_tag = f'<img src="{media_path}"'
                            new_tag = f'''<div id="{container_id}"></div>
                <script>
                    findAndLoadMedia('{filename}', '{container_id}', 'image');
                </script>'''
                            content = content.replace(old_tag, new_tag)
            
            # הוספת JavaScript לתחילת הדף
            if content != original_content and media_search_js not in content:
                if '</head>' in content:
                    content = content.replace('</head>', f'<script>{media_search_js}</script></head>')
                else:
                    content = f'<script>{media_search_js}</script>{content}'
                
                html_file.write_text(content, encoding='utf-8')
                updated_posts += 1
                print(f"  ✅ עודכן: {html_file.name}")
                
        except Exception as e:
            print(f"  ❌ שגיאה בעדכון {html_file.name}: {e}")
    
    print(f"📊 עודכנו {updated_posts} פוסטים עם JavaScript דינמי")
    print("✅ סיום יצירת פוסטים עם חיפוש דינמי")

if __name__ == "__main__":
    create_dynamic_media_posts()
