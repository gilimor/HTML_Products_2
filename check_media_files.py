#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sqlite3
import json

def check_media_files():
    conn = sqlite3.connect('dist/blog/posts.db')
    cursor = conn.cursor()
    
    # מביא 5 הפוסטים החדשים
    post_ids = [
        "fb_1757519706_2883532211361533961",
        "fb_1757432881_1090450955622830260", 
        "fb_1757343775_-4962760677572811534",
        "fb_1757259524_8999017752765531491",
        "fb_1756996237_6426818916049666305"
    ]
    
    for post_id in post_ids:
        cursor.execute("SELECT post_id, media_files FROM posts WHERE post_id = ?", (post_id,))
        result = cursor.fetchone()
        
        if result:
            post_id, media_files_json = result
            print(f"\n=== {post_id} ===")
            print(f"מדיה JSON: {media_files_json}")
            
            if media_files_json and media_files_json != 'null' and media_files_json != '[]':
                try:
                    media_files = json.loads(media_files_json)
                    print(f"קבצי מדיה: {media_files}")
                    for media_file in media_files:
                        if media_file:
                            import os
                            exists = os.path.exists(media_file)
                            print(f"  - {media_file} - קיים: {exists}")
                except Exception as e:
                    print(f"שגיאה בפרסור JSON: {e}")
            else:
                print("אין קבצי מדיה")
        else:
            print(f"לא נמצא פוסט: {post_id}")
    
    conn.close()

if __name__ == "__main__":
    check_media_files()


