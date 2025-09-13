#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
מנהל פוסטים - מערכת ניהול ותיקון פוסטים
"""

import os
import json
import sqlite3
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Optional, Tuple

class PostManager:
    def __init__(self, base_path: str = "dist/blog"):
        self.base_path = Path(base_path)
        self.posts_dir = self.base_path / "posts"
        self.media_dir = self.base_path / "media"
        self.db_path = self.base_path / "posts.db"
        self.manager_db = "post_manager.db"
        
        # יצירת מסד נתונים מנוהל
        self.init_manager_db()
    
    def init_manager_db(self):
        """יצירת מסד נתונים מנוהל"""
        conn = sqlite3.connect(self.manager_db)
        cursor = conn.cursor()
        
        # טבלת פוסטים מנוהלת
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS managed_posts (
                post_id TEXT PRIMARY KEY,
                html_file TEXT,
                media_files TEXT,
                has_media BOOLEAN,
                media_fixed BOOLEAN DEFAULT FALSE,
                last_checked TIMESTAMP,
                status TEXT DEFAULT 'pending',
                notes TEXT
            )
        """)
        
        # טבלת קבצי מדיה
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS media_files (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                post_id TEXT,
                file_name TEXT,
                file_path TEXT,
                file_type TEXT,
                file_size INTEGER,
                processed BOOLEAN DEFAULT FALSE,
                FOREIGN KEY (post_id) REFERENCES managed_posts (post_id)
            )
        """)
        
        # טבלת לוג פעולות
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS action_log (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                post_id TEXT,
                action TEXT,
                timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                details TEXT
            )
        """)
        
        conn.commit()
        conn.close()
        print("✅ מסד נתונים מנוהל נוצר")
    
    def scan_all_posts(self):
        """סריקת כל הפוסטים מהספרייה"""
        print("🔍 סורק את כל הפוסטים...")
        
        if not self.posts_dir.exists():
            print(f"❌ תיקיית פוסטים לא נמצאה: {self.posts_dir}")
            return
        
        html_files = list(self.posts_dir.glob("fb_*.html"))
        print(f"📊 נמצאו {len(html_files)} קובצי HTML")
        
        conn = sqlite3.connect(self.manager_db)
        cursor = conn.cursor()
        
        # ניקוי נתונים קודמים
        cursor.execute("DELETE FROM managed_posts")
        cursor.execute("DELETE FROM media_files")
        
        processed = 0
        for html_file in html_files:
            try:
                # חילוץ post_id מהשם
                post_id = html_file.stem.replace("fb_", "")
                
                # בדיקת קיום מדיה
                media_dir = self.media_dir / post_id
                has_media = media_dir.exists() and any(media_dir.iterdir())
                
                # רשימת קבצי מדיה
                media_files = []
                if has_media:
                    media_files = [f.name for f in media_dir.iterdir() if f.is_file()]
                
                # הוספה למסד נתונים
                cursor.execute("""
                    INSERT INTO managed_posts 
                    (post_id, html_file, media_files, has_media, last_checked)
                    VALUES (?, ?, ?, ?, ?)
                """, (
                    post_id,
                    str(html_file),
                    json.dumps(media_files),
                    has_media,
                    datetime.now().isoformat()
                ))
                
                # הוספת קבצי מדיה
                for media_file in media_files:
                    file_path = media_dir / media_file
                    file_type = "video" if media_file.endswith(('.mp4', '.avi', '.mov', '.wmv')) else "image"
                    file_size = file_path.stat().st_size if file_path.exists() else 0
                    
                    cursor.execute("""
                        INSERT INTO media_files 
                        (post_id, file_name, file_path, file_type, file_size)
                        VALUES (?, ?, ?, ?, ?)
                    """, (
                        post_id,
                        media_file,
                        str(file_path),
                        file_type,
                        file_size
                    ))
                
                processed += 1
                if processed % 50 == 0:
                    print(f"✅ עובד... {processed}/{len(html_files)}")
                    
            except Exception as e:
                print(f"❌ שגיאה בעיבוד {html_file}: {e}")
        
        conn.commit()
        conn.close()
        
        print(f"✅ סריקה הושלמה: {processed} פוסטים")
        self.print_summary()
    
    def print_summary(self):
        """הדפסת סיכום"""
        conn = sqlite3.connect(self.manager_db)
        cursor = conn.cursor()
        
        # סטטיסטיקה כללית
        cursor.execute("SELECT COUNT(*) FROM managed_posts")
        total = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM managed_posts WHERE has_media = 1")
        with_media = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM managed_posts WHERE has_media = 0")
        without_media = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM managed_posts WHERE media_fixed = 1")
        fixed = cursor.fetchone()[0]
        
        cursor.execute("SELECT COUNT(*) FROM media_files")
        media_files = cursor.fetchone()[0]
        
        print("\n" + "="*50)
        print("📊 סיכום פוסטים")
        print("="*50)
        print(f"📝 סה\"כ פוסטים: {total}")
        print(f"📷 עם מדיה: {with_media}")
        print(f"📄 ללא מדיה: {without_media}")
        print(f"✅ תוקנו: {fixed}")
        print(f"🔧 קבצי מדיה: {media_files}")
        print("="*50)
        
        conn.close()
    
    def get_posts_needing_fix(self, limit: int = 15) -> List[Dict]:
        """מביא פוסטים שצריכים תיקון"""
        conn = sqlite3.connect(self.manager_db)
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT post_id, html_file, media_files, has_media
            FROM managed_posts 
            WHERE has_media = 1 AND media_fixed = 0
            ORDER BY post_id
            LIMIT ?
        """, (limit,))
        
        posts = []
        for row in cursor.fetchall():
            posts.append({
                'post_id': row[0],
                'html_file': row[1],
                'media_files': json.loads(row[2]),
                'has_media': bool(row[3])
            })
        
        conn.close()
        return posts
    
    def fix_post_media(self, post_id: str) -> bool:
        """תיקון מדיה בפוסט בודד"""
        try:
            conn = sqlite3.connect(self.manager_db)
            cursor = conn.cursor()
            
            # קבלת נתוני הפוסט
            cursor.execute("""
                SELECT html_file, media_files FROM managed_posts 
                WHERE post_id = ?
            """, (post_id,))
            
            result = cursor.fetchone()
            if not result:
                print(f"❌ פוסט {post_id} לא נמצא")
                return False
            
            html_file, media_files_json = result
            media_files = json.loads(media_files_json)
            
            if not media_files:
                print(f"❌ אין קבצי מדיה לפוסט {post_id}")
                return False
            
            # קריאת קובץ HTML
            if not os.path.exists(html_file):
                print(f"❌ קובץ HTML לא נמצא: {html_file}")
                return False
            
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # בדיקה אם כבר תוקן
            if '<div class="media-item">' in content:
                print(f"✅ פוסט {post_id} כבר תוקן")
                cursor.execute("UPDATE managed_posts SET media_fixed = 1 WHERE post_id = ?", (post_id,))
                conn.commit()
                conn.close()
                return True
            
            # בניית HTML של מדיה
            media_html = self.build_media_html(post_id, media_files)
            
            # החלפת התוכן
            old_media = '<div class="media"></div>'
            if old_media in content:
                new_content = content.replace(old_media, media_html)
                
                # שמירת הקובץ
                with open(html_file, 'w', encoding='utf-8') as f:
                    f.write(new_content)
                
                # עדכון סטטוס
                cursor.execute("""
                    UPDATE managed_posts 
                    SET media_fixed = 1, status = 'fixed', last_checked = ?
                    WHERE post_id = ?
                """, (datetime.now().isoformat(), post_id))
                
                # רישום פעולה
                cursor.execute("""
                    INSERT INTO action_log (post_id, action, details)
                    VALUES (?, ?, ?)
                """, (post_id, 'media_fixed', f'Fixed {len(media_files)} media files'))
                
                conn.commit()
                conn.close()
                
                print(f"✅ תוקן פוסט {post_id} - {len(media_files)} קבצי מדיה")
                return True
            else:
                print(f"❌ לא נמצא div.media ריק בפוסט {post_id}")
                return False
                
        except Exception as e:
            print(f"❌ שגיאה בתיקון פוסט {post_id}: {e}")
            return False
    
    def build_media_html(self, post_id: str, media_files: List[str]) -> str:
        """בניית HTML של מדיה"""
        media_html = '<div class="media">\n'
        media_html += '    <div class="media-item">\n'
        
        # קביעת סוג המדיה
        has_video = any(f.endswith(('.mp4', '.avi', '.mov', '.wmv')) for f in media_files)
        has_image = any(f.endswith(('.jpg', '.jpeg', '.png', '.gif', '.bmp')) for f in media_files)
        
        if has_video and has_image:
            media_html += '        <h3>📷📹 מדיה:</h3>\n'
        elif has_video:
            media_html += '        <h3>📹 סרטון:</h3>\n'
        else:
            media_html += '        <h3>📷 תמונה:</h3>\n'
        
        # הוספת קבצי המדיה
        for i, media_file in enumerate(media_files):
            if media_file.endswith(('.mp4', '.avi', '.mov', '.wmv')):
                # סרטון
                media_html += f'        <video controls style="max-width: 100%; height: auto; border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.1);{" margin-bottom: 10px;" if i < len(media_files) - 1 else ""}">\n'
                media_html += f'            <source src="../media/{post_id}/{media_file}" type="video/mp4">\n'
                media_html += '            הדפדפן שלך לא תומך בווידאו.\n'
                media_html += '        </video>\n'
            else:
                # תמונה
                media_html += f'        <img src="../media/{post_id}/{media_file}" alt="טיפול קוסמטי" style="max-width: 100%; height: auto; border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.1);{" margin-bottom: 10px;" if i < len(media_files) - 1 else ""}" onclick="openImageModal(this.src)">\n'
        
        media_html += '    </div>\n'
        media_html += '</div>'
        
        return media_html
    
    def fix_batch(self, limit: int = 15):
        """תיקון קבוצתי של פוסטים"""
        print(f"🔧 מתחיל תיקון קבוצתי - {limit} פוסטים")
        
        posts = self.get_posts_needing_fix(limit)
        
        if not posts:
            print("✅ אין פוסטים שצריכים תיקון")
            return
        
        print(f"📊 נמצאו {len(posts)} פוסטים שצריכים תיקון")
        
        fixed_count = 0
        for i, post in enumerate(posts, 1):
            print(f"\n--- פוסט {i}/{len(posts)}: {post['post_id']} ---")
            if self.fix_post_media(post['post_id']):
                fixed_count += 1
        
        print(f"\n✅ תיקון הושלם: {fixed_count}/{len(posts)} פוסטים תוקנו")
        self.print_summary()

def main():
    """פונקציה ראשית"""
    print("🚀 מנהל פוסטים - מערכת ניהול ותיקון")
    print("="*50)
    
    manager = PostManager()
    
    # סריקת כל הפוסטים
    manager.scan_all_posts()
    
    # תיקון קבוצתי
    manager.fix_batch(15)

if __name__ == "__main__":
    main()
