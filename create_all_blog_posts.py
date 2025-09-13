#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sqlite3
import json
import os
import shutil
from pathlib import Path
from datetime import datetime

def get_all_posts_with_content():
    """מביא את כל הפוסטים עם תוכן"""
    conn = sqlite3.connect('dist/blog/posts.db')
    cursor = conn.cursor()
    
    cursor.execute("""
        SELECT post_id, title, content, media_files, published_on_site, tags, category, year, month, day, timestamp
        FROM posts 
        WHERE content IS NOT NULL 
        AND content != '' 
        AND content != 'None'
        AND LENGTH(content) > 50
        ORDER BY timestamp DESC
    """)
    
    posts = cursor.fetchall()
    conn.close()
    return posts

def create_individual_post_page(post_data):
    """יוצר דף פוסט בודד"""
    post_id, title, content, media_files_json, published_on_site, tags, category, year, month, day, timestamp = post_data
    
    # ממיר timestamp לתאריך
    try:
        dt = datetime.fromtimestamp(int(timestamp))
        date_str = dt.strftime("%d/%m/%Y")
    except:
        date_str = f"{day}/{month}/{year}" if day and month and year else "תאריך לא ידוע"
    
    # מפרסר קבצי מדיה
    media_files = []
    if media_files_json and media_files_json != 'null' and media_files_json != '[]':
        try:
            media_files = json.loads(media_files_json)
        except:
            media_files = []
    
    # יוצר HTML
    html_content = f"""<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title or 'פוסט ללא כותרת'}</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            margin: 0;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }}
        .container {{
            max-width: 800px;
            margin: 0 auto;
            background: white;
            padding: 30px;
            border-radius: 20px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
        }}
        .header {{
            text-align: center;
            margin-bottom: 30px;
            border-bottom: 3px solid #667eea;
            padding-bottom: 20px;
        }}
        .title {{
            color: #667eea;
            font-size: 2.2em;
            margin-bottom: 10px;
            font-weight: bold;
        }}
        .date {{
            color: #666;
            font-size: 1.1em;
            margin-bottom: 10px;
        }}
        .content {{
            font-size: 1.1em;
            line-height: 1.8;
            margin-bottom: 30px;
            white-space: pre-wrap;
        }}
        .media-container {{
            margin-top: 30px;
        }}
        .media-item {{
            margin-bottom: 20px;
            text-align: center;
        }}
        .back-link {{
            display: inline-block;
            background: #667eea;
            color: white;
            padding: 10px 20px;
            text-decoration: none;
            border-radius: 5px;
            margin-bottom: 20px;
            transition: background 0.3s ease;
        }}
        .back-link:hover {{
            background: #5a6fd8;
        }}
        img, video {{
            max-width: 100%;
            height: auto;
            border-radius: 10px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }}
        .post-meta {{
            background: #f8f9fa;
            padding: 15px;
            border-radius: 10px;
            margin-bottom: 20px;
            font-size: 0.9em;
            color: #666;
        }}
        .tags {{
            margin-top: 10px;
        }}
        .tag {{
            display: inline-block;
            background: #667eea;
            color: white;
            padding: 4px 8px;
            border-radius: 3px;
            font-size: 0.8em;
            margin: 2px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <a href="../index.html" class="back-link">← חזור לבלוג</a>
        
        <div class="header">
            <h1 class="title">{title or 'פוסט ללא כותרת'}</h1>
            <div class="date">📅 {date_str}</div>
        </div>
        
        <div class="post-meta">
            <strong>קטגוריה:</strong> {category or 'לא מוגדר'}<br>
            <strong>פורסם באתר:</strong> {'כן' if published_on_site else 'לא'}<br>
            {f'<div class="tags"><strong>תגיות:</strong> {tags}</div>' if tags else ''}
        </div>
        
        <div class="content">{content}</div>
        
        <div class="media-container">"""
    
    # מוסיף קבצי מדיה
    if media_files:
        for media_file in media_files:
            if media_file and os.path.exists(media_file):
                # מעתיק קובץ מדיה
                media_dir = f"dist/blog/media/{post_id}"
                os.makedirs(media_dir, exist_ok=True)
                
                filename = os.path.basename(media_file)
                dest_path = os.path.join(media_dir, filename)
                
                try:
                    shutil.copy2(media_file, dest_path)
                    
                    # מוסיף HTML למדיה
                    if filename.lower().endswith(('.mp4', '.avi', '.mov', '.wmv')):
                        html_content += f"""
                            <div class="media-item">
                                <video controls>
                                    <source src="../media/{post_id}/{filename}" type="video/mp4">
                                    הדפדפן שלך לא תומך בווידאו.
                                </video>
                            </div>"""
                    elif filename.lower().endswith(('.jpg', '.jpeg', '.png', '.gif', '.webp')):
                        html_content += f"""
                            <div class="media-item">
                                <img src="../media/{post_id}/{filename}" alt="תמונה">
                            </div>"""
                except Exception as e:
                    print(f"❌ שגיאה בהעתקת קובץ מדיה {media_file}: {e}")
    
    html_content += """
        </div>
    </div>
</body>
</html>"""
    
    return html_content

