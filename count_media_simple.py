import sqlite3
import os

print("🔍 בדיקת פוסטים עם מדיה...")

if not os.path.exists('dist/blog/posts.db'):
    print("❌ מסד נתונים לא נמצא")
    exit()

conn = sqlite3.connect('dist/blog/posts.db')
cursor = conn.cursor()

# ספירה כללית
cursor.execute("SELECT COUNT(*) FROM posts")
total = cursor.fetchone()[0]
print(f"📊 סה\"כ פוסטים: {total}")

# פוסטים עם מדיה
cursor.execute("SELECT COUNT(*) FROM posts WHERE media_files IS NOT NULL AND media_files != '[]' AND media_files != 'null'")
with_media = cursor.fetchone()[0]
print(f"📷 פוסטים עם מדיה: {with_media}")

# פוסטים ללא מדיה
cursor.execute("SELECT COUNT(*) FROM posts WHERE media_files IS NULL OR media_files = '[]' OR media_files = 'null'")
without_media = cursor.fetchone()[0]
print(f"📝 פוסטים ללא מדיה: {without_media}")

print(f"✅ סה\"כ: {with_media + without_media}")

conn.close()
