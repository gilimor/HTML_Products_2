#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sqlite3
import json
from pathlib import Path

def create_win_api():
    """יוצר API לניהול פוסטים שהועלו לאתר WIN"""
    
    print("🌐 יוצר API לניהול אתר WIN...")
    
    # יוצר תיקיית API
    api_dir = Path("dist/blog/api")
    api_dir.mkdir(exist_ok=True)
    
    # יוצר API endpoints
    create_mark_uploaded_api()
    create_add_win_url_api()
    create_win_status_api()
    create_win_posts_api()
    create_add_win_post_api()
    create_update_win_post_api()
    create_delete_win_post_api()
    
    print("✅ API נוצר בהצלחה!")

def create_mark_uploaded_api():
    """יוצר API לסימון פוסט כעלה לאתר WIN"""
    
    html_content = """<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>API - סימון פוסט כעלה</title>
</head>
<body>
    <script>
        // API endpoint לסימון פוסט כעלה לאתר WIN
        if (window.location.search) {
            const params = new URLSearchParams(window.location.search);
            const postId = params.get('post_id');
            
            if (postId) {
                // שומר בבסיס הנתונים
                fetch('mark-uploaded-handler.py', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({post_id: postId})
                })
                .then(response => response.json())
                .then(data => {
                    document.body.innerHTML = '<h1>✅ פוסט סומן כעלה לאתר WIN!</h1>';
                });
            }
        }
    </script>
</body>
</html>"""
    
    with open("dist/blog/api/mark-uploaded.html", 'w', encoding='utf-8') as f:
        f.write(html_content)

def create_add_win_url_api():
    """יוצר API להוספת קישור לאתר WIN"""
    
    html_content = """<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>API - הוספת קישור WIN</title>
</head>
<body>
    <script>
        // API endpoint להוספת קישור לאתר WIN
        if (window.location.search) {
            const params = new URLSearchParams(window.location.search);
            const postId = params.get('post_id');
            const winUrl = params.get('win_url');
            
            if (postId && winUrl) {
                // שומר בבסיס הנתונים
                fetch('add-win-url-handler.py', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({post_id: postId, win_url: winUrl})
                })
                .then(response => response.json())
                .then(data => {
                    document.body.innerHTML = '<h1>✅ קישור נוסף בהצלחה!</h1>';
                });
            }
        }
    </script>
</body>
</html>"""
    
    with open("dist/blog/api/add-win-url.html", 'w', encoding='utf-8') as f:
        f.write(html_content)

def create_win_status_api():
    """יוצר API לבדיקת סטטוס פוסט"""
    
    html_content = """<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>API - סטטוס פוסט</title>
</head>
<body>
    <script>
        // API endpoint לבדיקת סטטוס פוסט
        if (window.location.search) {
            const params = new URLSearchParams(window.location.search);
            const postId = params.get('post_id');
            
            if (postId) {
                // מביא מהבסיס נתונים
                fetch('win-status-handler.py?post_id=' + postId)
                .then(response => response.json())
                .then(data => {
                    document.body.innerHTML = `
                        <h1>📊 סטטוס פוסט ${postId}</h1>
                        <p>סטטוס: ${data.status || 'לא עודכן'}</p>
                        <p>קישור: ${data.win_url || 'לא נוסף'}</p>
                        <p>תאריך: ${data.uploaded_date || 'לא עודכן'}</p>
                    `;
                });
            }
        }
    </script>
</body>
</html>"""
    
    with open("dist/blog/api/win-status.html", 'w', encoding='utf-8') as f:
        f.write(html_content)