def create_blog_index(posts):
    """יוצר דף בלוג ראשי עם כל הפוסטים"""
    
    # יוצר HTML
    html_content = f"""<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>בלוג פייסבוק - לימור שקד</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            margin: 0;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            padding: 30px;
            border-radius: 20px;
            box-shadow: 0 20px 40px rgba(0,0,0,0.1);
        }}
        .header {{
            text-align: center;
            margin-bottom: 40px;
            border-bottom: 3px solid #667eea;
            padding-bottom: 20px;
        }}
        .title {{
            color: #667eea;
            font-size: 2.5em;
            margin-bottom: 10px;
            font-weight: bold;
        }}
        .subtitle {{
            color: #666;
            font-size: 1.2em;
        }}
        .back-link {{
            display: inline-block;
            background: #667eea;
            color: white;
            padding: 10px 20px;
            text-decoration: none;
            border-radius: 5px;
            margin-bottom: 20px;
            transition: background 0.3s ease;
        }}
        .back-link:hover {{
            background: #5a6fd8;
        }}
        .filters {{
            margin-bottom: 30px;
            text-align: center;
        }}
        .filter-btn {{
            display: inline-block;
            background: #f8f9fa;
            color: #667eea;
            padding: 8px 16px;
            margin: 5px;
            border: 2px solid #667eea;
            border-radius: 5px;
            text-decoration: none;
            transition: all 0.3s ease;
        }}
        .filter-btn:hover, .filter-btn.active {{
            background: #667eea;
            color: white;
        }}
        .posts-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 30px;
            margin-top: 30px;
        }}
        .post-card {{
            background: #f8f9fa;
            border-radius: 15px;
            padding: 25px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
            border: 2px solid transparent;
        }}
        .post-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 15px 30px rgba(0,0,0,0.15);
            border-color: #667eea;
        }}
        .post-title {{
            color: #667eea;
            font-size: 1.4em;
            margin-bottom: 15px;
            font-weight: bold;
            line-height: 1.3;
        }}
        .post-date {{
            color: #666;
            font-size: 0.9em;
            margin-bottom: 15px;
        }}
        .post-preview {{
            color: #555;
            line-height: 1.6;
            margin-bottom: 20px;
            display: -webkit-box;
            -webkit-line-clamp: 4;
            -webkit-box-orient: vertical;
            overflow: hidden;
        }}
        .post-link {{
            display: inline-block;
            background: #667eea;
            color: white;
            padding: 8px 16px;
            text-decoration: none;
            border-radius: 5px;
            font-size: 0.9em;
            transition: background 0.3s ease;
        }}
        .post-link:hover {{
            background: #5a6fd8;
        }}
        .media-indicator {{
            display: inline-block;
            background: #28a745;
            color: white;
            padding: 4px 8px;
            border-radius: 3px;
            font-size: 0.8em;
            margin-left: 10px;
        }}
        .stats {{
            text-align: center;
            margin-bottom: 30px;
            color: #666;
            font-size: 1.1em;
        }}
        .pagination {{
            text-align: center;
            margin-top: 40px;
        }}
        .page-btn {{
            display: inline-block;
            background: #667eea;
            color: white;
            padding: 10px 20px;
            margin: 5px;
            text-decoration: none;
            border-radius: 5px;
            transition: background 0.3s ease;
        }}
        .page-btn:hover {{
            background: #5a6fd8;
        }}
        .page-btn.disabled {{
            background: #ccc;
            cursor: not-allowed;
        }}
    </style>
</head>
<body>
    <div class="container">
        <a href="../he/index.html" class="back-link">← חזור לאתר הראשי</a>
        
        <div class="header">
            <h1 class="title">🌟 בלוג פייסבוק</h1>
            <p class="subtitle">כל הפוסטים מפייסבוק של לימור שקד</p>
        </div>
        
        <div class="stats">
            📊 {len(posts)} פוסטים זמינים
        </div>
        
        <div class="filters">
            <a href="#" class="filter-btn active" data-filter="all">הכל</a>
            <a href="#" class="filter-btn" data-filter="with-media">עם מדיה</a>
            <a href="#" class="filter-btn" data-filter="published">פורסם באתר</a>
        </div>
        
        <div class="posts-grid" id="posts-grid">"""
    
    # מוסיף פוסטים
    for post in posts:
        post_id, title, content, media_files_json, published_on_site, tags, category, year, month, day, timestamp = post
        
        # ממיר timestamp לתאריך
        try:
            dt = datetime.fromtimestamp(int(timestamp))
            date_str = dt.strftime("%d/%m/%Y")
        except:
            date_str = f"{day}/{month}/{year}" if day and month and year else "תאריך לא ידוע"
        
        # מפרסר קבצי מדיה
        has_media = False
        if media_files_json and media_files_json != 'null' and media_files_json != '[]':
            try:
                media_files = json.loads(media_files_json)
                has_media = len(media_files) > 0
            except:
                pass
        
        # יוצר תקציר
        preview = content[:200] + "..." if len(content) > 200 else content
        
        # מוסיף HTML לפוסט
        html_content += f"""
            <div class="post-card" data-media="{str(has_media).lower()}" data-published="{str(published_on_site).lower()}">
                <h3 class="post-title">{title or 'פוסט ללא כותרת'}</h3>
                <div class="post-date">📅 {date_str}</div>
                <div class="post-preview">{preview}</div>
                <a href="posts/fb_{post_id}.html" class="post-link">
                    קרא עוד
                    {f'<span class="media-indicator">📷</span>' if has_media else ''}
                </a>
            </div>"""
    
    html_content += """
        </div>
        
        <div class="pagination">
            <a href="#" class="page-btn disabled">← הקודם</a>
            <span>עמוד 1</span>
            <a href="#" class="page-btn disabled">הבא →</a>
        </div>
    </div>
    
    <script>
        // פילטרים
        document.querySelectorAll('.filter-btn').forEach(btn => {
            btn.addEventListener('click', (e) => {
                e.preventDefault();
                
                // הסר active מכל הכפתורים
                document.querySelectorAll('.filter-btn').forEach(b => b.classList.remove('active'));
                // הוסף active לכפתור הנוכחי
                btn.classList.add('active');
                
                const filter = btn.dataset.filter;
                const posts = document.querySelectorAll('.post-card');
                
                posts.forEach(post => {
                    if (filter === 'all') {
                        post.style.display = 'block';
                    } else if (filter === 'with-media') {
                        post.style.display = post.dataset.media === 'true' ? 'block' : 'none';
                    } else if (filter === 'published') {
                        post.style.display = post.dataset.published === 'true' ? 'block' : 'none';
                    }
                });
            });
        });
    </script>
</body>
</html>"""
    
    return html_content

