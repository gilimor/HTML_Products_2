import os
import re
from pathlib import Path

def update_all_facebook_paths():
    """עדכן את כל הנתיבים מ-Facebook posts ל-facebook_posts"""
    
    # כל הנתיבים החדשים ללא רווחים
    all_base_paths = [
        '../media/',
        # facebook_posts נתיבים (ללא רווחים)
        '../../facebook_posts/facebook-limorshakked-11_09_2025-C6esQekQ/this_profile%27s_activity_across_facebook/posts/media/videos/',
        '../../facebook_posts/facebook-limorshakked-11_09_2025-cCvAPXBp/this_profile%27s_activity_across_facebook/posts/media/videos/',
        '../../facebook_posts/facebook-limorshakked-11_09_2025-cCvAPXBp/this_profile%27s_activity_across_facebook/posts/media/hlwtmhnyyd_el6cGuiAKg/',
        '../../facebook_posts/facebook-limorshakked-11_09_2025-cCvAPXBp/this_profile%27s_activity_across_facebook/posts/media/hlwtmhnyyd_nRyDa_npvw/',
        '../../facebook_posts/facebook-limorshakked-11_09_2025-cCvAPXBp/this_profile%27s_activity_across_facebook/posts/media/InstagramPhotos_bcIfxgIOGw/',
        '../../facebook_posts/facebook-limorshakked-11_09_2025-cCvAPXBp/this_profile%27s_activity_across_facebook/posts/media/lymwrsqdqlynyqhlqwsmtyqhmtqdmt_w8YszBShdw/',
        '../../facebook_posts/facebook-limorshakked-11_09_2025-cCvAPXBp/this_profile%27s_activity_across_facebook/posts/media/mkwnydhnqwsmtyq_okggrzchjw/',
        '../../facebook_posts/facebook-limorshakked-11_09_2025-cCvAPXBp/this_profile%27s_activity_across_facebook/posts/media/tmwnwtbzyrzmn_2Df2-teNNw/',
        '../../facebook_posts/facebook-limorshakked-11_09_2025-cCvAPXBp/this_profile%27s_activity_across_facebook/posts/media/tmwnwtbzyrzmn_ZRd8VbaP4g/',
        '../../facebook_posts/facebook-limorshakked-11_09_2025-cCvAPXBp/this_profile%27s_activity_across_facebook/posts/media/tmwnwtnws_KHJwstk_kg/',
        '../../facebook_posts/facebook-limorshakked-11_09_2025-cCvAPXBp/this_profile%27s_activity_across_facebook/posts/media/tmwnwtprwpyl_anIJcAcNxA/',
        '../../facebook_posts/facebook-limorshakked-11_09_2025-cCvAPXBp/this_profile%27s_activity_across_facebook/posts/media/your_posts/',
        '../../facebook_posts/facebook-limorshakked-11_09_2025-FsCcC2EZ/this_profile%27s_activity_across_facebook/posts/media/videos/',
        '../../facebook_posts/facebook-limorshakked-11_09_2025-TgTG1qGz/this_profile%27s_activity_across_facebook/posts/media/videos/',
        '../../facebook_posts/facebook-limorshakked-11_09_2025-TgTG1qGz/this_profile%27s_activity_across_facebook/posts/media/hlwtmhnyyd_el6cGuiAKg/',
        '../../facebook_posts/facebook-limorshakked-11_09_2025-TgTG1qGz/this_profile%27s_activity_across_facebook/posts/media/tmwnwtbzyrzmn_ZRd8VbaP4g/',
    ]
    
    # יצירת JavaScript עם כל הנתיבים החדשים
    js_code = f'''
    <script>
    const basePaths = {str(all_base_paths).replace("'", '"')};
    
    function findAndLoadMedia(mediaName, containerId, mediaType) {{
        const container = document.getElementById(containerId);
        let currentPathIndex = 0;
        let found = false;
        
        // הצגת מעמיס
        container.innerHTML = `
            <div style="text-align: center; padding: 20px;">
                <div class="loader"></div>
                <p style="margin-top: 10px; color: #666;">מחפש מדיה...</p>
            </div>
        `;
        
        function tryNextPath() {{
            if (found) return;
            
            if (currentPathIndex >= basePaths.length) {{
                container.innerHTML = `
                    <div style="text-align: center; padding: 20px; color: #666;">
                        <p>❌ המדיה ${{mediaName}} לא נמצאה</p>
                        <p style="font-size: 0.9em;">נבדקו ${{basePaths.length}} נתיבים אפשריים</p>
                    </div>
                `;
                return;
            }}
            
            const currentPath = basePaths[currentPathIndex] + mediaName;
            const isVideo = mediaName.toLowerCase().endsWith('.mp4');
            
            // בדיקת קיום הקובץ
            fetch(currentPath, {{ method: 'HEAD' }})
                .then(response => {{
                    if (response.ok) {{
                        // הקובץ נמצא!
                        found = true;
                        if (isVideo || mediaType === 'video') {{
                            container.innerHTML = `
                                <div class="media-container">
                                    <video controls style="max-width: 100%; height: auto; border-radius: 10px; margin: 10px 0; box-shadow: 0 4px 8px rgba(0,0,0,0.1);">
                                        <source src="${{currentPath}}" type="video/mp4">
                                        <p>הדפדפן שלך אינו תומך בתג הווידאו.</p>
                                    </video>
                                    <p style="font-size: 0.8em; color: #666; text-align: center;">נמצא ב: ${{basePaths[currentPathIndex]}}</p>
                                </div>
                            `;
                        }} else {{
                            container.innerHTML = `
                                <div class="media-container">
                                    <img src="${{currentPath}}" alt="תמונה" style="max-width: 100%; height: auto; border-radius: 10px; margin: 10px 0; box-shadow: 0 4px 8px rgba(0,0,0,0.1);">
                                    <p style="font-size: 0.8em; color: #666; text-align: center;">נמצא ב: ${{basePaths[currentPathIndex]}}</p>
                                </div>
                            `;
                        }}
                    }} else {{
                        // הקובץ לא נמצא בנתיב הזה, נסה את הבא
                        currentPathIndex++;
                        tryNextPath();
                    }}
                }})
                .catch(() => {{
                    // שגיאה בבדיקה, נסה את הנתיב הבא
                    currentPathIndex++;
                    tryNextPath();
                }});
        }}
        
        tryNextPath();
    }}
    
    // CSS למעמיס
    const style = document.createElement('style');
    style.textContent = `
        @keyframes spin {{
            0% {{ transform: rotate(0deg); }}
            100% {{ transform: rotate(360deg); }}
        }}
        .loader {{
            border: 4px solid #f3f3f3;
            border-top: 4px solid #667eea;
            border-radius: 50%;
            width: 40px;
            height: 40px;
            animation: spin 2s linear infinite;
            margin: 0 auto;
        }}
    `;
    document.head.appendChild(style);
    </script>
    '''
    
    posts_dir = Path("blog/posts")
    updated_count = 0
    
    for html_file in posts_dir.glob("*.html"):
        with open(html_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # בדיקה אם יש JavaScript קיים שצריך עדכון
        if 'basePaths' in content and 'findAndLoadMedia' in content:
            # מחפש את כל הסקריפט מתחילת <script> עד סוף </script>
            script_pattern = r'<script>.*?const basePaths.*?</script>'
            match = re.search(script_pattern, content, re.DOTALL)
            
            if match:
                # מחליף את הסקריפט הישן בחדש
                new_content = content.replace(match.group(), js_code.strip())
                
                if new_content != content:
                    with open(html_file, 'w', encoding='utf-8') as f:
                        f.write(new_content)
                    updated_count += 1
                    print(f"Updated: {html_file.name}")
    
    print(f"\nUpdated {updated_count} posts with new facebook_posts paths ({len(all_base_paths)} paths)")

if __name__ == "__main__":
    update_all_facebook_paths()
