#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
שרת פשוט לבדיקה
"""

import http.server
import socketserver
import webbrowser
import os
import time

def start_simple_server():
    print("🚀 מפעיל שרת פשוט...")
    
    # בדיקת תיקיית dist
    if not os.path.exists("dist"):
        print("❌ תיקיית dist לא קיימת")
        return False
    
    # שינוי לתיקיית dist
    os.chdir("dist")
    print(f"📁 עובד מתיקייה: {os.getcwd()}")
    
    # יצירת שרת
    PORT = 8000
    
    try:
        with socketserver.TCPServer(("", PORT), http.server.SimpleHTTPRequestHandler) as httpd:
            print(f"🌟 שרת פעיל על פורט {PORT}")
            print(f"🌐 פתח בדפדפן: http://localhost:{PORT}/he/index.html")
            print("🛑 לחץ Ctrl+C לעצירה")
            
            # פתיחת דפדפן
            webbrowser.open(f'http://localhost:{PORT}/he/index.html')
            
            # הפעלת שרת
            httpd.serve_forever()
            
    except KeyboardInterrupt:
        print("\n🛑 שרת נעצר")
        return True
    except Exception as e:
        print(f"❌ שגיאה: {e}")
        return False

if __name__ == "__main__":
    start_simple_server()