def main():
    print("📝 יצירת דפי פוסטים לכל הפוסטים מפייסבוק...")
    
    # מביא את כל הפוסטים
    posts = get_all_posts_with_content()
    print(f"נמצאו {len(posts)} פוסטים עם תוכן")
    
    if not posts:
        print("❌ לא נמצאו פוסטים עם תוכן")
        return
    
    # יוצר דפי פוסטים
    created_count = 0
    for i, post in enumerate(posts):
        post_id = post[0]
        
        if i % 100 == 0:  # הדפסה כל 100 פוסטים
            print(f"מעבד פוסט {i+1}/{len(posts)}: {post_id}")
        
        html_content = create_individual_post_page(post)
        
        # שומר את הדף
        post_file = f"dist/blog/posts/fb_{post_id}.html"
        with open(post_file, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        created_count += 1
    
    # יוצר דף בלוג ראשי
    print("📝 יוצר דף בלוג ראשי...")
    blog_html = create_blog_index(posts)
    
    with open('dist/blog/index.html', 'w', encoding='utf-8') as f:
        f.write(blog_html)
    
    print(f"✅ נוצרו {created_count} דפי פוסטים!")
    print("✅ דף הבלוג הראשי עודכן!")
    print("🎉 סיום יצירת כל דפי הפוסטים!")
    print("🌐 הבלוג זמין ב: http://localhost:8000/blog/index.html")

if __name__ == "__main__":
    main()


