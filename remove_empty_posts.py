#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
הסרת פוסטים עם "אין תוכן"
"""

import re
from pathlib import Path

def remove_empty_posts():
    """הסרת פוסטים עם 'אין תוכן'"""
    print("🗑️ מסיר פוסטים עם 'אין תוכן'...")
    
    posts_dir = Path("blog/posts")
    removed_count = 0
    kept_count = 0
    
    for html_file in posts_dir.glob("fb_*.html"):
        try:
            content = html_file.read_text(encoding='utf-8')
            
            # בדיקה אם יש "אין תוכן"
            if "אין תוכן." in content:
                # בדיקה אם יש תוכן אמיתי אחר
                content_match = re.search(r'<div class="content">.*?<p>(.*?)</p>', content, re.DOTALL)
                if content_match:
                    post_text = content_match.group(1).strip()
                    # אם התוכן הוא רק "אין תוכן" או קישור פשוט
                    if post_text == "אין תוכן." or post_text.startswith("https://www.facebook.com"):
                        html_file.unlink()  # מחיקת הקובץ
                        removed_count += 1
                        print(f"  🗑️ הוסר: {html_file.name}")
                    else:
                        kept_count += 1
                else:
                    html_file.unlink()  # מחיקת הקובץ
                    removed_count += 1
                    print(f"  🗑️ הוסר: {html_file.name}")
            else:
                kept_count += 1
                
        except Exception as e:
            print(f"⚠️ שגיאה בעיבוד {html_file.name}: {e}")
    
    print(f"\n📊 תוצאות:")
    print(f"  - פוסטים שהוסרו: {removed_count}")
    print(f"  - פוסטים שנשמרו: {kept_count}")
    print(f"  - סה\"כ פוסטים: {kept_count}")

if __name__ == "__main__":
    remove_empty_posts()

