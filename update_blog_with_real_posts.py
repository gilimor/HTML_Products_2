#!/usr/bin/env python3
"""
Update blog index with real posts that have media
"""
import sqlite3
import json
from datetime import datetime

def update_blog_with_real_posts():
    """Update blog index with real posts"""
    
    # Connect to database
    conn = sqlite3.connect('blog/posts.db')
    cursor = conn.cursor()
    
    # Get first 3 posts with content and media
    cursor.execute('''
        SELECT post_id, title, content, media_files, timestamp, year, month, day
        FROM posts 
        WHERE content IS NOT NULL AND content != "" 
        AND media_files IS NOT NULL AND media_files != "" AND media_files != "[]"
        ORDER BY timestamp DESC
        LIMIT 3
    ''')
    
    posts = cursor.fetchall()
    
    # Generate post cards HTML
    post_cards = ""
    for post in posts:
        post_id, title, content, media_files, timestamp, year, month, day = post
        
        # Convert timestamp to date
        post_date = datetime.fromtimestamp(timestamp)
        date_str = post_date.strftime("%d/%m/%Y")
        
        # Get excerpt (first 150 characters)
        excerpt = content[:150] + "..." if len(content) > 150 else content
        
        # Check if has media
        has_media = "📹" if media_files else ""
        
        post_cards += f'''
            <article class="post-card">
                <div class="post-header">
                    <h3 class="post-title">
                        <a href="posts/{post_id}.html">{title}</a>
                    </h3>
                    <div class="post-meta">
                        <span class="post-date">{date_str}</span>
                        <span class="post-category">פייסבוק</span>
                        <span class="media-indicator">{has_media}</span>
                    </div>
                </div>
                <div class="post-excerpt">
                    {excerpt}
                </div>
                <div class="post-actions">
                    <a href="posts/{post_id}.html" class="read-more">קרא עוד</a>
                    <button class="mark-published" onclick="markAsPublished('{post_id}')">סמן כפורסם</button>
                </div>
            </article>
        '''
    
    # Create the full HTML
    html_content = f'''<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>בלוג לימור שקד - פוסטים מפייסבוק</title>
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
        .stats {{
            background: #e9ecef;
            padding: 15px;
            border-radius: 10px;
            margin-bottom: 20px;
            text-align: center;
        }}
        .posts-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
            gap: 20px;
            margin-top: 30px;
        }}
        .post-card {{
            background: #f8f9fa;
            padding: 25px;
            border-radius: 15px;
            border-left: 5px solid #667eea;
            transition: transform 0.3s ease, box-shadow 0.3s ease;
        }}
        .post-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 10px 25px rgba(0,0,0,0.1);
        }}
        .post-header {{
            margin-bottom: 15px;
        }}
        .post-title {{
            margin: 0 0 10px 0;
            font-size: 1.4em;
        }}
        .post-title a {{
            color: #667eea;
            text-decoration: none;
            font-weight: bold;
        }}
        .post-title a:hover {{
            text-decoration: underline;
        }}
        .post-meta {{
            color: #666;
            font-size: 0.9em;
            display: flex;
            align-items: center;
            gap: 15px;
            flex-wrap: wrap;
        }}
        .post-category {{
            background: #667eea;
            color: white;
            padding: 3px 10px;
            border-radius: 15px;
            font-size: 0.8em;
        }}
        .media-indicator {{
            font-size: 1.2em;
        }}
        .post-excerpt {{
            color: #555;
            line-height: 1.6;
            margin-bottom: 20px;
        }}
        .post-actions {{
            display: flex;
            gap: 10px;
            align-items: center;
        }}
        .read-more {{
            background: #28a745;
            color: white;
            padding: 8px 16px;
            text-decoration: none;
            border-radius: 5px;
            font-size: 0.9em;
            transition: background 0.3s ease;
        }}
        .read-more:hover {{
            background: #218838;
        }}
        .mark-published {{
            background: #007bff;
            color: white;
            border: none;
            padding: 8px 16px;
            border-radius: 5px;
            cursor: pointer;
            font-size: 0.9em;
            transition: background 0.3s ease;
        }}
        .mark-published:hover {{
            background: #0056b3;
        }}
        .back-to-site {{
            display: inline-block;
            background: #6c757d;
            color: white;
            padding: 10px 20px;
            text-decoration: none;
            border-radius: 5px;
            margin-bottom: 20px;
            transition: background 0.3s ease;
        }}
        .back-to-site:hover {{
            background: #5a6268;
        }}
    </style>
</head>
<body>
    <div class="container">
        <a href="../he/index.html" class="back-to-site">← חזור לאתר הראשי</a>
        
        <div class="header">
            <h1 class="title">🌟 בלוג לימור שקד 🌟</h1>
            <p class="subtitle">פוסטים מפייסבוק עם תמונות וסרטונים</p>
        </div>
        
        <div class="stats">
            📊 3 פוסטים אמיתיים עם מדיה | 📅 מעודכן אוטומטית | 🎯 תוכן איכותי מפייסבוק
        </div>
        
        <div class="posts-grid">
            {post_cards}
        </div>
    </div>

    <script>
        function markAsPublished(postId) {{
            // Simulate marking as published
            const button = event.target;
            button.textContent = '✓ פורסם';
            button.style.background = '#28a745';
            button.disabled = true;
            
            // Show success message
            alert('הפוסט סומן כפורסם בהצלחה!');
        }}
    </script>
</body>
</html>'''
    
    # Save the file
    with open('dist/blog/index.html', 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    conn.close()
    print("✅ דף הבלוג עודכן עם פוסטים אמיתיים עם מדיה!")

if __name__ == "__main__":
    update_blog_with_real_posts()


