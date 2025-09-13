#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
עדכון דף הבלוג הראשי עם הפוסטים החדשים שנוצרו
"""

import os
import sqlite3
import glob
from datetime import datetime

def update_blog_index():
    """עדכון דף הבלוג הראשי עם הפוסטים החדשים"""
    print("🔧 עדכון דף הבלוג הראשי עם הפוסטים החדשים")
    print("=" * 60)
    
    # חיבור למסד נתונים
    db_path = "dist/blog/posts.db"
    if not os.path.exists(db_path):
        print(f"❌ מסד נתונים לא נמצא: {db_path}")
        return
    
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # קבלת כל הפוסטים עם מדיה
    cursor.execute("""
        SELECT post_id, title, content, media_files, timestamp, published_on_site, tags, category, year, month, day
        FROM posts 
        WHERE media_files IS NOT NULL 
        AND media_files != '[]' 
        AND media_files != 'null'
        ORDER BY timestamp DESC
        LIMIT 200
    """)
    
    posts = cursor.fetchall()
    print(f"📊 נמצאו {len(posts)} פוסטים עם מדיה")
    
    # יצירת HTML של דף הבלוג
    blog_html = create_blog_index_html(posts)
    
    # שמירת דף הבלוג
    blog_file = "blog/index.html"
    with open(blog_file, 'w', encoding='utf-8') as f:
        f.write(blog_html)
    
    print(f"✅ דף הבלוג עודכן עם {len(posts)} פוסטים")
    
    conn.close()
    return len(posts)

def create_blog_index_html(posts):
    """יוצר HTML של דף הבלוג הראשי"""
    
    # יצירת HTML של פוסטים
    posts_html = ""
    for i, (post_id, title, content, media_files_json, timestamp, published_on_site, tags, category, year, month, day) in enumerate(posts):
        # המרת תאריך
        post_date = datetime.fromtimestamp(timestamp)
        date_str = post_date.strftime("%d/%m/%Y")
        
        # בדיקת קובץ HTML
        html_file = f"posts/fb_{post_id}.html"
        if not os.path.exists(f"blog/{html_file}"):
            html_file = f"posts/fb_fb_{post_id}.html"
        
        # בדיקת מדיה
        has_media = "📷" if media_files_json and media_files_json != '[]' else "📝"
        
        # קיצור תוכן
        short_content = content[:150] + "..." if len(content) > 150 else content
        
        posts_html += f'''
        <div class="post-card">
            <div class="post-header">
                <h3><a href="{html_file}">{title}</a></h3>
                <div class="post-meta">
                    <span class="date">📅 {date_str}</span>
                    <span class="category">🏷️ {category if category else 'כללי'}</span>
                    <span class="media-type">{has_media}</span>
                </div>
            </div>
            <div class="post-content">
                <p>{short_content}</p>
            </div>
            <div class="post-footer">
                <a href="{html_file}" class="read-more">קרא עוד →</a>
            </div>
        </div>'''
    
    # HTML מלא
    html_content = f"""<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>בלוג לימור שקד - קוסמטיקה מתקדמת</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 0;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }}
        
        /* תפריט ניווט */
        .navbar {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 15px 0;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            position: sticky;
            top: 0;
            z-index: 1000;
        }}
        .nav-container {{
            max-width: 1200px;
            margin: 0 auto;
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 0 20px;
        }}
        .nav-logo a {{
            color: white;
            text-decoration: none;
            font-size: 24px;
            font-weight: bold;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }}
        .nav-menu {{
            display: flex;
            gap: 20px;
        }}
        .nav-link {{
            color: white;
            text-decoration: none;
            padding: 8px 16px;
            border-radius: 20px;
            transition: all 0.3s ease;
            font-weight: 500;
        }}
        .nav-link:hover {{
            background: rgba(255,255,255,0.2);
            transform: translateY(-2px);
        }}
        .nav-search {{
            display: flex;
            gap: 10px;
        }}
        .nav-search input {{
            padding: 8px 12px;
            border: none;
            border-radius: 20px;
            outline: none;
            width: 200px;
        }}
        .nav-search button {{
            background: #ff6b6b;
            color: white;
            border: none;
            padding: 8px 12px;
            border-radius: 20px;
            cursor: pointer;
            transition: all 0.3s ease;
        }}
        .nav-search button:hover {{
            background: #ee5a24;
            transform: scale(1.05);
        }}
        
        /* תוכן ראשי */
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 40px 20px;
        }}
        
        .header {{
            text-align: center;
            margin-bottom: 50px;
            color: white;
        }}
        .header h1 {{
            font-size: 48px;
            margin: 0 0 20px 0;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }}
        .header p {{
            font-size: 20px;
            margin: 0;
            opacity: 0.9;
        }}
        
        /* גריד פוסטים */
        .posts-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(350px, 1fr));
            gap: 30px;
            margin-bottom: 50px;
        }}
        
        .post-card {{
            background: white;
            border-radius: 15px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            overflow: hidden;
            transition: all 0.3s ease;
        }}
        .post-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 20px 40px rgba(0,0,0,0.3);
        }}
        
        .post-header {{
            padding: 25px;
            border-bottom: 1px solid #eee;
        }}
        .post-header h3 {{
            margin: 0 0 15px 0;
            font-size: 20px;
            line-height: 1.4;
        }}
        .post-header h3 a {{
            color: #333;
            text-decoration: none;
            transition: color 0.3s ease;
        }}
        .post-header h3 a:hover {{
            color: #667eea;
        }}
        
        .post-meta {{
            display: flex;
            gap: 15px;
            font-size: 14px;
            color: #666;
        }}
        .post-meta span {{
            display: flex;
            align-items: center;
            gap: 5px;
        }}
        
        .post-content {{
            padding: 25px;
        }}
        .post-content p {{
            margin: 0;
            line-height: 1.6;
            color: #555;
        }}
        
        .post-footer {{
            padding: 20px 25px;
            background: #f8f9fa;
            border-top: 1px solid #eee;
        }}
        .read-more {{
            color: #667eea;
            text-decoration: none;
            font-weight: 600;
            transition: color 0.3s ease;
        }}
        .read-more:hover {{
            color: #764ba2;
        }}
        
        /* סטטיסטיקות */
        .stats {{
            background: white;
            border-radius: 15px;
            padding: 30px;
            margin-bottom: 30px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
            text-align: center;
        }}
        .stats h2 {{
            margin: 0 0 20px 0;
            color: #333;
        }}
        .stats-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
        }}
        .stat-item {{
            padding: 20px;
            background: linear-gradient(135deg, #667eea, #764ba2);
            color: white;
            border-radius: 10px;
        }}
        .stat-number {{
            font-size: 36px;
            font-weight: bold;
            margin-bottom: 10px;
        }}
        .stat-label {{
            font-size: 16px;
            opacity: 0.9;
        }}
        
        /* רספונסיבי */
        @media (max-width: 768px) {{
            .nav-container {{
                flex-direction: column;
                gap: 15px;
            }}
            .nav-menu {{
                flex-wrap: wrap;
                justify-content: center;
            }}
            .nav-search input {{
                width: 150px;
            }}
            .header h1 {{
                font-size: 36px;
            }}
            .posts-grid {{
                grid-template-columns: 1fr;
            }}
        }}
    </style>
</head>
<body>
    <!-- תפריט ניווט -->
    <nav class="navbar">
        <div class="nav-container">
            <div class="nav-logo">
                <a href="../he/index.html">לימור שקד</a>
            </div>
            <div class="nav-menu">
                <a href="../he/index.html" class="nav-link">🏠 בית</a>
                <a href="index.html" class="nav-link">📝 בלוג</a>
                <a href="win_management.html" class="nav-link">⚙️ ניהול WIN</a>
                <a href="../he/products.html" class="nav-link">🛍️ מוצרים</a>
                <a href="../he/contact.html" class="nav-link">📞 צור קשר</a>
            </div>
            <div class="nav-search">
                <input type="text" placeholder="חיפוש בפוסטים..." id="searchInput">
                <button onclick="searchPosts()">🔍</button>
            </div>
        </div>
    </nav>

    <div class="container">
        <div class="header">
            <h1>📝 בלוג לימור שקד</h1>
            <p>קוסמטיקה מתקדמת - טיפים, המלצות ומידע מקצועי</p>
        </div>
        
        <div class="stats">
            <h2>📊 סטטיסטיקות הבלוג</h2>
            <div class="stats-grid">
                <div class="stat-item">
                    <div class="stat-number">{len(posts)}</div>
                    <div class="stat-label">פוסטים עם מדיה</div>
                </div>
                <div class="stat-item">
                    <div class="stat-number">200</div>
                    <div class="stat-label">פוסטים מוצגים</div>
                </div>
                <div class="stat-item">
                    <div class="stat-number">100%</div>
                    <div class="stat-label">עם תפריט ניווט</div>
                </div>
                <div class="stat-item">
                    <div class="stat-number">✅</div>
                    <div class="stat-label">עדכני ומעודכן</div>
                </div>
            </div>
        </div>
        
        <div class="posts-grid">
            {posts_html}
        </div>
    </div>

    <script>
        function searchPosts() {{
            const searchTerm = document.getElementById('searchInput').value;
            if (searchTerm.trim()) {{
                // חיפוש פשוט - ניתן לשפר
                const cards = document.querySelectorAll('.post-card');
                cards.forEach(card => {{
                    const text = card.textContent.toLowerCase();
                    const search = searchTerm.toLowerCase();
                    if (text.includes(search)) {{
                        card.style.display = 'block';
                    }} else {{
                        card.style.display = 'none';
                    }}
                }});
            }} else {{
                // הצגת כל הפוסטים
                const cards = document.querySelectorAll('.post-card');
                cards.forEach(card => {{
                    card.style.display = 'block';
                }});
            }}
        }}
        
        document.getElementById('searchInput').addEventListener('keypress', function(e) {{
            if (e.key === 'Enter') {{
                searchPosts();
            }}
        }});
    </script>
</body>
</html>"""
    
    return html_content

if __name__ == "__main__":
    updated = update_blog_index()
    print(f"\n🎉 דף הבלוג עודכן עם {updated} פוסטים!")

