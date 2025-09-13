#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
תיקון פוסטים מקוננים - גרסה פשוטה
"""

import re
from pathlib import Path

def fix_nested_posts_simple():
    """תיקון פוסטים מקוננים בדף האינדקס"""
    print("🔧 מתקן פוסטים מקוננים...")
    
    index_file = Path("blog/index.html")
    content = index_file.read_text(encoding='utf-8')
    
    # מציאת תחילת וסוף הרשימה
    start_marker = '<div class="posts-grid">'
    end_marker = '    </div>\n\n    <script>'
    
    start_pos = content.find(start_marker)
    end_pos = content.find(end_marker, start_pos)
    
    if start_pos == -1 or end_pos == -1:
        print("❌ לא נמצא הקטע הנכון בדף")
        return
    
    # חילוק התוכן לחלקים
    before = content[:start_pos + len(start_marker)]
    posts_section = content[start_pos + len(start_marker):end_pos]
    after = content[end_pos:]
    
    # נבנה רשימה חדשה של פוסטים ייחודיים
    # נחפש כל post-card ונוסיף רק את הראשון של כל post_id
    seen_post_ids = set()
    unique_posts = []
    
    # נחפש כל post-card
    post_pattern = r'<div class="post-card">(.*?)</div>\s*</div>'
    matches = list(re.finditer(post_pattern, posts_section, re.DOTALL))
    
    print(f"📊 נמצאו {len(matches)} פוסטים בסך הכל")
    
    for match in matches:
        post_content = match.group(1)
        
        # חילוץ post_id
        link_match = re.search(r'posts/fb_(\d+)_', post_content)
        if link_match:
            post_id = link_match.group(1)
            
            # אם לא ראינו את ה-post_id הזה, נוסיף אותו
            if post_id not in seen_post_ids:
                seen_post_ids.add(post_id)
                unique_posts.append(f'<div class="post-card">{post_content}</div>\n        </div>')
                print(f"  ✅ הוספתי פוסט {post_id}")
            else:
                print(f"  ⏭️ דילגתי על כפול {post_id}")
    
    print(f"📊 פוסטים ייחודיים: {len(unique_posts)}")
    
    # בניית התוכן החדש
    new_posts_section = '\n        '.join(unique_posts)
    new_content = before + new_posts_section + after
    
    # שמירת הקובץ
    index_file.write_text(new_content, encoding='utf-8')
    print("✅ פוסטים מקוננים תוקנו!")

if __name__ == "__main__":
    fix_nested_posts_simple()

