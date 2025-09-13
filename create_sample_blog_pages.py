#!/usr/bin/env python3
"""
Create sample blog pages for testing
"""
import os
from pathlib import Path

def create_sample_pages():
    """Create sample blog pages"""
    
    # Create posts directory
    posts_dir = Path("blog/posts")
    posts_dir.mkdir(exist_ok=True)
    
    # Sample posts data
    sample_posts = [
        {
            "id": "sample_1",
            "title": "פוסט דוגמה 1 - שפתי השמש",
            "content": "שפתי השמש, שפתי הירון, שפתי גלולות, פיגמנטציה מעל השפה – איך שלא תקראו לו (ושמעתי גם כינויים הרבה פחות חביבים) – הוא יכול להיעלם במהירות כשמטפלים בו נכון.\n\nשיטת הטיפול שפיתחתי לפיגמנטציה מעל השפה מענה אמיתי – והתוצאות אפקטיביות מאוד.",
            "date": "26/06/2025",
            "media": ["images/sample1.jpg"]
        },
        {
            "id": "sample_2", 
            "title": "פוסט דוגמה 2 - טיפוח עור מתקדם",
            "content": "✨ היום מציינים את יום הקוסמטיקאיות.\nוזו הזדמנות בשבילי לעצור לרגע, לנשום – ולזכור למה בכלל התחלתי.\n\nלא אני בחרתי במקצוע הזה – הוא מצא אותי.\nהוא פשוט התגלגל אליי, מתוך אהבה ליופי, מגע, הקשבה ורצון אמיתי לעזור.",
            "date": "25/06/2025", 
            "media": []
        },
        {
            "id": "sample_3",
            "title": "פוסט דוגמה 3 - מוצרי היופי החדשים",
            "content": "🌟 הכירו את לימור שקד - קוסמטיקה יוקרה מתאילנד! 🌟\n\nקולקציה חדשה ומתקדמת של 11 מוצרי יופי ייחודיים, בהשראת תאילנד המיסטית.\nכל מוצר פותח בקפידה רבה על ידי מומחים בתחום הקוסמטיקה.",
            "date": "24/06/2025",
            "media": ["images/sample3.jpg", "videos/sample3.mp4"]
        }
    ]
    
    # Create HTML template
    html_template = """<!DOCTYPE html>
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
            <div class="date">{date}</div>
        </div>
        
        <div class="content">{content}</div>
        
        {media_html}
    </div>
</body>
</html>"""
    
    # Create pages
    for post in sample_posts:
        # Generate media HTML
        media_html = ""
        if post["media"]:
            media_html = '<div class="media-container">'
            for media_file in post["media"]:
                if media_file.endswith(('.jpg', '.jpeg', '.png', '.gif')):
                    media_html += f'<div class="media-item"><img src="../{media_file}" alt="{post["title"]}"></div>'
                elif media_file.endswith(('.mp4', '.mov', '.avi')):
                    media_html += f'<div class="media-item"><video controls><source src="../{media_file}" type="video/mp4">הדפדפן שלך לא תומך בווידאו.</video></div>'
            media_html += '</div>'
        
        # Create HTML content
        html_content = html_template.format(
            title=post["title"],
            date=post["date"],
            content=post["content"],
            media_html=media_html
        )
        
        # Save file
        post_file = posts_dir / f"{post['id']}.html"
        with open(post_file, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"✅ נוצר דף: {post_file}")

if __name__ == "__main__":
    create_sample_pages()
    print("\n🌟 דפי הדוגמה נוצרו בהצלחה!")


