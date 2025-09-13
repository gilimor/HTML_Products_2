#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
תיקון סופי של קישורים בדף האינדקס לפוסטים הנכונים
"""

import re
from pathlib import Path

def fix_index_links_final():
    """תיקון סופי של קישורים בדף האינדקס"""
    print("🔧 מתקן קישורים בדף האינדקס...")
    
    # קריאת דף האינדקס
    index_file = Path("blog/index.html")
    content = index_file.read_text(encoding='utf-8')
    
    # מציאת פוסטים קיימים
    posts_dir = Path("blog/posts")
    existing_posts = {}
    
    for html_file in posts_dir.glob("fb_*.html"):
        # חילוץ post_id מהשם
        match = re.match(r'fb_(\d+)_', html_file.name)
        if match:
            post_id = match.group(1)
            existing_posts[post_id] = html_file.name
    
    print(f"📊 נמצאו {len(existing_posts)} פוסטים קיימים")
    
    # בניית רשימת פוסטים חדשה עם קישורים נכונים
    posts_html = []
    count = 0
    
    for post_id, filename in sorted(existing_posts.items(), key=lambda x: int(x[0])):
        if count >= 100:  # הגבלה ל-100 פוסטים לביצועים
            break
            
        # קריאת תוכן הפוסט
        try:
            post_content = (posts_dir / filename).read_text(encoding='utf-8')
            
            # חילוץ כותרת
            title_match = re.search(r'<h1[^>]*>(.*?)</h1>', post_content, re.DOTALL)
            title = title_match.group(1).strip() if title_match else f"פוסט {post_id}"
            
            # חילוץ תאריך
            date_match = re.search(r'📅 (\d{4}-\d{2}-\d{2})', post_content)
            date = date_match.group(1) if date_match else "01/01/2025"
            
            # חילוץ תוכן
            content_match = re.search(r'<div class="content">.*?<p>(.*?)</p>', post_content, re.DOTALL)
            post_text = content_match.group(1).strip() if content_match else "תוכן הפוסט..."
            
            # קיצור התוכן
            if len(post_text) > 150:
                post_text = post_text[:150] + "..."
            
            # בדיקה אם יש מדיה
            has_video = "video" in post_content.lower()
            has_image = "img" in post_content.lower()
            
            if has_video:
                media_icon = "🎥"
            elif has_image:
                media_icon = "📷"
            else:
                media_icon = "📄"
            
            # יצירת HTML לפוסט
            post_html = f'''
        <div class="post-card">
            <div class="post-header">
                <h3><a href="posts/{filename}">{title}</a></h3>
            </div>
            <div class="post-meta">
                <span class="date">📅 {date}</span>
                <span class="category">🏷️ כללי</span>
                <span class="media">{media_icon}</span>
            </div>
            <div class="post-content">
                <p>{post_text}</p>
            </div>
            <div class="post-footer">
                <a href="posts/{filename}" class="read-more">קרא עוד →</a>
            </div>
        </div>'''
            
            posts_html.append(post_html)
            count += 1
            
        except Exception as e:
            print(f"⚠️ שגיאה בעיבוד פוסט {post_id}: {e}")
            continue
    
    # החלפת התוכן בדף האינדקס
    start_marker = '<div class="posts-grid">'
    end_marker = '    </div>\n\n    <script>'
    
    start_pos = content.find(start_marker)
    end_pos = content.find(end_marker, start_pos)
    
    if start_pos != -1 and end_pos != -1:
        before = content[:start_pos + len(start_marker)]
        after = content[end_pos:]
        
        new_posts_section = '\n' + '\n'.join(posts_html) + '\n    </div>'
        new_content = before + new_posts_section + after
        
        # עדכון הסטטיסטיקות
        new_content = re.sub(r'<div class="stat-value">\d+</div>\s*<div class="stat-label">פוסטים מוצגים</div>',
                           f'<div class="stat-value">{count}</div>\n        <div class="stat-label">פוסטים מוצגים</div>',
                           new_content)
        new_content = re.sub(r'<div class="stat-value">\d+</div>\s*<div class="stat-label">פוסטים עם מדיה</div>',
                           f'<div class="stat-value">{count}</div>\n        <div class="stat-label">פוסטים עם מדיה</div>',
                           new_content)
        
        index_file.write_text(new_content, encoding='utf-8')
        print(f"✅ עודכן דף האינדקס עם {count} פוסטים!")
    else:
        print("❌ לא נמצא הקטע הנכון בדף האינדקס")

if __name__ == "__main__":
    fix_index_links_final()
