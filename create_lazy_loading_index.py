#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
יצירת דף אינדקס עם lazy loading
"""

import os
from pathlib import Path
import re
from datetime import datetime

def create_lazy_loading_index():
    """יצירת דף אינדקס עם lazy loading"""
    print("🔄 יוצר דף אינדקס עם lazy loading...")
    
    posts_dir = Path("blog/posts")
    all_posts = []
    
    # קריאת כל הפוסטים
    for html_file in posts_dir.glob("fb_*.html"):
        try:
            content = html_file.read_text(encoding='utf-8')
            
            # חילוץ כותרת
            title_match = re.search(r'<h1[^>]*>(.*?)</h1>', content, re.DOTALL)
            title = title_match.group(1).strip() if title_match else html_file.stem
            
            # חילוץ תאריך
            date_match = re.search(r'📅\s*(\d{4}-\d{2}-\d{2})', content)
            date = date_match.group(1) if date_match else "2025-01-01"
            
            # חילוץ קטגוריה
            category_match = re.search(r'🏷️\s*([^<]+)', content)
            category = category_match.group(1).strip() if category_match else "כללי"
            
            # חילוץ סוג מדיה
            media_type = "📄"
            if "🎥" in content:
                media_type = "🎥"
            elif "📷" in content:
                media_type = "📷"
            
            # חילוץ תקציר
            content_match = re.search(r'<p[^>]*>(.*?)</p>', content, re.DOTALL)
            if content_match:
                snippet = content_match.group(1).strip()
                # ניקוי HTML tags
                snippet = re.sub(r'<[^>]+>', '', snippet)
                snippet = snippet[:150] + "..." if len(snippet) > 150 else snippet
            else:
                snippet = "תוכן זמין..."
            
            all_posts.append({
                'filename': html_file.name,
                'title': title,
                'date': date,
                'category': category,
                'media_type': media_type,
                'snippet': snippet
            })
            
        except Exception as e:
            print(f"  ❌ שגיאה בעיבוד {html_file.name}: {e}")
    
    # מיון לפי תאריך (החדשים ראשונים)
    all_posts.sort(key=lambda x: x['date'], reverse=True)
    
    print(f"📊 נמצאו {len(all_posts)} פוסטים")
    
    # יצירת HTML עם lazy loading
    html_content = f"""<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>בלוג לימור שקד - קוסמטיקה מתקדמת</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: #333;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }}
        
        .header {{
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            border-radius: 20px;
            padding: 30px;
            margin-bottom: 30px;
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.1);
            text-align: center;
        }}
        
        .header h1 {{
            color: #2c3e50;
            font-size: 2.5em;
            margin-bottom: 10px;
            text-shadow: 2px 2px 4px rgba(0, 0, 0, 0.1);
        }}
        
        .header p {{
            color: #7f8c8d;
            font-size: 1.2em;
        }}
        
        .stats {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            margin: 20px 0;
        }}
        
        .stat-card {{
            background: rgba(255, 255, 255, 0.9);
            padding: 20px;
            border-radius: 15px;
            text-align: center;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
        }}
        
        .stat-number {{
            font-size: 2em;
            font-weight: bold;
            color: #e74c3c;
        }}
        
        .stat-label {{
            color: #7f8c8d;
            margin-top: 5px;
        }}
        
        .posts-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
            gap: 20px;
            margin-top: 30px;
        }}
        
        .post-card {{
            background: rgba(255, 255, 255, 0.95);
            border-radius: 15px;
            padding: 20px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
            transition: transform 0.3s ease, box-shadow 0.3s ease;
            cursor: pointer;
        }}
        
        .post-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 8px 25px rgba(0, 0, 0, 0.15);
        }}
        
        .post-card h3 {{
            color: #2c3e50;
            margin-bottom: 10px;
            font-size: 1.2em;
            line-height: 1.4;
        }}
        
        .post-meta {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 15px;
            font-size: 0.9em;
            color: #7f8c8d;
        }}
        
        .post-snippet {{
            color: #555;
            line-height: 1.5;
            margin-bottom: 15px;
        }}
        
        .read-more {{
            color: #3498db;
            text-decoration: none;
            font-weight: bold;
            transition: color 0.3s ease;
        }}
        
        .read-more:hover {{
            color: #2980b9;
        }}
        
        .loading {{
            text-align: center;
            padding: 40px;
            color: #7f8c8d;
            font-size: 1.2em;
        }}
        
        .load-more-btn {{
            background: linear-gradient(45deg, #3498db, #2980b9);
            color: white;
            border: none;
            padding: 15px 30px;
            border-radius: 25px;
            font-size: 1.1em;
            cursor: pointer;
            margin: 30px auto;
            display: block;
            transition: transform 0.3s ease;
        }}
        
        .load-more-btn:hover {{
            transform: scale(1.05);
        }}
        
        .load-more-btn:disabled {{
            background: #bdc3c7;
            cursor: not-allowed;
            transform: none;
        }}
        
        .navigation {{
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(10px);
            border-radius: 15px;
            padding: 20px;
            margin-bottom: 30px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
        }}
        
        .nav-links {{
            display: flex;
            justify-content: center;
            gap: 20px;
            flex-wrap: wrap;
        }}
        
        .nav-links a {{
            color: #2c3e50;
            text-decoration: none;
            padding: 10px 20px;
            border-radius: 25px;
            transition: all 0.3s ease;
            background: rgba(52, 152, 219, 0.1);
        }}
        
        .nav-links a:hover {{
            background: #3498db;
            color: white;
            transform: translateY(-2px);
        }}
        
        .search-box {{
            margin: 20px 0;
            text-align: center;
        }}
        
        .search-box input {{
            padding: 12px 20px;
            border: 2px solid #ddd;
            border-radius: 25px;
            width: 300px;
            font-size: 1em;
            transition: border-color 0.3s ease;
        }}
        
        .search-box input:focus {{
            outline: none;
            border-color: #3498db;
        }}
        
        .search-box button {{
            padding: 12px 25px;
            background: #3498db;
            color: white;
            border: none;
            border-radius: 25px;
            margin-right: 10px;
            cursor: pointer;
            font-size: 1em;
            transition: background 0.3s ease;
        }}
        
        .search-box button:hover {{
            background: #2980b9;
        }}
        
        @media (max-width: 768px) {{
            .posts-grid {{
                grid-template-columns: 1fr;
            }}
            
            .nav-links {{
                flex-direction: column;
                align-items: center;
            }}
            
            .search-box input {{
                width: 100%;
                max-width: 300px;
            }}
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="navigation">
            <div class="nav-links">
                <a href="../he/index.html">🏠 בית</a>
                <a href="index.html">📝 בלוג</a>
                <a href="win_management.html">⚙️ ניהול WIN</a>
                <a href="../he/products.html">🛍️ מוצרים</a>
                <a href="../he/contact.html">📞 צור קשר</a>
            </div>
            <div class="search-box">
                <input type="text" id="searchInput" placeholder="חיפוש בפוסטים...">
                <button onclick="searchPosts()">🔍</button>
            </div>
        </div>
        
        <div class="header">
            <h1>📝 בלוג לימור שקד</h1>
            <p>קוסמטיקה מתקדמת - טיפים, המלצות ומידע מקצועי</p>
            <a href="all_posts.html" style="color: #3498db; text-decoration: none; font-weight: bold; margin-top: 10px; display: inline-block;">📚 צפה בכל {len(all_posts)} הפוסטים</a>
        </div>
        
        <div class="stats">
            <div class="stat-card">
                <div class="stat-number">{len([p for p in all_posts if p['media_type'] in ['🎥', '📷']])}</div>
                <div class="stat-label">פוסטים עם מדיה</div>
            </div>
            <div class="stat-card">
                <div class="stat-number" id="displayedCount">0</div>
                <div class="stat-label">פוסטים מוצגים</div>
            </div>
            <div class="stat-card">
                <div class="stat-number">100%</div>
                <div class="stat-label">עם תפריט ניווט</div>
            </div>
            <div class="stat-card">
                <div class="stat-number">✅</div>
                <div class="stat-label">עדכני ומעודכן</div>
            </div>
        </div>
        
        <div class="posts-grid" id="postsGrid">
            <!-- הפוסטים יטענו כאן -->
        </div>
        
        <button class="load-more-btn" id="loadMoreBtn" onclick="loadMorePosts()">טען עוד פוסטים</button>
    </div>

    <script>
        const allPosts = {all_posts};
        let currentPage = 0;
        const postsPerPage = 100;
        let displayedPosts = 0;
        
        function createPostCard(post) {{
            return `
                <div class="post-card" onclick="window.location.href='posts/${{post.filename}}'">
                    <h3>${{post.title}}</h3>
                    <div class="post-meta">
                        <span>📅 ${{post.date}}</span>
                        <span>🏷️ ${{post.category}}</span>
                        <span>${{post.media_type}}</span>
                    </div>
                    <div class="post-snippet">${{post.snippet}}</div>
                    <a href="posts/${{post.filename}}" class="read-more">קרא עוד →</a>
                </div>
            `;
        }}
        
        function loadMorePosts() {{
            const postsGrid = document.getElementById('postsGrid');
            const loadMoreBtn = document.getElementById('loadMoreBtn');
            const displayedCount = document.getElementById('displayedCount');
            
            const startIndex = currentPage * postsPerPage;
            const endIndex = Math.min(startIndex + postsPerPage, allPosts.length);
            
            if (startIndex >= allPosts.length) {{
                loadMoreBtn.style.display = 'none';
                return;
            }}
            
            // הוספת loading indicator
            if (currentPage === 0) {{
                postsGrid.innerHTML = '<div class="loading">טוען פוסטים...</div>';
            }}
            
            setTimeout(() => {{
                let html = '';
                for (let i = startIndex; i < endIndex; i++) {{
                    html += createPostCard(allPosts[i]);
                    displayedPosts++;
                }}
                
                if (currentPage === 0) {{
                    postsGrid.innerHTML = html;
                }} else {{
                    postsGrid.innerHTML += html;
                }}
                
                displayedCount.textContent = displayedPosts;
                currentPage++;
                
                if (endIndex >= allPosts.length) {{
                    loadMoreBtn.style.display = 'none';
                }}
            }}, 500);
        }}
        
        function searchPosts() {{
            const searchTerm = document.getElementById('searchInput').value.toLowerCase();
            const postsGrid = document.getElementById('postsGrid');
            const loadMoreBtn = document.getElementById('loadMoreBtn');
            
            if (searchTerm === '') {{
                // איפוס לחיפוש ריק
                currentPage = 0;
                displayedPosts = 0;
                postsGrid.innerHTML = '';
                loadMoreBtn.style.display = 'block';
                loadMorePosts();
                return;
            }}
            
            const filteredPosts = allPosts.filter(post => 
                post.title.toLowerCase().includes(searchTerm) ||
                post.snippet.toLowerCase().includes(searchTerm) ||
                post.category.toLowerCase().includes(searchTerm)
            );
            
            let html = '';
            filteredPosts.forEach(post => {{
                html += createPostCard(post);
            }});
            
            postsGrid.innerHTML = html;
            loadMoreBtn.style.display = 'none';
            document.getElementById('displayedCount').textContent = filteredPosts.length;
        }}
        
        // טעינה ראשונית
        document.addEventListener('DOMContentLoaded', function() {{
            loadMorePosts();
        }});
        
        // חיפוש בזמן אמת
        document.getElementById('searchInput').addEventListener('input', function() {{
            clearTimeout(this.searchTimeout);
            this.searchTimeout = setTimeout(searchPosts, 300);
        }});
    </script>
</body>
</html>"""
    
    # שמירת הקובץ
    with open("blog/index.html", "w", encoding="utf-8") as f:
        f.write(html_content)
    
    print("✅ דף האינדקס עם lazy loading נוצר בהצלחה!")
    print(f"📊 {len(all_posts)} פוסטים זמינים")
    print("🔄 טעינה של 100 פוסטים בכל פעם")

if __name__ == "__main__":
    create_lazy_loading_index()
