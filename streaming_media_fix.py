#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
סקריפט לתיקון מדיה עם streaming לקובץ JSON גדול
"""

import json
import sqlite3
import os
from pathlib import Path
import re

class StreamingMediaFixer:
    def __init__(self):
        self.db_path = "dist/blog/posts.db"
        self.json_file = "Facebook posts/facebook-limorshakked-11_09_2025-TgTG1qGz/this_profile's_activity_across_facebook/posts/profile_posts_1.json"
        self.media_map = {}
        self.processed_count = 0
        
    def load_media_map(self):
        """טוען את מפת המדיה הקיימת"""
        try:
            with open("dist/blog/media_map.json", 'r', encoding='utf-8') as f:
                self.media_map = json.load(f)
            print(f"📋 טען מפת מדיה עם {len(self.media_map)} קבצים")
        except Exception as e:
            print(f"❌ שגיאה בטעינת מפת מדיה: {e}")
            self.media_map = {}
    
    def process_json_streaming(self):
        """עיבוד הקובץ JSON הגדול בחלקים"""
        print("🚀 מתחיל עיבוד streaming של קובץ JSON...")
        
        try:
            with open(self.json_file, 'r', encoding='utf-8') as f:
                # קריאת הקובץ בחלקים
                buffer = ""
                chunk_size = 1024 * 1024  # 1MB chunks
                
                while True:
                    chunk = f.read(chunk_size)
                    if not chunk:
                        break
                    
                    buffer += chunk
                    
                    # חיפוש פוסטים שלמים בחלק
                    posts = self.extract_posts_from_buffer(buffer)
                    
                    # עיבוד הפוסטים שנמצאו
                    for post in posts:
                        self.process_single_post(post)
                        self.processed_count += 1
                        
                        if self.processed_count % 100 == 0:
                            print(f"📊 עובד: {self.processed_count} פוסטים...")
                    
                    # שמירת החלק שלא הושלם לחלק הבא
                    buffer = self.get_remaining_buffer(buffer)
                
                print(f"✅ סיים עיבוד {self.processed_count} פוסטים")
                
        except Exception as e:
            print(f"❌ שגיאה בעיבוד: {e}")
    
    def extract_posts_from_buffer(self, buffer):
        """חילוץ פוסטים מהחלק הנוכחי"""
        posts = []
        
        # חיפוש פוסטים שלמים
        # מחפש את המבנה: {"timestamp": ..., "title": ..., ...}
        pattern = r'\{[^{}]*"timestamp"[^{}]*\}'
        matches = re.findall(pattern, buffer)
        
        for match in matches:
            try:
                post = json.loads(match)
                if self.is_valid_post(post):
                    posts.append(post)
            except:
                continue
        
        return posts
    
    def get_remaining_buffer(self, buffer):
        """מחזיר את החלק שלא הושלם"""
        # מחפש את הפוסט האחרון שלא הושלם
        last_brace = buffer.rfind('}')
        if last_brace > 0:
            return buffer[last_brace + 1:]
        return ""
    
    def is_valid_post(self, post):
        """בדיקה אם הפוסט תקין"""
        return (
            isinstance(post, dict) and
            'timestamp' in post and
            post.get('timestamp', 0) > 0
        )
    
    def process_single_post(self, post):
        """עיבוד פוסט בודד"""
        try:
            timestamp = post.get('timestamp', 0)
            post_id = f"fb_{timestamp}_{hash(str(post)[:50])}"
            
            # חיפוש מדיה בפוסט
            media_files = self.extract_media_from_post(post)
            
            if media_files:
                # עדכון מסד הנתונים
                self.update_post_media(post_id, media_files)
                
        except Exception as e:
            print(f"❌ שגיאה בעיבוד פוסט: {e}")
    
    def extract_media_from_post(self, post):
        """חילוץ קבצי מדיה מהפוסט"""
        media_files = []
        
        # חיפוש attachments
        if 'attachments' in post:
            for attachment in post['attachments']:
                if 'data' in attachment:
                    for data_item in attachment['data']:
                        if 'media' in data_item:
                            media_info = data_item['media']
                            if 'uri' in media_info:
                                uri = media_info['uri']
                                # חיפוש הקובץ במפת המדיה
                                filename = Path(uri).name
                                if filename in self.media_map:
                                    actual_path = self.media_map[filename]
                                    media_files.append(actual_path)
        
        return media_files
    
    def update_post_media(self, post_id, media_files):
        """עדכון מסד הנתונים עם קבצי המדיה"""
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # בדיקה אם הפוסט קיים
            cursor.execute("SELECT post_id FROM posts WHERE post_id = ?", (post_id,))
            if cursor.fetchone():
                # עדכון קבצי המדיה
                cursor.execute(
                    "UPDATE posts SET media_files = ? WHERE post_id = ?",
                    (json.dumps(media_files), post_id)
                )
                conn.commit()
                print(f"✅ עודכן פוסט {post_id} עם {len(media_files)} קבצי מדיה")
            
            conn.close()
            
        except Exception as e:
            print(f"❌ שגיאה בעדכון מסד נתונים: {e}")
    
    def run(self):
        """הפעלת הסקריפט"""
        print("🔧 תיקון מדיה עם streaming")
        print("=" * 50)
        
        # טעינת מפת המדיה
        self.load_media_map()
        
        # עיבוד הקובץ JSON
        self.process_json_streaming()
        
        print(f"✅ סיים! עובד {self.processed_count} פוסטים")

if __name__ == "__main__":
    fixer = StreamingMediaFixer()
    fixer.run()
