#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
תיקון פשוט של פוסט אחד לבדיקה
"""

import os
from pathlib import Path

def fix_one_post():
    """תיקון פוסט אחד לבדיקה"""
    print("🔧 מתקן פוסט אחד לבדיקה...")
    
    # קריאת הפוסט
    post_file = Path("blog/posts/fb_734_לימור_שקד_-_קוסמטיקה_מתקדמת_הוסיףהוסיפה_סרטון_חדש.html")
    
    if not post_file.exists():
        print("❌ הפוסט לא קיים")
        return
    
    content = post_file.read_text(encoding='utf-8')
    print("📄 קרא את הפוסט")
    
    # חיפוש שם הקובץ
    import re
    video_match = re.search(r'<source src="[^"]+/([^"/]+\.mp4)"', content)
    if video_match:
        filename = video_match.group(1)
        print(f"🎥 נמצא קובץ וידאו: {filename}")
        
        # חיפוש הקובץ בתיקיות
        facebook_posts_dir = Path("Facebook posts")
        found_files = list(facebook_posts_dir.rglob(filename))
        
        if found_files:
            print(f"✅ נמצא הקובץ: {found_files[0]}")
            
            # העתקה לתיקיית מדיה
            media_dir = Path("blog/media")
            media_dir.mkdir(exist_ok=True)
            
            dest_file = media_dir / filename
            if not dest_file.exists():
                import shutil
                shutil.copy2(found_files[0], dest_file)
                print(f"📁 הועתק לתיקיית מדיה")
            
            # עדכון הנתיב בפוסט
            old_path = f'<source src="../../Facebook posts/facebook-limorshakked-11_09_2025-C6esQekQ/this_profile\'s_activity_across_facebook/posts/media/videos/{filename}"'
            new_path = f'<source src="../media/{filename}"'
            
            if old_path in content:
                content = content.replace(old_path, new_path)
                post_file.write_text(content, encoding='utf-8')
                print("✅ עודכן הנתיב בפוסט")
            else:
                print("⚠️ לא נמצא הנתיב הישן")
        else:
            print(f"❌ לא נמצא הקובץ: {filename}")
    else:
        print("❌ לא נמצא תג וידאו")

if __name__ == "__main__":
    fix_one_post()
