import sqlite3
import os

print("בדיקת מסד נתונים...")
print(f"קובץ מסד נתונים קיים: {os.path.exists('dist/blog/posts.db')}")

try:
    conn = sqlite3.connect('dist/blog/posts.db')
    cursor = conn.cursor()
    
    # בדיקה בסיסית
    cursor.execute("SELECT COUNT(*) FROM posts")
    total_posts = cursor.fetchone()[0]
    print(f"סה\"כ פוסטים: {total_posts}")
    
    # פוסטים עם מדיה
    cursor.execute("SELECT COUNT(*) FROM posts WHERE media_files IS NOT NULL AND media_files != '[]' AND media_files != 'null'")
    with_media = cursor.fetchone()[0]
    print(f"פוסטים עם מדיה: {with_media}")
    
    # 3 פוסטים ראשונים עם מדיה
    cursor.execute("""
        SELECT post_id, media_files 
        FROM posts 
        WHERE media_files IS NOT NULL 
        AND media_files != '[]'
        AND media_files != 'null'
        ORDER BY post_id
        LIMIT 3
    """)
    
    posts = cursor.fetchall()
    print(f"3 פוסטים ראשונים: {len(posts)}")
    
    for post_id, media_files in posts:
        print(f"פוסט: {post_id}")
        print(f"מדיה: {media_files[:100]}...")
    
    conn.close()
    print("✅ בדיקה הושלמה")
    
except Exception as e:
    print(f"❌ שגיאה: {e}")
