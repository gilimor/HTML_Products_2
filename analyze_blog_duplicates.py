import re
import hashlib
from pathlib import Path
from collections import defaultdict

def analyze_blog_duplicates():
    """מנתח כפילויות בדף הבלוג לפי תוכן הטקסט"""
    
    blog_index = Path("blog/index.html")
    
    if not blog_index.exists():
        print("❌ קובץ blog/index.html לא נמצא")
        return
    
    print("🔍 מנתח כפילויות בדף הבלוג...")
    
    with open(blog_index, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # חיפוש כל הפוסטים בדף הבלוג
    post_pattern = r'<div class="post-card".*?</div>\s*</div>'
    posts = re.findall(post_pattern, content, re.DOTALL)
    
    print(f"📊 נמצאו {len(posts)} פוסטים בדף הבלוג")
    
    # ניתוח תוכן כל פוסט
    content_hashes = defaultdict(list)
    title_hashes = defaultdict(list)
    
    for i, post in enumerate(posts):
        # חילוץ כותרת
        title_match = re.search(r'<h3.*?>(.*?)</h3>', post, re.DOTALL)
        title = title_match.group(1) if title_match else f"פוסט {i+1}"
        
        # חילוץ תוכן
        content_match = re.search(r'<p class="post-content">(.*?)</p>', post, re.DOTALL)
        post_content = content_match.group(1) if content_match else ""
        
        # יצירת hash לתוכן ולכותרת
        full_text = f"{title.strip()} {post_content.strip()}"
        content_hash = hashlib.md5(full_text.encode()).hexdigest()
        title_hash = hashlib.md5(title.strip().encode()).hexdigest()
        
        content_hashes[content_hash].append({
            'index': i+1,
            'title': title.strip()[:100] + "..." if len(title.strip()) > 100 else title.strip(),
            'content': post_content.strip()[:150] + "..." if len(post_content.strip()) > 150 else post_content.strip()
        })
        
        title_hashes[title_hash].append({
            'index': i+1,
            'title': title.strip()[:100] + "..." if len(title.strip()) > 100 else title.strip()
        })
    
    # זיהוי כפילויות לפי תוכן מלא
    content_duplicates = {h: posts for h, posts in content_hashes.items() if len(posts) > 1}
    title_duplicates = {h: posts for h, posts in title_hashes.items() if len(posts) > 1}
    
    print(f"\n🔍 תוצאות ניתוח כפילויות:")
    print(f"📝 כפילויות לפי תוכן מלא: {len(content_duplicates)} קבוצות")
    print(f"📰 כפילויות לפי כותרת: {len(title_duplicates)} קבוצות")
    
    total_content_duplicates = sum(len(posts) - 1 for posts in content_duplicates.values())
    total_title_duplicates = sum(len(posts) - 1 for posts in title_duplicates.values())
    
    print(f"🔄 סה\"כ פוסטים כפולים (תוכן): {total_content_duplicates}")
    print(f"🔄 סה\"כ פוסטים כפולים (כותרת): {total_title_duplicates}")
    print(f"✅ פוסטים ייחודיים משוערים: {len(posts) - total_content_duplicates}")
    
    # הצגת דוגמאות לכפילויות
    if content_duplicates:
        print(f"\n📋 דוגמאות לכפילויות תוכן (5 ראשונות):")
        for i, (hash_val, duplicate_posts) in enumerate(list(content_duplicates.items())[:5]):
            print(f"\n🔸 קבוצת כפילות {i+1} ({len(duplicate_posts)} פוסטים):")
            for post in duplicate_posts[:3]:  # הראה רק 3 ראשונים
                print(f"   - פוסט #{post['index']}: {post['title']}")
            if len(duplicate_posts) > 3:
                print(f"   ... ועוד {len(duplicate_posts) - 3} פוסטים")
    
    return {
        'total_posts': len(posts),
        'content_duplicates': len(content_duplicates),
        'title_duplicates': len(title_duplicates),
        'total_content_duplicate_posts': total_content_duplicates,
        'unique_posts_estimated': len(posts) - total_content_duplicates
    }

if __name__ == "__main__":
    analyze_blog_duplicates()
