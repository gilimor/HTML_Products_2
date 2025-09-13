#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
הוספת תפריט ניווט מקצועי לפוסטים החדשים שנוצרו
"""

import os
import glob
from datetime import datetime

def fix_new_posts_navigation():
    """הוספת תפריט ניווט לפוסטים החדשים"""
    print("🔧 הוספת תפריט ניווט לפוסטים החדשים")
    print("=" * 60)
    
    # חיפוש פוסטים שנוצרו היום
    today = datetime.now().strftime("%m/%d/%Y")
    posts_dir = "blog/posts"
    
    # רשימת קבצים שנוצרו היום
    new_posts = []
    for file_path in glob.glob(f"{posts_dir}/*.html"):
        if os.path.getmtime(file_path) > datetime.now().timestamp() - 86400:  # 24 שעות
            new_posts.append(file_path)
    
    print(f"📊 נמצאו {len(new_posts)} פוסטים שנוצרו היום")
    
    fixed_count = 0
    
    for i, post_file in enumerate(new_posts):
        print(f"\n--- פוסט {i+1}/{len(new_posts)}: {os.path.basename(post_file)} ---")
        
        try:
            # קריאת הקובץ
            with open(post_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # בדיקה אם כבר יש תפריט
            if 'class="navbar"' in content:
                print("⏭️ כבר יש תפריט - דולג")
                continue
            
            # יצירת תפריט ניווט
            navigation_html = create_navigation_html()
            
            # הוספת התפריט אחרי <body>
            if '<body>' in content:
                new_content = content.replace('<body>', f'<body>\n{navigation_html}')
            else:
                print("❌ לא נמצא תג body - דולג")
                continue
            
            # שמירת הקובץ המעודכן
            with open(post_file, 'w', encoding='utf-8') as f:
                f.write(new_content)
            
            print("✅ הוספתי תפריט ניווט")
            fixed_count += 1
            
        except Exception as e:
            print(f"❌ שגיאה: {e}")
    
    print(f"\n✅ תוקנו {fixed_count} פוסטים")
    return fixed_count

def create_navigation_html():
    """יוצר HTML של תפריט ניווט מקצועי"""
    return '''    <!-- תפריט ניווט מקצועי -->
    <nav class="navbar">
        <div class="nav-container">
            <div class="nav-logo">
                <a href="../../he/index.html">לימור שקד</a>
            </div>
            <div class="nav-menu">
                <a href="../../he/index.html" class="nav-link">🏠 בית</a>
                <a href="../index.html" class="nav-link">📝 בלוג</a>
                <a href="../win_management.html" class="nav-link">⚙️ ניהול WIN</a>
                <a href="../../he/products.html" class="nav-link">🛍️ מוצרים</a>
                <a href="../../he/contact.html" class="nav-link">📞 צור קשר</a>
            </div>
            <div class="nav-search">
                <input type="text" placeholder="חיפוש בפוסטים..." id="searchInput">
                <button onclick="searchPosts()">🔍</button>
            </div>
        </div>
    </nav>

    <style>
        .navbar {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 15px 0;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
            position: sticky;
            top: 0;
            z-index: 1000;
        }
        .nav-container {
            max-width: 1200px;
            margin: 0 auto;
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 0 20px;
        }
        .nav-logo a {
            color: white;
            text-decoration: none;
            font-size: 24px;
            font-weight: bold;
            text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
        }
        .nav-menu {
            display: flex;
            gap: 20px;
        }
        .nav-link {
            color: white;
            text-decoration: none;
            padding: 8px 16px;
            border-radius: 20px;
            transition: all 0.3s ease;
            font-weight: 500;
        }
        .nav-link:hover {
            background: rgba(255,255,255,0.2);
            transform: translateY(-2px);
        }
        .nav-search {
            display: flex;
            gap: 10px;
        }
        .nav-search input {
            padding: 8px 12px;
            border: none;
            border-radius: 20px;
            outline: none;
            width: 200px;
        }
        .nav-search button {
            background: #ff6b6b;
            color: white;
            border: none;
            padding: 8px 12px;
            border-radius: 20px;
            cursor: pointer;
            transition: all 0.3s ease;
        }
        .nav-search button:hover {
            background: #ee5a24;
            transform: scale(1.05);
        }
        @media (max-width: 768px) {
            .nav-container {
                flex-direction: column;
                gap: 15px;
            }
            .nav-menu {
                flex-wrap: wrap;
                justify-content: center;
            }
            .nav-search input {
                width: 150px;
            }
        }
    </style>

    <script>
        function searchPosts() {
            const searchTerm = document.getElementById('searchInput').value;
            if (searchTerm.trim()) {
                window.location.href = `../index.html?search=${encodeURIComponent(searchTerm)}`;
            }
        }
        document.getElementById('searchInput').addEventListener('keypress', function(e) {
            if (e.key === 'Enter') {
                searchPosts();
            }
        });
    </script>'''

if __name__ == "__main__":
    fixed = fix_new_posts_navigation()
    print(f"\n🎉 תוקנו {fixed} פוסטים עם תפריט ניווט!")

