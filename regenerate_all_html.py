import sqlite3
import os
import json
from datetime import datetime

def create_post_html(post):
    """Create HTML for a single post"""
    post_id = post[0]
    title = post[1]
    content = post[2]
    media_files = json.loads(post[3]) if post[3] else []
    timestamp = post[4]
    year = post[5]
    month = post[6]
    day = post[7]
    
    # Format date
    date_str = f"{day:02d}/{month:02d}/{year}"
    
    # Determine content type icon
    content_icon = "🎬" if media_files else "📝"
    
    # Create media HTML
    media_html = ""
    if media_files:
        for media_file in media_files:
            if media_file.lower().endswith(('.jpg', '.jpeg', '.png', '.gif', '.webp')):
                media_html += f'<img src="media/{post_id}/{media_file}" alt="תמונה" style="max-width: 100%; height: auto; margin: 10px 0; border-radius: 8px;">\n'
            elif media_file.lower().endswith(('.mp4', '.avi', '.mov', '.webm')):
                media_html += f'<video controls style="max-width: 100%; height: auto; margin: 10px 0; border-radius: 8px;"><source src="media/{post_id}/{media_file}" type="video/mp4">הדפדפן שלך לא תומך בנגן וידאו.</video>\n'
    
    # Truncate content for preview
    preview_content = content[:200] + "..." if len(content) > 200 else content
    
    html_content = f"""<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title} - בלוג לימור שקד</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            direction: rtl;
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
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 30px;
            text-align: center;
        }}
        .header h1 {{
            margin: 0;
            font-size: 2.5em;
            font-weight: 300;
        }}
        .post-content {{
            padding: 30px;
        }}
        .post-title {{
            color: #333;
            font-size: 2em;
            margin-bottom: 20px;
            line-height: 1.4;
        }}
        .post-date {{
            color: #666;
            font-size: 1.1em;
            margin-bottom: 20px;
            padding: 10px;
            background: #f8f9fa;
            border-radius: 8px;
            border-right: 4px solid #667eea;
        }}
        .post-text {{
            color: #444;
            line-height: 1.8;
            font-size: 1.1em;
            margin-bottom: 20px;
        }}
        .media-container {{
            margin: 20px 0;
        }}
        .navigation {{
            background: #f8f9fa;
            padding: 20px;
            text-align: center;
            border-top: 1px solid #eee;
        }}
        .nav-link {{
            display: inline-block;
            margin: 0 10px;
            padding: 12px 24px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            text-decoration: none;
            border-radius: 25px;
            transition: transform 0.3s ease;
            font-weight: 500;
        }}
        .nav-link:hover {{
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        }}
        .year-month-nav {{
            margin: 20px 0;
            padding: 15px;
            background: #e9ecef;
            border-radius: 8px;
        }}
        .year-month-nav h3 {{
            margin: 0 0 15px 0;
            color: #495057;
        }}
        .nav-controls {{
            display: flex;
            gap: 15px;
            align-items: center;
            flex-wrap: wrap;
            justify-content: center;
        }}
        .nav-control {{
            display: flex;
            flex-direction: column;
            align-items: center;
        }}
        .nav-control label {{
            font-weight: 500;
            margin-bottom: 5px;
            color: #495057;
        }}
        .nav-control select {{
            padding: 8px 12px;
            border: 2px solid #dee2e6;
            border-radius: 6px;
            background: white;
            font-size: 14px;
            min-width: 120px;
        }}
        .nav-control select:focus {{
            outline: none;
            border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🌟 בלוג לימור שקד</h1>
            <p>קוסמטיקה מתקדמת ועצות מקצועיות</p>
        </div>
        
        <div class="post-content">
            <h1 class="post-title">{content_icon} {title}</h1>
            <div class="post-date">📅 {date_str}</div>
            
            <div class="post-text">
                {content}
            </div>
            
            {f'<div class="media-container">{media_html}</div>' if media_html else ''}
        </div>
        
        <div class="year-month-nav">
            <h3>🔍 ניווט לפי שנה וחודש</h3>
            <div class="nav-controls">
                <div class="nav-control">
                    <label for="yearFilter">שנה:</label>
                    <select id="yearFilter">
                        <option value="">כל השנים</option>
                        <option value="2025" {'selected' if year == 2025 else ''}>2025</option>
                        <option value="2024" {'selected' if year == 2024 else ''}>2024</option>
                        <option value="2023" {'selected' if year == 2023 else ''}>2023</option>
                        <option value="2022" {'selected' if year == 2022 else ''}>2022</option>
                        <option value="2021" {'selected' if year == 2021 else ''}>2021</option>
                        <option value="2020" {'selected' if year == 2020 else ''}>2020</option>
                        <option value="2019" {'selected' if year == 2019 else ''}>2019</option>
                        <option value="2018" {'selected' if year == 2018 else ''}>2018</option>
                        <option value="2017" {'selected' if year == 2017 else ''}>2017</option>
                        <option value="2016" {'selected' if year == 2016 else ''}>2016</option>
                        <option value="2015" {'selected' if year == 2015 else ''}>2015</option>
                        <option value="2014" {'selected' if year == 2014 else ''}>2014</option>
                        <option value="2013" {'selected' if year == 2013 else ''}>2013</option>
                    </select>
                </div>
                <div class="nav-control">
                    <label for="monthFilter">חודש:</label>
                    <select id="monthFilter">
                        <option value="">כל החודשים</option>
                        <option value="1" {'selected' if month == 1 else ''}>ינואר</option>
                        <option value="2" {'selected' if month == 2 else ''}>פברואר</option>
                        <option value="3" {'selected' if month == 3 else ''}>מרץ</option>
                        <option value="4" {'selected' if month == 4 else ''}>אפריל</option>
                        <option value="5" {'selected' if month == 5 else ''}>מאי</option>
                        <option value="6" {'selected' if month == 6 else ''}>יוני</option>
                        <option value="7" {'selected' if month == 7 else ''}>יולי</option>
                        <option value="8" {'selected' if month == 8 else ''}>אוגוסט</option>
                        <option value="9" {'selected' if month == 9 else ''}>ספטמבר</option>
                        <option value="10" {'selected' if month == 10 else ''}>אוקטובר</option>
                        <option value="11" {'selected' if month == 11 else ''}>נובמבר</option>
                        <option value="12" {'selected' if month == 12 else ''}>דצמבר</option>
                    </select>
                </div>
                <div class="nav-control">
                    <label for="contentFilter">סוג תוכן:</label>
                    <select id="contentFilter">
                        <option value="">כל התוכן</option>
                        <option value="with-media" {'selected' if media_files else ''}>עם מדיה</option>
                        <option value="text-only" {'selected' if not media_files else ''}>טקסט בלבד</option>
                    </select>
                </div>
            </div>
        </div>
        
        <div class="navigation">
            <a href="index.html" class="nav-link">🏠 חזרה לבלוג</a>
            <a href="../he/index.html" class="nav-link">🌐 לאתר הראשי</a>
            <a href="win-management.html" class="nav-link">⚙️ ניהול WIN</a>
        </div>
    </div>
    
    <script>
        // Navigation functionality
        function navigateToFiltered() {{
            const year = document.getElementById('yearFilter').value;
            const month = document.getElementById('monthFilter').value;
            const content = document.getElementById('contentFilter').value;
            
            let url = 'index.html';
            const params = [];
            
            if (year) params.push('year=' + year);
            if (month) params.push('month=' + month);
            if (content) params.push('content=' + content);
            
            if (params.length > 0) {{
                url += '?' + params.join('&');
            }}
            
            window.location.href = url;
        }}
        
        // Add event listeners
        document.getElementById('yearFilter').addEventListener('change', navigateToFiltered);
        document.getElementById('monthFilter').addEventListener('change', navigateToFiltered);
        document.getElementById('contentFilter').addEventListener('change', navigateToFiltered);
    </script>
</body>
</html>"""
    
    return html_content

