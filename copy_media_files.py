#!/usr/bin/env python3
"""
Copy media files for the blog posts
"""
import sqlite3
import json
import shutil
from pathlib import Path

def copy_media_files():
    """Copy media files for blog posts"""
    
    # Connect to database
    conn = sqlite3.connect('blog/posts.db')
    cursor = conn.cursor()
    
    # Get first 3 posts with content
    cursor.execute('''
        SELECT post_id, media_files
        FROM posts 
        WHERE content IS NOT NULL AND content != "" 
        ORDER BY timestamp DESC
        LIMIT 3
    ''')
    
    posts = cursor.fetchall()
    
    # Create media directory
    media_dir = Path("dist/blog/media")
    media_dir.mkdir(exist_ok=True)
    
    for post_id, media_files in posts:
        if media_files:
            try:
                media_list = json.loads(media_files)
                print(f"Processing post {post_id} with {len(media_list)} media files")
                
                for media_file in media_list:
                    source_path = Path(media_file)
                    if source_path.exists():
                        dest_path = media_dir / source_path.name
                        try:
                            shutil.copy2(source_path, dest_path)
                            print(f"✅ הועתק: {source_path.name}")
                        except Exception as e:
                            print(f"❌ שגיאה בהעתקת {source_path.name}: {e}")
                    else:
                        print(f"❌ קובץ לא נמצא: {media_file}")
            except Exception as e:
                print(f"❌ שגיאה בפרסור JSON: {e}")
    
    conn.close()
    print("\n🌟 העתקת קבצי המדיה הושלמה!")

if __name__ == "__main__":
    copy_media_files()


