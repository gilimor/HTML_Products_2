#!/usr/bin/env python3
import sqlite3
import json

def check_posts():
    conn = sqlite3.connect('blog/posts.db')
    cursor = conn.cursor()
    
    # Get first 3 posts with content
    cursor.execute('''
        SELECT post_id, title, content, media_files 
        FROM posts 
        WHERE content IS NOT NULL AND content != "" 
        LIMIT 3
    ''')
    
    posts = cursor.fetchall()
    
    for i, post in enumerate(posts, 1):
        post_id, title, content, media_files = post
        print(f"=== פוסט {i} ===")
        print(f"ID: {post_id}")
        print(f"Title: {title}")
        print(f"Content: {content[:200]}...")
        
        if media_files:
            try:
                media_files_list = json.loads(media_files)
                print(f"Media files: {media_files_list}")
            except:
                print(f"Media files (raw): {media_files}")
        else:
            print("No media files")
        print("---")
    
    conn.close()

if __name__ == "__main__":
    check_posts()
