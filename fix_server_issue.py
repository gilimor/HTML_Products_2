#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
תיקון בעיית השרת
"""

import os
import sys

def fix_server_issue():
    print("🔧 תיקון בעיית השרת")
    print("=" * 30)
    
    # בדיקת Python
    print(f"🐍 Python version: {sys.version}")
    print(f"📁 Current directory: {os.getcwd()}")
    
    # בדיקת קבצים
    files_to_check = [
        "start_blog_server.py",
        "dist",
        "dist/he",
        "dist/he/index.html",
        "dist/blog",
        "dist/blog/index.html"
    ]
    
    print("\n📁 בדיקת קבצים:")
    for file_path in files_to_check:
        if os.path.exists(file_path):
            print(f"   ✅ {file_path}")
        else:
            print(f"   ❌ {file_path}")
    
    # בדיקת תיקיית dist
    if os.path.exists("dist"):
        print(f"\n📊 תוכן תיקיית dist:")
        try:
            for item in os.listdir("dist"):
                item_path = os.path.join("dist", item)
                if os.path.isdir(item_path):
                    print(f"   📁 {item}/")
                else:
                    print(f"   📄 {item}")
        except Exception as e:
            print(f"   ❌ שגיאה: {e}")
    
    # בדיקת תיקיית blog
    if os.path.exists("dist/blog"):
        print(f"\n📊 תוכן תיקיית blog:")
        try:
            for item in os.listdir("dist/blog"):
                item_path = os.path.join("dist/blog", item)
                if os.path.isdir(item_path):
                    print(f"   📁 {item}/")
                else:
                    print(f"   📄 {item}")
        except Exception as e:
            print(f"   ❌ שגיאה: {e}")
    
    print("\n✅ בדיקה הושלמה")

if __name__ == "__main__":
    fix_server_issue()
