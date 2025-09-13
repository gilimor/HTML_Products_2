#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
עדכון JavaScript קיים בפוסטים עם נתיבים נוספים
"""

import os
from pathlib import Path
import re

def update_existing_media_js():
    """עדכון JavaScript קיים בפוסטים עם נתיבים נוספים"""
    print("🔧 מעדכן JavaScript קיים עם נתיבים נוספים...")
    
    posts_dir = Path("blog/posts")
    
    # JavaScript חדש עם כל הנתיבים
    new_base_paths = """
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
        ];"""
    
    # עדכון כל הפוסטים עם ה-JavaScript החדש
    updated_posts = 0
    for html_file in posts_dir.glob("fb_*.html"):
        try:
            content = html_file.read_text(encoding='utf-8')
            
            # חיפוש והחלפת המערך הישן
            old_pattern = r'// רשימת נתיבים אפשריים\s*const basePaths = \[[\s\S]*?\];'
            
            if re.search(old_pattern, content):
                content = re.sub(old_pattern, new_base_paths, content)
                
                html_file.write_text(content, encoding='utf-8')
                updated_posts += 1
                print(f"  ✅ עודכן: {html_file.name}")
                
        except Exception as e:
            print(f"  ❌ שגיאה בעדכון {html_file.name}: {e}")
    
    print(f"📊 עודכנו {updated_posts} פוסטים עם JavaScript מעודכן")
    print("✅ סיום עדכון JavaScript בפוסטים")

if __name__ == "__main__":
    update_existing_media_js()