def create_win_posts_api():
    """יוצר API לרשימת פוסטים שהועלו לאתר WIN"""
    
    html_content = """<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>API - רשימת פוסטים WIN</title>
</head>
<body>
    <script>
        // API endpoint לרשימת פוסטים שהועלו לאתר WIN
        fetch('win-posts-handler.py')
        .then(response => response.json())
        .then(data => {
            let html = '<h1>📊 רשימת פוסטים שהועלו לאתר WIN</h1>';
            data.forEach(post => {
                html += `
                    <div style="border: 1px solid #ddd; margin: 10px 0; padding: 10px;">
                        <h3>פוסט ${post.post_id}</h3>
                        <p>קישור: ${post.win_url || 'לא נוסף'}</p>
                        <p>תאריך: ${post.uploaded_date || 'לא עודכן'}</p>
                        <p>הערות: ${post.notes || 'אין'}</p>
                    </div>
                `;
            });
            document.body.innerHTML = html;
        });
    </script>
</body>
</html>"""
    
    with open("dist/blog/api/win-posts.html", 'w', encoding='utf-8') as f:
        f.write(html_content)

def create_add_win_post_api():
    """יוצר API להוספת פוסט חדש לאתר WIN"""
    
    html_content = """<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>API - הוספת פוסט WIN</title>
</head>
<body>
    <script>
        // API endpoint להוספת פוסט חדש לאתר WIN
        if (window.location.search) {
            const params = new URLSearchParams(window.location.search);
            const postId = params.get('post_id');
            const winUrl = params.get('win_url');
            const notes = params.get('notes');
            
            if (postId) {
                // שומר בבסיס הנתונים
                fetch('add-win-post-handler.py', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({
                        post_id: postId,
                        win_url: winUrl,
                        notes: notes
                    })
                })
                .then(response => response.json())
                .then(data => {
                    document.body.innerHTML = '<h1>✅ פוסט נוסף בהצלחה!</h1>';
                });
            }
        }
    </script>
</body>
</html>"""
    
    with open("dist/blog/api/add-win-post.html", 'w', encoding='utf-8') as f:
        f.write(html_content)

def create_update_win_post_api():
    """יוצר API לעדכון פוסט WIN"""
    
    html_content = """<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>API - עדכון פוסט WIN</title>
</head>
<body>
    <script>
        // API endpoint לעדכון פוסט WIN
        if (window.location.search) {
            const params = new URLSearchParams(window.location.search);
            const postId = params.get('post_id');
            const winUrl = params.get('win_url');
            
            if (postId && winUrl) {
                // מעדכן בבסיס הנתונים
                fetch('update-win-post-handler.py', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({
                        post_id: postId,
                        win_url: winUrl
                    })
                })
                .then(response => response.json())
                .then(data => {
                    document.body.innerHTML = '<h1>✅ פוסט עודכן בהצלחה!</h1>';
                });
            }
        }
    </script>
</body>
</html>"""
    
    with open("dist/blog/api/update-win-post.html", 'w', encoding='utf-8') as f:
        f.write(html_content)

def create_delete_win_post_api():
    """יוצר API למחיקת פוסט WIN"""
    
    html_content = """<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>API - מחיקת פוסט WIN</title>
</head>
<body>
    <script>
        // API endpoint למחיקת פוסט WIN
        if (window.location.search) {
            const params = new URLSearchParams(window.location.search);
            const postId = params.get('post_id');
            
            if (postId) {
                // מוחק מבסיס הנתונים
                fetch('delete-win-post-handler.py', {
                    method: 'POST',
                    headers: {'Content-Type': 'application/json'},
                    body: JSON.stringify({post_id: postId})
                })
                .then(response => response.json())
                .then(data => {
                    document.body.innerHTML = '<h1>✅ פוסט נמחק בהצלחה!</h1>';
                });
            }
        }
    </script>
</body>
</html>"""
    
    with open("dist/blog/api/delete-win-post.html", 'w', encoding='utf-8') as f:
        f.write(html_content)

def main():
    print("🌐 יצירת API לניהול אתר WIN")
    print("=" * 40)
    
    create_win_api()
    
    print("\n🎉 API נוצר בהצלחה!")
    print("🌐 API זמין ב: http://localhost:8000/blog/api/")

if __name__ == "__main__":
    main()


