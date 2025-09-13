import re
import json
import hashlib
from pathlib import Path
from collections import defaultdict

def remove_duplicates_from_blog():
    """מסיר כפילויות מדף הבלוג ויוצר דף נקי"""
    
    blog_index = Path("blog/index.html")
    
    if not blog_index.exists():
        print("❌ קובץ blog/index.html לא נמצא")
        return
    
    print("🔍 מחלץ וניקוי פוסטים מדף הבלוג...")
    
    with open(blog_index, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # חילוץ מערך הפוסטים
    posts_pattern = r'const allPosts = (\[.*?\]);'
    match = re.search(posts_pattern, content, re.DOTALL)
    
    if not match:
        print("❌ לא נמצא מערך allPosts")
        return
    
    original_posts_js = match.group(1)
    
    # חילוץ ידני של פוסטים
    post_pattern = r"\{'filename':\s*'([^']+)',\s*'title':\s*'([^']+)',.*?'snippet':\s*'([^']+)'\}"
    matches = re.findall(post_pattern, content, re.DOTALL)
    
    if not matches:
        print("❌ לא הצלחתי לחלץ פוסטים")
        return
    
    print(f"📊 נמצאו {len(matches)} פוסטים לפני ניקוי")
    
    # בניית מערך פוסטים עם זיהוי כפילויות
    seen_hashes = set()
    unique_posts = []
    duplicates_removed = 0
    
    for filename, title, snippet in matches:
        # ניקוי טקסט
        clean_title = title.strip()
        clean_snippet = snippet.strip()
        
        # יצירת hash לתוכן
        content_hash = hashlib.md5(f"{clean_title} {clean_snippet}".encode()).hexdigest()
        
        if content_hash not in seen_hashes:
            seen_hashes.add(content_hash)
            unique_posts.append({
                'filename': filename,
                'title': clean_title,
                'snippet': clean_snippet
            })
        else:
            duplicates_removed += 1
    
    print(f"✅ אחרי ניקוי: {len(unique_posts)} פוסטים ייחודיים")
    print(f"🗑️ הוסרו {duplicates_removed} פוסטים כפולים")
    
    # בניית מערך JavaScript חדש
    new_posts_js = "[\n"
    
    for i, post in enumerate(unique_posts):
        # נחמין פרטים נוספים מהשם הקובץ
        date = "2025-01-01"  # ברירת מחדל
        category = "כללי"
        media_type = "📄"
        
        # ניסיון לזהות סוג מדיה מהשם הקובץ
        if "סרטון" in post['filename'] or "video" in post['filename']:
            media_type = "🎬"
        elif "תמונה" in post['filename'] or "image" in post['filename']:
            media_type = "📷"
        
        # ניקוי הטקסט מתווים מיוחדים
        clean_title = post['title'].replace("\\u200f", "").replace('"', '\\"')
        clean_snippet = post['snippet'].replace('"', '\\"').replace("\\", "\\\\")
        
        new_posts_js += f"    {{'filename': '{post['filename']}', 'title': \"{clean_title}\", 'date': '{date}', 'category': '{category}', 'media_type': '{media_type}', 'snippet': \"{clean_snippet}\"}}"
        
        if i < len(unique_posts) - 1:
            new_posts_js += ","
        new_posts_js += "\n"
    
    new_posts_js += "]"
    
    # החלפת המערך החדש בקובץ
    new_content = content.replace(original_posts_js, new_posts_js)
    
    # עדכון מספר הפוסטים בKPI
    new_content = re.sub(r'(\d+)</div>\s*<div class="stat-label">סה"כ פוסטים</div>', 
                        f'{len(unique_posts)}</div>\\n                <div class="stat-label">סה"כ פוסטים</div>', 
                        new_content)
    
    # שמירת הקובץ המעודכן
    backup_file = blog_index.with_suffix('.html.backup')
    blog_index.rename(backup_file)
    print(f"💾 נוצר גיבוי: {backup_file}")
    
    with open(blog_index, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print(f"✅ דף הבלוג עודכן בהצלחה!")
    print(f"📊 סיכום:")
    print(f"   🔢 פוסטים לפני: {len(matches)}")
    print(f"   ✨ פוסטים אחרי: {len(unique_posts)}")
    print(f"   🗑️ הוסרו: {duplicates_removed}")
    print(f"   📈 שיפור: {(duplicates_removed/len(matches)*100):.1f}%")
    
    return {
        'original_count': len(matches),
        'unique_count': len(unique_posts),
        'removed_count': duplicates_removed
    }

if __name__ == "__main__":
    remove_duplicates_from_blog()
