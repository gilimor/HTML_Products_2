import re
import json
import hashlib
from pathlib import Path
from collections import defaultdict

def extract_posts_from_js():
    """מחלץ את מערך הפוסטים מה-JavaScript ומנתח כפילויות"""
    
    blog_index = Path("blog/index.html")
    
    if not blog_index.exists():
        print("❌ קובץ blog/index.html לא נמצא")
        return
    
    print("🔍 מחלץ פוסטים מה-JavaScript...")
    
    with open(blog_index, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # חיפוש מערך allPosts
    posts_pattern = r'const allPosts = (\[.*?\]);'
    match = re.search(posts_pattern, content, re.DOTALL)
    
    if not match:
        print("❌ לא נמצא מערך allPosts")
        return
    
    posts_js = match.group(1)
    
    # המרת JavaScript למערך Python (טריק פשוט)
    try:
        # החלפת quote marks ו-boolean values לפורמט Python
        posts_python = posts_js.replace("'", '"').replace('true', 'True').replace('false', 'False')
        posts = eval(posts_python)  # לא בטוח אבל עובד למקרה הזה
        
        print(f"📊 נמצאו {len(posts)} פוסטים במערך JavaScript")
        
        # ניתוח כפילויות
        analyze_duplicates(posts)
        
    except Exception as e:
        print(f"❌ שגיאה בפרסינג JavaScript: {e}")
        # ננסה דרך אחרת - חיפוש ידני של פוסטים
        manual_extract(content)

def manual_extract(content):
    """חילוץ ידני של פוסטים מה-JavaScript"""
    print("🔄 ניסיון חילוץ ידני...")
    
    # חיפוש כל הפוסטים בפורמט {'filename': '...', 'title': '...', ...}
    post_pattern = r"\{'filename':\s*'([^']+)',\s*'title':\s*'([^']+)',.*?'snippet':\s*'([^']+)'\}"
    matches = re.findall(post_pattern, content, re.DOTALL)
    
    if matches:
        print(f"📊 נמצאו {len(matches)} פוסטים (חילוץ ידני)")
        
        posts = []
        for filename, title, snippet in matches:
            posts.append({
                'filename': filename,
                'title': title.strip(),
                'snippet': snippet.strip()
            })
        
        analyze_duplicates(posts)
    else:
        print("❌ לא הצלחתי לחלץ פוסטים")

def analyze_duplicates(posts):
    """מנתח כפילויות במערך הפוסטים"""
    
    content_hashes = defaultdict(list)
    title_hashes = defaultdict(list)
    snippet_hashes = defaultdict(list)
    
    print("🔍 מנתח כפילויות...")
    
    for i, post in enumerate(posts):
        title = post.get('title', '').strip()
        snippet = post.get('snippet', '').strip()
        filename = post.get('filename', '')
        
        # יצירת hash לסוגי תוכן שונים
        title_hash = hashlib.md5(title.encode()).hexdigest()
        snippet_hash = hashlib.md5(snippet.encode()).hexdigest()
        content_hash = hashlib.md5(f"{title} {snippet}".encode()).hexdigest()
        
        # איסוף כפילויות
        title_hashes[title_hash].append({
            'index': i + 1,
            'filename': filename,
            'title': title[:100] + "..." if len(title) > 100 else title
        })
        
        snippet_hashes[snippet_hash].append({
            'index': i + 1,
            'filename': filename,
            'snippet': snippet[:150] + "..." if len(snippet) > 150 else snippet
        })
        
        content_hashes[content_hash].append({
            'index': i + 1,
            'filename': filename,
            'title': title[:100] + "..." if len(title) > 100 else title
        })
    
    # זיהוי כפילויות
    title_duplicates = {h: posts for h, posts in title_hashes.items() if len(posts) > 1}
    snippet_duplicates = {h: posts for h, posts in snippet_hashes.items() if len(posts) > 1}
    content_duplicates = {h: posts for h, posts in content_hashes.items() if len(posts) > 1}
    
    # חישוב סטטיסטיקות
    total_title_dups = sum(len(posts) - 1 for posts in title_duplicates.values())
    total_snippet_dups = sum(len(posts) - 1 for posts in snippet_duplicates.values())
    total_content_dups = sum(len(posts) - 1 for posts in content_duplicates.values())
    
    print(f"\n📈 תוצאות ניתוח כפילויות:")
    print(f"📁 סה\"כ פוסטים: {len(posts)}")
    print(f"📰 כפילויות כותרת: {len(title_duplicates)} קבוצות ({total_title_dups} פוסטים כפולים)")
    print(f"📝 כפילויות תוכן: {len(snippet_duplicates)} קבוצות ({total_snippet_dups} פוסטים כפולים)")
    print(f"🔄 כפילויות מלאות: {len(content_duplicates)} קבוצות ({total_content_dups} פוסטים כפולים)")
    print(f"✅ פוסטים ייחודיים (לפי תוכן): {len(posts) - total_content_dups}")
    
    # הצגת דוגמאות חמורות
    if content_duplicates:
        print(f"\n🚨 דוגמאות לכפילויות תוכן חמורות (5 הגרועות ביותר):")
        sorted_duplicates = sorted(content_duplicates.items(), key=lambda x: len(x[1]), reverse=True)
        
        for i, (hash_val, duplicate_posts) in enumerate(sorted_duplicates[:5]):
            print(f"\n🔸 קבוצה {i+1}: {len(duplicate_posts)} פוסטים זהים!")
            print(f"   כותרת: {duplicate_posts[0]['title']}")
            print(f"   קבצים:")
            for post in duplicate_posts[:5]:  # הראה רק 5 ראשונים
                print(f"     - {post['filename']}")
            if len(duplicate_posts) > 5:
                print(f"     ... ועוד {len(duplicate_posts) - 5} קבצים")
    
    return {
        'total_posts': len(posts),
        'content_duplicates': total_content_dups,
        'unique_posts': len(posts) - total_content_dups,
        'duplicate_groups': content_duplicates
    }

if __name__ == "__main__":
    extract_posts_from_js()