def main():
    print("🔄 יצירת מחדש של כל קבצי ה-HTML...")
    
    # Connect to database
    conn = sqlite3.connect('dist/blog/posts.db')
    cursor = conn.cursor()
    
    # Get all posts ordered by timestamp desc
    cursor.execute('''
        SELECT id, title, content, media_files, timestamp, year, month, day
        FROM posts 
        ORDER BY timestamp DESC
    ''')
    posts = cursor.fetchall()
    
    print(f"📊 נמצאו {len(posts)} פוסטים במסד הנתונים")
    
    # Create posts directory if it doesn't exist
    posts_dir = 'dist/blog/posts'
    os.makedirs(posts_dir, exist_ok=True)
    
    # Generate individual post HTML files
    for i, post in enumerate(posts):
        post_id = post[0]
        title = post[1]
        
        # Create filename
        filename = f"fb_{post_id}.html"
        filepath = os.path.join(posts_dir, filename)
        
        # Generate HTML
        html_content = create_post_html(post)
        
        # Write file
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        if (i + 1) % 100 == 0:
            print(f"✅ נוצר {i + 1} פוסטים...")
    
    print(f"✅ נוצרו {len(posts)} קבצי פוסטים")
    
    # Generate main index.html
    print("🔄 יוצר index.html...")
    
    # Get statistics
    cursor.execute('SELECT COUNT(*) FROM posts')
    total_posts = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM posts WHERE media_files != '[]' AND media_files IS NOT NULL")
    posts_with_media = cursor.fetchone()[0]
    
    cursor.execute('SELECT COUNT(*) FROM posts WHERE year = 2025')
    recent_posts = cursor.fetchone()[0]
    
    # Get years range
    cursor.execute('SELECT MIN(year), MAX(year) FROM posts')
    min_year, max_year = cursor.fetchone()
    years_range = max_year - min_year + 1
    
    media_percentage = round((posts_with_media / total_posts) * 100) if total_posts > 0 else 0
    
    # Generate index HTML
    index_html = f"""<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>בלוג לימור שקד - קוסמטיקה מתקדמת</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            margin: 0;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
            direction: rtl;
        }}
        .container {{
            max-width: 1200px;
            margin: 0 auto;
        }}
        .header {{
            background: white;
            padding: 40px;
            border-radius: 15px;
            margin-bottom: 20px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
            text-align: center;
        }}
        .header h1 {{
            color: #333;
            font-size: 3em;
            margin: 0 0 10px 0;
            font-weight: 300;
        }}
        .header p {{
            color: #666;
            font-size: 1.2em;
            margin: 0;
        }}
        .kpi-section {{
            background: white;
            padding: 30px;
            border-radius: 15px;
            margin-bottom: 20px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
        }}
        .kpi-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
        }}
        .kpi-item {{
            text-align: center;
            padding: 20px;
            background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
            border-radius: 10px;
            border: 2px solid transparent;
            transition: all 0.3s ease;
        }}
        .kpi-item:hover {{
            border-color: #667eea;
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }}
        .kpi-icon {{
            font-size: 2.5em;
            margin-bottom: 10px;
        }}
        .kpi-number {{
            font-size: 2.5em;
            font-weight: bold;
            color: #333;
            margin-bottom: 5px;
        }}
        .kpi-label {{
            color: #666;
            font-size: 1.1em;
            font-weight: 500;
        }}
        .navigation-section {{
            background: white;
            padding: 20px;
            border-radius: 10px;
            margin: 20px 0;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
        }}
        .nav-controls {{
            display: flex;
            gap: 15px;
            align-items: center;
            flex-wrap: wrap;
        }}
        .nav-control {{
            display: flex;
            flex-direction: column;
            align-items: center;
        }}
        .nav-control label {{
            font-weight: 500;
            margin-bottom: 5px;
            color: #495057;
        }}
        .nav-control select {{
            padding: 10px 15px;
            border: 2px solid #dee2e6;
            border-radius: 8px;
            background: white;
            font-size: 16px;
            min-width: 150px;
            cursor: pointer;
        }}
        .nav-control select:focus {{
            outline: none;
            border-color: #667eea;
            box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
        }}
        .nav-stats {{
            display: flex;
            gap: 20px;
            margin-top: 15px;
            padding: 15px;
            background: #f8f9fa;
            border-radius: 8px;
        }}
        .nav-stat {{
            text-align: center;
        }}
        .nav-stat-number {{
            font-size: 1.8em;
            font-weight: bold;
            color: #333;
        }}
        .nav-stat-label {{
            color: #666;
            font-size: 0.9em;
        }}
        .posts-grid {{
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(350px, 1fr));
            gap: 20px;
            margin-top: 20px;
        }}
        .post-card {{
            background: white;
            border-radius: 15px;
            padding: 25px;
            box-shadow: 0 5px 15px rgba(0,0,0,0.1);
            transition: all 0.3s ease;
            border: 2px solid transparent;
        }}
        .post-card:hover {{
            transform: translateY(-5px);
            box-shadow: 0 10px 25px rgba(0,0,0,0.15);
            border-color: #667eea;
        }}
        .post-card h3 {{
            margin: 0 0 15px 0;
            color: #333;
            font-size: 1.3em;
            line-height: 1.4;
        }}
        .post-card h3 a {{
            color: inherit;
            text-decoration: none;
        }}
        .post-card h3 a:hover {{
            color: #667eea;
        }}
        .post-date {{
            color: #666;
            font-size: 0.9em;
            margin-bottom: 15px;
            padding: 8px 12px;
            background: #f8f9fa;
            border-radius: 6px;
            display: inline-block;
        }}
        .post-preview {{
            color: #555;
            line-height: 1.6;
            margin-bottom: 15px;
        }}
        .read-more {{
            color: #667eea;
            text-decoration: none;
            font-weight: 500;
            display: inline-flex;
            align-items: center;
            gap: 5px;
        }}
        .read-more:hover {{
            color: #5a6fd8;
        }}
        .footer {{
            background: white;
            padding: 30px;
            border-radius: 15px;
            margin-top: 20px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.1);
            text-align: center;
        }}
        .footer a {{
            display: inline-block;
            margin: 0 15px;
            padding: 12px 24px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            text-decoration: none;
            border-radius: 25px;
            transition: transform 0.3s ease;
            font-weight: 500;
        }}
        .footer a:hover {{
            transform: translateY(-2px);
            box-shadow: 0 5px 15px rgba(0,0,0,0.2);
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🌟 בלוג לימור שקד</h1>
            <p>קוסמטיקה מתקדמת ועצות מקצועיות</p>
        </div>
        
        <div class="kpi-section">
            <h2 style="text-align: center; margin-bottom: 30px; color: #333;">📊 מדדי ביצוע</h2>
            <div class="kpi-grid">
                <div class="kpi-item">
                    <div class="kpi-icon">📊</div>
                    <div class="kpi-number">{total_posts:,}</div>
                    <div class="kpi-label">פוסטים ייחודיים</div>
                </div>
                <div class="kpi-item">
                    <div class="kpi-icon">🎬</div>
                    <div class="kpi-number">{posts_with_media:,}</div>
                    <div class="kpi-label">פוסטים עם מדיה</div>
                </div>
                <div class="kpi-item">
                    <div class="kpi-icon">📁</div>
                    <div class="kpi-number">{len(posts):,}</div>
                    <div class="kpi-label">קבצי HTML</div>
                </div>
                <div class="kpi-item">
                    <div class="kpi-icon">📅</div>
                    <div class="kpi-number">{years_range}</div>
                    <div class="kpi-label">שנות פעילות</div>
                </div>
                <div class="kpi-item">
                    <div class="kpi-icon">🔥</div>
                    <div class="kpi-number">{recent_posts}</div>
                    <div class="kpi-label">פוסטים 2025</div>
                </div>
                <div class="kpi-item">
                    <div class="kpi-icon">📈</div>
                    <div class="kpi-number">{media_percentage}%</div>
                    <div class="kpi-label">פוסטים עם מדיה</div>
                </div>
            </div>
        </div>
        
        <div class="navigation-section">
            <h3>🔍 סינון וניווט</h3>
            <div class="nav-controls">
                <div class="nav-control">
                    <label for="yearFilter">שנה:</label>
                    <select id="yearFilter">
                        <option value="">כל השנים</option>
                        <option value="2025">2025</option>
                        <option value="2024">2024</option>
                        <option value="2023">2023</option>
                        <option value="2022">2022</option>
                        <option value="2021">2021</option>
                        <option value="2020">2020</option>
                        <option value="2019">2019</option>
                        <option value="2018">2018</option>
                        <option value="2017">2017</option>
                        <option value="2016">2016</option>
                        <option value="2015">2015</option>
                        <option value="2014">2014</option>
                        <option value="2013">2013</option>
                    </select>
                </div>
                <div class="nav-control">
                    <label for="monthFilter">חודש:</label>
                    <select id="monthFilter">
                        <option value="">כל החודשים</option>
                        <option value="1">ינואר</option>
                        <option value="2">פברואר</option>
                        <option value="3">מרץ</option>
                        <option value="4">אפריל</option>
                        <option value="5">מאי</option>
                        <option value="6">יוני</option>
                        <option value="7">יולי</option>
                        <option value="8">אוגוסט</option>
                        <option value="9">ספטמבר</option>
                        <option value="10">אוקטובר</option>
                        <option value="11">נובמבר</option>
                        <option value="12">דצמבר</option>
                    </select>
                </div>
                <div class="nav-control">
                    <label for="contentFilter">סוג תוכן:</label>
                    <select id="contentFilter">
                        <option value="">כל התוכן</option>
                        <option value="with-media">עם מדיה</option>
                        <option value="text-only">טקסט בלבד</option>
                    </select>
                </div>
            </div>
            <div class="nav-stats">
                <div class="nav-stat">
                    <div class="nav-stat-number" id="filteredCount">{len(posts)}</div>
                    <div class="nav-stat-label">פוסטים מוצגים</div>
                </div>
                <div class="nav-stat">
                    <div class="nav-stat-number" id="totalFiltered">{total_posts:,}</div>
                    <div class="nav-stat-label">פוסטים ייחודיים</div>
                </div>
            </div>
        </div>
        
        <div class="posts-grid" id="postsGrid">"""
    
    # Add post cards
    for post in posts:
        post_id = post[0]
        title = post[1]
        content = post[2]
        media_files = json.loads(post[3]) if post[3] else []
        year = post[5]
        month = post[6]
        day = post[7]
        
        # Format date
        date_str = f"{day:02d}/{month:02d}/{year}"
        
        # Determine content type icon
        content_icon = "🎬" if media_files else "📝"
        
        # Truncate content for preview
        preview_content = content[:200] + "..." if len(content) > 200 else content
        
        # Create filename
        filename = f"fb_{post_id}.html"
        
        index_html += f"""
            <div class="post-card">
                <h3><a href="posts/{filename}">{content_icon} {title}</a></h3>
                <div class="post-date">{date_str}</div>
                <div class="post-preview">{preview_content}</div>
                <a href="posts/{filename}" class="read-more">קרא עוד ←</a>
            </div>"""
    
    index_html += """
        </div>
        
        <div class="footer">
            <a href="../he/index.html">🏠 לאתר הראשי</a>
            <a href="win-management.html">🌐 ניהול WIN</a>
        </div>
    </div>
    
    <script>
        function filterPosts() {
            const yearFilter = document.getElementById('yearFilter').value;
            const monthFilter = document.getElementById('monthFilter').value;
            const contentFilter = document.getElementById('contentFilter').value;
            const postsGrid = document.getElementById('postsGrid');
            const postCards = postsGrid.querySelectorAll('.post-card');
            const filteredCount = document.getElementById('filteredCount');

            let visibleCount = 0;

            postCards.forEach(card => {
                const postDate = card.querySelector('.post-date').textContent;
                const postTitle = card.querySelector('h3 a').textContent;

                const dateParts = postDate.split('/');
                const month = parseInt(dateParts[1]);
                const year = parseInt(dateParts[2]);

                let showPost = true;

                if (yearFilter && year !== parseInt(yearFilter)) {
                    showPost = false;
                }
                if (monthFilter && month !== parseInt(monthFilter)) {
                    showPost = false;
                }
                if (contentFilter === 'with-media' && !postTitle.includes('🎬') && !postTitle.includes('📹')) {
                    showPost = false;
                } else if (contentFilter === 'text-only' && (postTitle.includes('🎬') || postTitle.includes('📹'))) {
                    showPost = false;
                }

                if (showPost) {
                    card.style.display = 'block';
                    visibleCount++;
                } else {
                    card.style.display = 'none';
                }
            });
            filteredCount.textContent = visibleCount.toLocaleString();
        }

        // Add event listeners
        document.getElementById('yearFilter').addEventListener('change', filterPosts);
        document.getElementById('monthFilter').addEventListener('change', filterPosts);
        document.getElementById('contentFilter').addEventListener('change', filterPosts);
        
        // Initial filter
        filterPosts();
    </script>
</body>
</html>"""
    
    # Write index.html
    with open('dist/blog/index.html', 'w', encoding='utf-8') as f:
        f.write(index_html)
    
    print("✅ נוצר index.html")
    
    conn.close()
    print("🎉 הושלם! כל קבצי ה-HTML נוצרו מחדש")

if __name__ == "__main__":
    main()
