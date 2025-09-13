#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
יצירת דף עם כל הפוסטים
"""

import re
from pathlib import Path

def create_all_posts_page():
    """יצירת דף עם כל הפוסטים"""
    print("🔧 יוצר דף עם כל הפוסטים...")
    
    # קריאת דף האינדקס הקיים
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
    
    # בניית רשימת פוסטים עם כל הפוסטים
    posts_html = []
    count = 0
    
    for post_id, filename in sorted(existing_posts.items(), key=lambda x: int(x[0])):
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
            if len(post_text) > 100:
                post_text = post_text[:100] + "..."
            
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
            
            if count % 500 == 0:
                print(f"  ✅ עובד על פוסט {count}...")
            
        except Exception as e:
            print(f"⚠️ שגיאה בעיבוד פוסט {post_id}: {e}")
            continue
    
    # יצירת דף חדש עם כל הפוסטים
    all_posts_content = f"""<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>כל הפוסטים - בלוג לימור שקד</title>
    <link rel="stylesheet" href="style.css">
    <style>
        .posts-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
            gap: 20px;
            padding: 20px;
        }}
        .post-card {{
            background: white;
            border-radius: 8px;
            padding: 20px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            transition: transform 0.2s;
        }}
        .post-card:hover {{
            transform: translateY(-2px);
        }}
        .post-header h3 {{
            margin: 0 0 10px 0;
            color: #333;
        }}
        .post-header a {{
            text-decoration: none;
            color: inherit;
        }}
        .post-meta {{
            display: flex;
            gap: 15px;
            margin-bottom: 10px;
            font-size: 0.9em;
            color: #666;
        }}
        .post-content p {{
            margin: 0;
            line-height: 1.5;
        }}
        .post-footer {{
            margin-top: 15px;
        }}
        .read-more {{
            color: #007bff;
            text-decoration: none;
            font-weight: bold;
        }}
        .read-more:hover {{
            text-decoration: underline;
        }}
        .back-link {{
            display: block;
            margin: 20px;
            padding: 10px 20px;
            background: #007bff;
            color: white;
            text-decoration: none;
            border-radius: 5px;
            text-align: center;
        }}
        .stats {{
            background: #f8f9fa;
            padding: 20px;
            margin: 20px;
            border-radius: 8px;
            text-align: center;
        }}
    </style>
</head>
<body>
    <div class="stats">
        <h1>כל הפוסטים - {count} פוסטים</h1>
        <p>כל הפוסטים זמינים בבלוג של לימור שקד</p>
        <a href="index.html" class="back-link">← חזרה לדף הראשי</a>
    </div>
    
    <div class="posts-grid">
{''.join(posts_html)}
    </div>
    
    <div class="stats">
        <a href="index.html" class="back-link">← חזרה לדף הראשי</a>
    </div>
</body>
</html>"""
    
    # שמירת הדף החדש
    all_posts_file = Path("blog/all_posts.html")
    all_posts_file.write_text(all_posts_content, encoding='utf-8')
    print(f"✅ נוצר דף עם כל {count} הפוסטים: blog/all_posts.html")

if __name__ == "__main__":
    create_all_posts_page()

