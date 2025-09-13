#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sqlite3
import json
import shutil
from pathlib import Path
from datetime import datetime
import hashlib

def create_complete_blog_system():
    """יוצר מערכת בלוג מלאה עם מדיה, ניווט וניהול פוסטים"""
    
    print("📝 יצירת מערכת בלוג מלאה...")
    
    # מחבר לבסיס הנתונים
    conn = sqlite3.connect('dist/blog/posts.db')
    cursor = conn.cursor()
    
    # יוצר טבלת ניהול פוסטים שהועלו לאתר WIN
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS win_posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            post_id TEXT UNIQUE,
            win_url TEXT,
            uploaded_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            status TEXT DEFAULT 'uploaded',
            notes TEXT
        )
    """)
    
    # מביא את כל הפוסטים עם תוכן
    cursor.execute("""
        SELECT post_id, timestamp, title, content, media_files, published_on_site, tags, category, year, month, day
        FROM posts 
        WHERE content IS NOT NULL 
        AND content != '' 
        AND content != 'None'
        AND LENGTH(content) > 50
        ORDER BY timestamp DESC
    """)
    
    all_posts = cursor.fetchall()
    
    # יוצר hash של תוכן לכל פוסט
    content_hashes = {}
    unique_posts = []
    
    for post_data in all_posts:
        post_id, timestamp, title, content, media_files_json, published_on_site, tags, category, year, month, day = post_data
        
        # יוצר hash של התוכן
        content_hash = hashlib.md5(content.encode('utf-8')).hexdigest()
        
        # בודק אם התוכן כבר קיים
        if content_hash not in content_hashes:
            content_hashes[content_hash] = post_data
            unique_posts.append(post_data)
        else:
            # אם התוכן כבר קיים, בודק איזה פוסט יותר חדש
            existing_post = content_hashes[content_hash]
            if timestamp > existing_post[1]:  # timestamp הוא באינדקס 1
                content_hashes[content_hash] = post_data
                # מחליף את הפוסט הקיים ברשימה
                for i, existing_unique in enumerate(unique_posts):
                    if existing_unique[0] == existing_post[0]:  # post_id
                        unique_posts[i] = post_data
                        break
    
    conn.close()
    
    print(f"נמצאו {len(unique_posts)} פוסטים ייחודיים לפי תוכן")
    
    # יוצר תיקיות
    posts_dir = Path("dist/blog/posts")
    posts_dir.mkdir(exist_ok=True)
    
    media_dir = Path("dist/blog/media")
    media_dir.mkdir(exist_ok=True)
    
    created_count = 0
    
    for i, post_data in enumerate(unique_posts, 1):
        post_id, timestamp, title, content, media_files_json, published_on_site, tags, category, year, month, day = post_data
        
        if i % 100 == 0:
            print(f"מעבד פוסט {i}/{len(unique_posts)}: {post_id}")
        
        # יוצר דף HTML לפוסט
        create_individual_post_page(post_id, timestamp, title, content, media_files_json, published_on_site, tags, category, year, month, day)
        
        # מעתיק קבצי מדיה
        if media_files_json and media_files_json != 'null':
            try:
                media_files = json.loads(media_files_json)
                copy_media_files(post_id, media_files)
            except:
                pass
        
        created_count += 1
    
    print(f"✅ נוצרו {created_count} דפי פוסטים ייחודיים!")
    
    # יוצר דף בלוג ראשי עם ניווט
    create_blog_index_with_navigation(unique_posts)
    
    # יוצר דף ניהול פוסטים
    create_win_management_page()
    
    return created_count

def create_individual_post_page(post_id, timestamp, title, content, media_files_json, published_on_site, tags, category, year, month, day):
    """יוצר דף HTML בודד לפוסט עם מדיה"""
    
    # ממיר תאריך
    try:
        dt = datetime.fromtimestamp(timestamp)
        date_str = dt.strftime("%d/%m/%Y %H:%M")
    except:
        date_str = f"{day}/{month}/{year}"
    
    # מעבד מדיה
    media_html = ""
    if media_files_json and media_files_json != 'null':
        try:
            media_files = json.loads(media_files_json)
            media_html = process_media_files(post_id, media_files)
        except:
            pass
    
    # יוצר HTML
    html_content = f"""<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title or 'פוסט מפייסבוק'}</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }}
        .container {{
            max-width: 800px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
            overflow: hidden;
        }}
        .header {{
            background: linear-gradient(135deg, #ff6b6b, #ee5a24);
            color: white;
            padding: 20px;
            text-align: center;
        }}
        .header h1 {{
            margin: 0;
            font-size: 24px;
        }}
        .meta {{
            background: #f8f9fa;
            padding: 15px 20px;
            border-bottom: 1px solid #dee2e6;
        }}
        .meta span {{
            margin-left: 15px;
            color: #6c757d;
        }}
        .content {{
            padding: 30px;
            line-height: 1.8;
            font-size: 16px;
        }}
        .media {{
            margin: 20px 0;
        }}
        .media img {{
            max-width: 100%;
            height: auto;
            border-radius: 10px;
            margin: 10px 0;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        }}
        .media video {{
            max-width: 100%;
            height: auto;
            border-radius: 10px;
            margin: 10px 0;
            box-shadow: 0 4px 8px rgba(0,0,0,0.1);
        }}
        .win-management {{
            background: #e8f5e8;
            padding: 15px;
            margin: 20px 0;
            border-radius: 10px;
            border: 1px solid #4caf50;
        }}
        .win-management h3 {{
            margin: 0 0 10px 0;
            color: #2e7d32;
        }}
        .win-management button {{
            background: #4caf50;
            color: white;
            border: none;
            padding: 8px 16px;
            border-radius: 5px;
            cursor: pointer;
            margin: 5px;
        }}
        .win-management button:hover {{
            background: #45a049;
        }}
        .navigation {{
            background: #f8f9fa;
            padding: 20px;
            text-align: center;
            border-top: 1px solid #dee2e6;
        }}
        .navigation a {{
            color: #007bff;
            text-decoration: none;
            margin: 0 10px;
            padding: 8px 16px;
            border-radius: 5px;
            background: white;
            border: 1px solid #dee2e6;
        }}
        .navigation a:hover {{
            background: #007bff;
            color: white;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>{title or 'פוסט מפייסבוק'}</h1>
        </div>
        
        <div class="meta">
            <span>📅 {date_str}</span>
            <span>🏷️ {tags or 'ללא תגיות'}</span>
            <span>📂 {category or 'ללא קטגוריה'}</span>
            <span>🆔 {post_id}</span>
        </div>
        
        <div class="content">
            {content}
            
            {media_html}
        </div>
        
        <div class="win-management">
            <h3>🌐 ניהול העלאה לאתר WIN</h3>
            <button onclick="markAsUploaded('{post_id}')">✅ סומן כעלה לאתר WIN</button>
            <button onclick="addWinUrl('{post_id}')">🔗 הוסף קישור לאתר WIN</button>
            <button onclick="viewWinStatus('{post_id}')">📊 צפה בסטטוס</button>
        </div>
        
        <div class="navigation">
            <a href="../index.html">🏠 חזרה לבלוג</a>
            <a href="../win-management.html">🌐 ניהול אתר WIN</a>
            <a href="../../he/index.html">🏠 לאתר הראשי</a>
        </div>
    </div>
    
    <script>
        function markAsUploaded(postId) {{
            fetch('../api/mark-uploaded', {{
                method: 'POST',
                headers: {{'Content-Type': 'application/json'}},
                body: JSON.stringify({{post_id: postId}})
            }})
            .then(response => response.json())
            .then(data => {{
                alert('פוסט סומן כעלה לאתר WIN!');
            }});
        }}
        
        function addWinUrl(postId) {{
            const url = prompt('הכנס קישור לאתר WIN:');
            if (url) {{
                fetch('../api/add-win-url', {{
                    method: 'POST',
                    headers: {{'Content-Type': 'application/json'}},
                    body: JSON.stringify({{post_id: postId, win_url: url}})
                }})
                .then(response => response.json())
                .then(data => {{
                    alert('קישור נוסף בהצלחה!');
                }});
            }}
        }}
        
        function viewWinStatus(postId) {{
            fetch(`../api/win-status/${{postId}}`)
            .then(response => response.json())
            .then(data => {{
                alert(`סטטוס: ${{data.status}}\\nקישור: ${{data.win_url || 'לא נוסף'}}\\nתאריך: ${{data.uploaded_date || 'לא עודכן'}}`);
            }});
        }}
    </script>
</body>
</html>"""
    
    # שומר את הקובץ
    file_path = Path(f"dist/blog/posts/fb_{post_id}.html")
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(html_content)

def process_media_files(post_id, media_files):
    """מעבד קבצי מדיה ויוצר HTML"""
    if not media_files:
        return ""
    
    media_html = '<div class="media">'
    
    for media_file in media_files:
        if isinstance(media_file, dict) and 'uri' in media_file:
            file_path = media_file['uri']
            file_name = os.path.basename(file_path)
            
            # בודק סוג קובץ
            if file_name.lower().endswith(('.jpg', '.jpeg', '.png', '.gif', '.webp')):
                media_html += f'<img src="../media/{post_id}/{file_name}" alt="תמונה">'
            elif file_name.lower().endswith(('.mp4', '.avi', '.mov', '.wmv')):
                media_html += f'<video controls><source src="../media/{post_id}/{file_name}" type="video/mp4">הדפדפן שלך לא תומך בוידיאו</video>'
    
    media_html += '</div>'
    return media_html

def copy_media_files(post_id, media_files):
    """מעתיק קבצי מדיה לתיקייה המתאימה"""
    if not media_files:
        return
    
    # יוצר תיקיית מדיה לפוסט
    post_media_dir = Path(f"dist/blog/media/{post_id}")
    post_media_dir.mkdir(exist_ok=True)
    
    for media_file in media_files:
        if isinstance(media_file, dict) and 'uri' in media_file:
            source_path = media_file['uri']
            file_name = os.path.basename(source_path)
            dest_path = post_media_dir / file_name
            
            try:
                if os.path.exists(source_path):
                    shutil.copy2(source_path, dest_path)
            except Exception as e:
                print(f"❌ שגיאה בהעתקת {source_path}: {e}")

def create_blog_index_with_navigation(posts):
    """יוצר דף בלוג ראשי עם ניווט לפי שנה/חודש"""
    
    # מקבץ פוסטים לפי שנה וחודש
    posts_by_year = {}
    posts_by_month = {}
    
    for post_data in posts:
        post_id, timestamp, title, content, media_files_json, published_on_site, tags, category, year, month, day = post_data
        
        # מקבץ לפי שנה
        if year not in posts_by_year:
            posts_by_year[year] = []
        posts_by_year[year].append(post_data)
        
        # מקבץ לפי חודש
        month_key = f"{year}-{month:02d}"
        if month_key not in posts_by_month:
            posts_by_month[month_key] = []
        posts_by_month[month_key].append(post_data)
    
    # יוצר רשימת פוסטים
    posts_html = ""
    for post_data in posts:
        post_id, timestamp, title, content, media_files_json, published_on_site, tags, category, year, month, day = post_data
        
        # ממיר תאריך
        try:
            dt = datetime.fromtimestamp(timestamp)
            date_str = dt.strftime("%d/%m/%Y")
        except:
            date_str = f"{day}/{month}/{year}"
        
        # בודק אם יש מדיה
        has_media = "📷" if media_files_json and media_files_json != 'null' else ""
        
        posts_html += f"""
        <div class="post-item" data-year="{year}" data-month="{month:02d}">
            <h3><a href="posts/fb_{post_id}.html">{title or 'פוסט מפייסבוק'}</a></h3>
            <div class="post-meta">
                <span>📅 {date_str}</span>
                <span>🏷️ {tags or 'ללא תגיות'}</span>
                <span>📂 {category or 'ללא קטגוריה'}</span>
                {has_media}
            </div>
            <div class="post-preview">
                {content[:200]}{'...' if len(content) > 200 else ''}
            </div>
        </div>
        """
    
    # יוצר HTML מלא
    html_content = f"""<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>בלוג פייסבוק - לימור שקד</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
            overflow: hidden;
        }}
        .header {{
            background: linear-gradient(135deg, #ff6b6b, #ee5a24);
            color: white;
            padding: 30px;
            text-align: center;
        }}
        .header h1 {{
            margin: 0;
            font-size: 32px;
        }}
        .header p {{
            margin: 10px 0 0 0;
            font-size: 18px;
            opacity: 0.9;
        }}
        .stats {{
            background: #f8f9fa;
            padding: 20px;
            text-align: center;
            border-bottom: 1px solid #dee2e6;
        }}
        .stats span {{
            margin: 0 20px;
            font-size: 16px;
            color: #6c757d;
        }}
        .filters {{
            background: #e9ecef;
            padding: 20px;
            text-align: center;
            border-bottom: 1px solid #dee2e6;
        }}
        .filters button {{
            background: #007bff;
            color: white;
            border: none;
            padding: 8px 16px;
            margin: 5px;
            border-radius: 5px;
            cursor: pointer;
        }}
        .filters button:hover {{
            background: #0056b3;
        }}
        .filters button.active {{
            background: #28a745;
        }}
        .posts {{
            padding: 30px;
        }}
        .post-item {{
            background: #f8f9fa;
            margin: 20px 0;
            padding: 20px;
            border-radius: 10px;
            border-right: 4px solid #007bff;
        }}
        .post-item h3 {{
            margin: 0 0 10px 0;
            color: #333;
        }}
        .post-item h3 a {{
            color: #007bff;
            text-decoration: none;
        }}
        .post-item h3 a:hover {{
            text-decoration: underline;
        }}
        .post-meta {{
            margin: 10px 0;
            color: #6c757d;
        }}
        .post-meta span {{
            margin-left: 15px;
        }}
        .post-preview {{
            margin: 15px 0;
            line-height: 1.6;
        }}
        .navigation {{
            background: #f8f9fa;
            padding: 20px;
            text-align: center;
            border-top: 1px solid #dee2e6;
        }}
        .navigation a {{
            color: #007bff;
            text-decoration: none;
            margin: 0 10px;
            padding: 8px 16px;
            border-radius: 5px;
            background: white;
            border: 1px solid #dee2e6;
        }}
        .navigation a:hover {{
            background: #007bff;
            color: white;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>📱 בלוג פייסבוק - לימור שקד</h1>
            <p>כל הפוסטים מפייסבוק במקום אחד - ייחודיים לפי תוכן</p>
        </div>
        
        <div class="stats">
            <span>📊 {len(posts)} פוסטים ייחודיים</span>
            <span>📅 מעודכן: {datetime.now().strftime('%d/%m/%Y %H:%M')}</span>
        </div>
        
        <div class="filters">
            <button onclick="showAll()" class="active">כל הפוסטים</button>
            <button onclick="showYear(2024)">2024</button>
            <button onclick="showYear(2023)">2023</button>
            <button onclick="showYear(2022)">2022</button>
            <button onclick="showYear(2021)">2021</button>
            <button onclick="showYear(2020)">2020</button>
            <button onclick="showYear(2019)">2019</button>
            <button onclick="showYear(2018)">2018</button>
            <button onclick="showYear(2017)">2017</button>
            <button onclick="showYear(2016)">2016</button>
            <button onclick="showYear(2015)">2015</button>
        </div>
        
        <div class="posts" id="posts">
            {posts_html}
        </div>
        
        <div class="navigation">
            <a href="win-management.html">🌐 ניהול אתר WIN</a>
            <a href="../he/index.html">🏠 לאתר הראשי</a>
        </div>
    </div>
    
    <script>
        function showAll() {{
            document.querySelectorAll('.post-item').forEach(item => {{
                item.style.display = 'block';
            }});
            updateActiveButton(event.target);
        }}
        
        function showYear(year) {{
            document.querySelectorAll('.post-item').forEach(item => {{
                if (item.dataset.year == year) {{
                    item.style.display = 'block';
                }} else {{
                    item.style.display = 'none';
                }}
            }});
            updateActiveButton(event.target);
        }}
        
        function updateActiveButton(button) {{
            document.querySelectorAll('.filters button').forEach(btn => {{
                btn.classList.remove('active');
            }});
            button.classList.add('active');
        }}
    </script>
</body>
</html>"""
    
    # שומר את הקובץ
    with open("dist/blog/index.html", 'w', encoding='utf-8') as f:
        f.write(html_content)

def create_win_management_page():
    """יוצר דף ניהול פוסטים שהועלו לאתר WIN"""
    
    html_content = """<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ניהול אתר WIN - לימור שקד</title>
    <style>
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }
        .container {
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.3);
            overflow: hidden;
        }
        .header {
            background: linear-gradient(135deg, #4caf50, #2e7d32);
            color: white;
            padding: 30px;
            text-align: center;
        }
        .header h1 {
            margin: 0;
            font-size: 32px;
        }
        .stats {
            background: #f8f9fa;
            padding: 20px;
            text-align: center;
            border-bottom: 1px solid #dee2e6;
        }
        .management {
            padding: 30px;
        }
        .upload-form {
            background: #e8f5e8;
            padding: 20px;
            border-radius: 10px;
            margin: 20px 0;
        }
        .upload-form h3 {
            margin: 0 0 15px 0;
            color: #2e7d32;
        }
        .upload-form input, .upload-form textarea {
            width: 100%;
            padding: 10px;
            margin: 5px 0;
            border: 1px solid #ddd;
            border-radius: 5px;
        }
        .upload-form button {
            background: #4caf50;
            color: white;
            border: none;
            padding: 10px 20px;
            border-radius: 5px;
            cursor: pointer;
        }
        .upload-form button:hover {
            background: #45a049;
        }
        .posts-list {
            margin: 20px 0;
        }
        .post-item {
            background: #f8f9fa;
            margin: 10px 0;
            padding: 15px;
            border-radius: 10px;
            border-right: 4px solid #4caf50;
        }
        .post-item h4 {
            margin: 0 0 10px 0;
            color: #333;
        }
        .post-meta {
            color: #6c757d;
            font-size: 14px;
        }
        .navigation {
            background: #f8f9fa;
            padding: 20px;
            text-align: center;
            border-top: 1px solid #dee2e6;
        }
        .navigation a {
            color: #007bff;
            text-decoration: none;
            margin: 0 10px;
            padding: 8px 16px;
            border-radius: 5px;
            background: white;
            border: 1px solid #dee2e6;
        }
        .navigation a:hover {
            background: #007bff;
            color: white;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🌐 ניהול אתר WIN</h1>
            <p>נהל את הפוסטים שהועלו לאתר WIN שלך</p>
        </div>
        
        <div class="stats">
            <span>📊 פוסטים שהועלו: <span id="uploaded-count">0</span></span>
            <span>🔗 פוסטים עם קישור: <span id="linked-count">0</span></span>
        </div>
        
        <div class="management">
            <div class="upload-form">
                <h3>➕ הוסף פוסט חדש לאתר WIN</h3>
                <input type="text" id="post-id" placeholder="ID של הפוסט">
                <input type="url" id="win-url" placeholder="קישור לאתר WIN">
                <textarea id="notes" placeholder="הערות (אופציונלי)"></textarea>
                <button onclick="addWinPost()">הוסף פוסט</button>
            </div>
            
            <div class="posts-list" id="posts-list">
                <!-- רשימת הפוסטים תוצג כאן -->
            </div>
        </div>
        
        <div class="navigation">
            <a href="index.html">🏠 חזרה לבלוג</a>
            <a href="../he/index.html">🏠 לאתר הראשי</a>
        </div>
    </div>
    
    <script>
        // טוען את רשימת הפוסטים
        loadWinPosts();
        
        function loadWinPosts() {
            fetch('api/win-posts')
            .then(response => response.json())
            .then(data => {
                displayWinPosts(data);
                updateStats(data);
            });
        }
        
        function displayWinPosts(posts) {
            const container = document.getElementById('posts-list');
            container.innerHTML = '';
            
            posts.forEach(post => {
                const postDiv = document.createElement('div');
                postDiv.className = 'post-item';
                postDiv.innerHTML = `
                    <h4>פוסט ${post.post_id}</h4>
                    <div class="post-meta">
                        <span>🔗 קישור: ${post.win_url || 'לא נוסף'}</span>
                        <span>📅 תאריך: ${post.uploaded_date || 'לא עודכן'}</span>
                        <span>📝 הערות: ${post.notes || 'אין'}</span>
                    </div>
                    <button onclick="editWinPost('${post.post_id}')">ערוך</button>
                    <button onclick="deleteWinPost('${post.post_id}')">מחק</button>
                `;
                container.appendChild(postDiv);
            });
        }
        
        function updateStats(posts) {
            document.getElementById('uploaded-count').textContent = posts.length;
            document.getElementById('linked-count').textContent = posts.filter(p => p.win_url).length;
        }
        
        function addWinPost() {
            const postId = document.getElementById('post-id').value;
            const winUrl = document.getElementById('win-url').value;
            const notes = document.getElementById('notes').value;
            
            if (!postId) {
                alert('אנא הכנס ID של הפוסט');
                return;
            }
            
            fetch('api/add-win-post', {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({
                    post_id: postId,
                    win_url: winUrl,
                    notes: notes
                })
            })
            .then(response => response.json())
            .then(data => {
                alert('פוסט נוסף בהצלחה!');
                loadWinPosts();
                clearForm();
            });
        }
        
        function editWinPost(postId) {
            const winUrl = prompt('הכנס קישור חדש לאתר WIN:');
            if (winUrl !== null) {
                fetch('api/update-win-post', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({
                        post_id: postId,
                        win_url: winUrl
                    })
                })
                .then(response => response.json())
                .then(data => {
                    alert('פוסט עודכן בהצלחה!');
                    loadWinPosts();
                });
            }
        }
        
        function deleteWinPost(postId) {
            if (confirm('האם אתה בטוח שברצונך למחוק את הפוסט?')) {
                fetch('api/delete-win-post', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({post_id: postId})
                })
                .then(response => response.json())
                .then(data => {
                    alert('פוסט נמחק בהצלחה!');
                    loadWinPosts();
                });
            }
        }
        
        function clearForm() {
            document.getElementById('post-id').value = '';
            document.getElementById('win-url').value = '';
            document.getElementById('notes').value = '';
        }
    </script>
</body>
</html>"""
    
    # שומר את הקובץ
    with open("dist/blog/win-management.html", 'w', encoding='utf-8') as f:
        f.write(html_content)

def main():
    print("📝 יצירת מערכת בלוג מלאה")
    print("=" * 50)
    
    created_count = create_complete_blog_system()
    
    print(f"\n🎉 סיום יצירת המערכת!")
    print(f"📊 נוצרו {created_count} פוסטים ייחודיים")
    print("🌐 הבלוג זמין ב: http://localhost:8000/blog/index.html")
    print("🌐 ניהול WIN זמין ב: http://localhost:8000/blog/win-management.html")

if __name__ == "__main__":
    main()


