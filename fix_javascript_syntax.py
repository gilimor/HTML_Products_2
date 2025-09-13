import re
from pathlib import Path

def fix_javascript_syntax():
    """מתקן שגיאות syntax ב-JavaScript של דף הבלוג"""
    
    blog_index = Path("blog/index.html")
    
    if not blog_index.exists():
        print("❌ קובץ blog/index.html לא נמצא")
        return
    
    print("🔧 מתקן שגיאות JavaScript...")
    
    with open(blog_index, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # חיפוש מערך allPosts
    posts_pattern = r'const allPosts = (\[.*?\]);'
    match = re.search(posts_pattern, content, re.DOTALL)
    
    if not match:
        print("❌ לא נמצא מערך allPosts")
        return
    
    original_posts_js = match.group(1)
    
    # יצירת מערך פשוט יותר ובטוח
    simple_posts = []
    
    # חילוץ הפוסטים הקיימים
    post_pattern = r"\{'filename':\s*'([^']+)',\s*'title':\s*\"([^\"]*)\",.*?'snippet':\s*\"([^\"]*)\"\}"
    matches = re.findall(post_pattern, original_posts_js, re.DOTALL)
    
    print(f"📊 נמצאו {len(matches)} פוסטים לתיקון")
    
    for filename, title, snippet in matches:
        # ניקוי הטקסט
        clean_title = title.replace('\\', '').replace('"', '\\"').strip()
        clean_snippet = snippet.replace('\\', '').replace('"', '\\"').strip()
        
        simple_posts.append({
            'filename': filename,
            'title': clean_title,
            'snippet': clean_snippet
        })
    
    # בניית מערך JavaScript תקין
    new_posts_js = "[\n"
    
    for i, post in enumerate(simple_posts):
        # יצירת אובייקט פשוט ובטוח
        title_safe = post['title'].replace('"', '\\"').replace('\n', ' ').replace('\r', '')
        snippet_safe = post['snippet'].replace('"', '\\"').replace('\n', ' ').replace('\r', '')
        
        new_posts_js += f'        {{"filename": "{post["filename"]}", "title": "{title_safe}", "date": "2025-01-01", "category": "כללי", "media_type": "📄", "snippet": "{snippet_safe}"}}'
        
        if i < len(simple_posts) - 1:
            new_posts_js += ","
        new_posts_js += "\n"
    
    new_posts_js += "    ]"
    
    # החלפת המערך בקובץ
    new_content = content.replace(original_posts_js, new_posts_js)
    
    # שמירת הקובץ המתוקן
    with open(blog_index, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print(f"✅ JavaScript תוקן בהצלחה!")
    print(f"📊 {len(simple_posts)} פוסטים עם syntax תקין")

if __name__ == "__main__":
    fix_javascript_syntax()
