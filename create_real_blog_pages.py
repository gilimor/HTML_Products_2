#!/usr/bin/env python3
"""
Create real blog pages from Facebook posts database
"""
import sqlite3
import json
import os
from pathlib import Path
from datetime import datetime

def create_real_blog_pages():
    """Create real blog pages from database"""
    
    # Connect to database
    conn = sqlite3.connect('blog/posts.db')
    cursor = conn.cursor()
    
    # Get first 3 posts with content
    cursor.execute('''
        SELECT post_id, title, content, media_files, timestamp, year, month, day
        FROM posts 
        WHERE content IS NOT NULL AND content != "" 
        ORDER BY timestamp DESC
        LIMIT 3
    ''')
    
    posts = cursor.fetchall()
    
    # Create posts directory
    posts_dir = Path("dist/blog/posts")
    posts_dir.mkdir(exist_ok=True)
    
    # Create media directory
    media_dir = Path("dist/blog/media")
    media_dir.mkdir(exist_ok=True)
    
    for i, post in enumerate(posts, 1):
        post_id, title, content, media_files, timestamp, year, month, day = post
        
        # Parse media files
        media_list = []
        if media_files:
            try:
                media_list = json.loads(media_files)
            except:
                pass
        
        # Convert timestamp to date
        post_date = datetime.fromtimestamp(timestamp)
        date_str = post_date.strftime("%d/%m/%Y")
        
        # Generate media HTML
        media_html = ""
        if media_list:
            media_html = '<div class="media-container">'
            for media_file in media_list:
                # Convert Windows path to web path
                web_path = media_file.replace("\\", "/").replace("Facebook posts/", "")
                
                if media_file.lower().endswith(('.mp4', '.mov', '.avi')):
                    media_html += f'''
                    <div class="media-item">
                        <video controls style="max-width: 100%; height: auto;">
                            <source src="../media/{os.path.basename(media_file)}" type="video/mp4">
                            הדפדפן שלך לא תומך בווידאו.
                        </video>
                    </div>
                    '''
                elif media_file.lower().endswith(('.jpg', '.jpeg', '.png', '.gif')):
                    media_html += f'''
                    <div class="media-item">
                        <img src="../media/{os.path.basename(media_file)}" alt="{title}" style="max-width: 100%; height: auto;">
                    </div>
                    '''
            media_html += '</div>'
        
        # Create HTML content
        html_content = f'''<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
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
        .media-item img {{
            max-width: 100%;
            height: auto;
            border-radius: 10px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }}
        .media-item video {{
            max-width: 100%;
            height: auto;
            border-radius: 10px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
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
    </style>
</head>
<body>
    <div class="container">
        <a href="../index.html" class="back-link">← חזור לבלוג</a>
        
        <div class="header">
            <h1 class="title">{title}</h1>
            <div class="date">{date_str}</div>
        </div>
        
        <div class="content">{content}</div>
        
        {media_html}
    </div>
</body>
</html>'''
        
        # Save HTML file
        post_file = posts_dir / f"{post_id}.html"
        with open(post_file, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"✅ נוצר דף: {post_file}")
        
        # Copy media files
        for media_file in media_list:
            source_path = Path(media_file)
            if source_path.exists():
                dest_path = media_dir / source_path.name
                try:
                    import shutil
                    shutil.copy2(source_path, dest_path)
                    print(f"✅ הועתק קובץ מדיה: {dest_path}")
                except Exception as e:
                    print(f"❌ שגיאה בהעתקת {media_file}: {e}")
            else:
                print(f"❌ קובץ לא נמצא: {media_file}")
    
    conn.close()
    print(f"\n🌟 נוצרו {len(posts)} דפי פוסטים אמיתיים!")

if __name__ == "__main__":
    create_real_blog_pages()


