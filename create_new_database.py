#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
יצירת בסיס נתונים חדש מקבצי JSON של פייסבוק
"""

import json
import sqlite3
import os
from datetime import datetime
from pathlib import Path
import re

def create_new_database():
    print("🚀 יצירת בסיס נתונים חדש מפייסבוק...")
    
    # נתיבים
    json_file = "Facebook posts/facebook-limorshakked-11_09_2025-TgTG1qGz/this_profile's_activity_across_facebook/posts/profile_posts_1.json"
    db_path = "dist/blog/posts_new.db"
    
    # יצירת מסד נתונים חדש
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # יצירת טבלה
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            post_id TEXT UNIQUE,
            timestamp INTEGER,
            title TEXT,
            content TEXT,
            media_files TEXT,
            year INTEGER,
            month INTEGER,
            day INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    print("📊 קורא קובץ JSON...")
    
    try:
        # קריאת הקובץ הגדול
        with open(json_file, 'r', encoding='utf-8') as f:
            posts_data = json.load(f)
        
        print(f"✅ נטען {len(posts_data)} פוסטים")
        
        processed = 0
        saved = 0
        
        for post in posts_data:
            try:
                # חילוץ נתונים בסיסיים
                timestamp = post.get('timestamp', 0)
                if timestamp == 0:
                    continue
                
                # יצירת post_id
                post_id = f"fb_{timestamp}_{hash(str(post)[:50])}"
                
                # חילוץ תוכן
                title = post.get('title', '')
                content = post.get('description', '')
                
                # אם אין תוכן, נסה למצוא במקומות אחרים
                if not content and 'data' in post:
                    for data_item in post['data']:
                        if isinstance(data_item, dict):
                            for field in ['post', 'text', 'content', 'message']:
                                if field in data_item and data_item[field]:
                                    content = data_item[field]
                                    break
                            if content:
                                break
                
                # דילוג על פוסטים ללא תוכן
                if not title and not content:
                    continue
                
                # חילוץ מדיה
                media_files = extract_media_from_post(post)
                
                # תאריך
                post_date = datetime.fromtimestamp(timestamp)
                
                # שמירה למסד נתונים
                cursor.execute('''
                    INSERT OR REPLACE INTO posts 
                    (post_id, timestamp, title, content, media_files, year, month, day)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                ''', (
                    post_id,
                    timestamp,
                    title[:200] if title else content[:100],
                    content,
                    json.dumps(media_files),
                    post_date.year,
                    post_date.month,
                    post_date.day
                ))
                
                saved += 1
                processed += 1
                
                if processed % 1000 == 0:
                    print(f"📊 עובד: {processed} פוסטים, נשמרו: {saved}")
                
            except Exception as e:
                print(f"❌ שגיאה בפוסט {processed}: {e}")
                continue
        
        conn.commit()
        conn.close()
        
        print(f"✅ הושלם! נשמרו {saved} פוסטים")
        return saved
        
    except Exception as e:
        print(f"❌ שגיאה בקריאת קובץ: {e}")
        return 0

def extract_media_from_post(post):
    """חילוץ קבצי מדיה מהפוסט"""
    media_files = []
    
    try:
        if 'attachments' in post:
            for attachment in post['attachments']:
                if 'data' in attachment:
                    for data_item in attachment['data']:
                        if 'media' in data_item:
                            media_info = data_item['media']
                            if 'uri' in media_info:
                                uri = media_info['uri']
                                # שמירת הנתיב המקורי
                                media_files.append(uri)
    except:
        pass
    
    return media_files

if __name__ == "__main__":
    create_new_database()
