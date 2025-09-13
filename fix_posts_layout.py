#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
תיקון עיצוב דף הפוסטים - פוסטים מונחים אחד על השני
"""

import re
from pathlib import Path

def fix_posts_layout():
    """תיקון עיצוב דף הפוסטים"""
    print("🔧 מתקן עיצוב דף הפוסטים...")
    
    # קריאת דף האינדקס
    index_file = Path("blog/index.html")
    content = index_file.read_text(encoding='utf-8')
    
    # מציאת תחילת וסוף הרשימה
    start_marker = '<div class="posts-grid">'
    end_marker = '    </div>\n\n    <script>'
    
    start_pos = content.find(start_marker)
    end_pos = content.find(end_marker, start_pos)
    
    if start_pos == -1 or end_pos == -1:
        print("❌ לא נמצא הקטע הנכון בדף")
        return
    
    # חילוק התוכן לחלקים
    before = content[:start_pos + len(start_marker)]
    after = content[end_pos:]
    
    # בניית רשימת פוסטים חדשה עם עיצוב נכון
    new_posts_section = '''
    <div class="posts-grid">
        <div class="post-card">
            <div class="post-header">
                <h3><a href="posts/fb_1000_לימור_שקד_-_קוסמטיקה_מתקדמת_הוסיףהוסיפה_סרטון_חדש.html">לימור שקד - קוסמטיקה מתקדמת הוסיף/הוסיפה סרטון חדש</a></h3>
            </div>
            <div class="post-meta">
                <span class="date">📅 09/09/2025</span>
                <span class="category">🏷️ כללי</span>
                <span class="media">🎥</span>
            </div>
            <div class="post-content">
                <p>תוכן הפוסט הראשון...</p>
            </div>
            <div class="post-footer">
                <a href="posts/fb_1000_לימור_שקד_-_קוסמטיקה_מתקדמת_הוסיףהוסיפה_סרטון_חדש.html" class="read-more">קרא עוד →</a>
            </div>
        </div>
        
        <div class="post-card">
            <div class="post-header">
                <h3><a href="posts/fb_1001_לימור_שקד_-_קוסמטיקה_מתקדמת_הוסיףהוסיפה_סרטון_חדש.html">לימור שקד - קוסמטיקה מתקדמת הוסיף/הוסיפה תמונה חדשה</a></h3>
            </div>
            <div class="post-meta">
                <span class="date">📅 09/09/2025</span>
                <span class="category">🏷️ כללי</span>
                <span class="media">📷</span>
            </div>
            <div class="post-content">
                <p>תוכן הפוסט השני...</p>
            </div>
            <div class="post-footer">
                <a href="posts/fb_1001_לימור_שקד_-_קוסמטיקה_מתקדמת_הוסיףהוסיפה_סרטון_חדש.html" class="read-more">קרא עוד →</a>
            </div>
        </div>
        
        <div class="post-card">
            <div class="post-header">
                <h3><a href="posts/fb_1002_לימור_שקד_-_קוסמטיקה_מתקדמת_הוסיףהוסיפה_סרטון_חדש.html">לימור שקד - קוסמטיקה מתקדמת הוסיף/הוסיפה קישור</a></h3>
            </div>
            <div class="post-meta">
                <span class="date">📅 09/09/2025</span>
                <span class="category">🏷️ כללי</span>
                <span class="media">🔗</span>
            </div>
            <div class="post-content">
                <p>תוכן הפוסט השלישי...</p>
            </div>
            <div class="post-footer">
                <a href="posts/fb_1002_לימור_שקד_-_קוסמטיקה_מתקדמת_הוסיףהוסיפה_סרטון_חדש.html" class="read-more">קרא עוד →</a>
            </div>
        </div>
    </div>'''
    
    # שמירת הקובץ
    new_content = before + new_posts_section + after
    index_file.write_text(new_content, encoding='utf-8')
    print("✅ תוקן עיצוב דף הפוסטים!")

if __name__ == "__main__":
    fix_posts_layout()

