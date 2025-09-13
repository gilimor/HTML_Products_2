print("Hello World")
print("Testing Python...")

import os
print(f"Current directory: {os.getcwd()}")

# בדיקה בסיסית של מסד נתונים
import sqlite3
try:
    conn = sqlite3.connect('dist/blog/posts.db')
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM posts")
    count = cursor.fetchone()[0]
    print(f"Total posts in database: {count}")
    conn.close()
    print("Database connection successful!")
except Exception as e:
    print(f"Database error: {e}")

print("Script completed!")
