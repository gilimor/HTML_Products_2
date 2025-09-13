#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
הסרת כפולים מדף האינדקס - פתרון פשוט
"""

import re
from pathlib import Path

def simple_dedup_index():
    """הסרת כפולים מדף האינדקס בצורה פשוטה"""
    print("🗑️ מסיר כפולים מדף האינדקס...")
    
    index_file = Path("blog/index.html")
    content = index_file.read_text(encoding='utf-8')
    
    # מציאת כל הקישורים
    links = re.findall(r'posts/fb_(\d+)_', content)
    print(f"📊 סה\"כ קישורים לפני: {len(links)}")
    
    # קבלת רשימת post_ids שראינו
    seen_ids = set()
    
    # ספירת כפולים
    for post_id in links:
        if post_id in seen_ids:
            print(f"🔍 מוצא כפול: {post_id}")
            # מציאת הפוסט הראשון עם ה-post_id הזה והסרת השני
            pattern = rf'<div class="post-card">.*?posts/fb_{post_id}_.*?</div>\s*</div>'
            matches = list(re.finditer(pattern, content, re.DOTALL))
            
            if len(matches) > 1:
                # מסיר את הכפולים החל מהשני
                for i in range(len(matches) - 1, 0, -1):
                    match = matches[i]
                    content = content[:match.start()] + content[match.end():]
                print(f"  ✅ הוסרו {len(matches) - 1} כפולים של {post_id}")
        
        seen_ids.add(post_id)
    
    # בדיקה אחרונה
    new_links = re.findall(r'posts/fb_(\d+)_', content)
    print(f"📊 סה\"כ קישורים אחרי: {len(new_links)}")
    print(f"📊 כפולים שהוסרו: {len(links) - len(new_links)}")
    
    # שמירה
    index_file.write_text(content, encoding='utf-8')
    print("✅ דף האינדקס עודכן!")

if __name__ == "__main__":
    simple_dedup_index()

