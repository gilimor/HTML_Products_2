#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
בדיקת שרת פשוטה
"""

import os
import sys

def test_server():
    print("🔍 בדיקת שרת")
    print("=" * 30)
    
    # בדיקת תיקיות
    print("📁 בדיקת תיקיות:")
    
    dist_dir = "dist"
    if os.path.exists(dist_dir):
        print(f"   ✅ {dist_dir} קיים")
    else:
        print(f"   ❌ {dist_dir} לא קיים")
        return False
    
    he_dir = os.path.join(dist_dir, "he")
    if os.path.exists(he_dir):
        print(f"   ✅ {he_dir} קיים")
    else:
        print(f"   ❌ {he_dir} לא קיים")
        return False
    
    he_index = os.path.join(he_dir, "index.html")
    if os.path.exists(he_index):
        print(f"   ✅ {he_index} קיים")
    else:
        print(f"   ❌ {he_index} לא קיים")
        return False
    
    # בדיקת בלוג
    print("\n📝 בדיקת בלוג:")
    
    blog_dir = "dist/blog"
    if os.path.exists(blog_dir):
        print(f"   ✅ {blog_dir} קיים")
        
        blog_index = os.path.join(blog_dir, "index.html")
        if os.path.exists(blog_index):
            print(f"   ✅ {blog_index} קיים")
        else:
            print(f"   ❌ {blog_index} לא קיים")
    else:
        print(f"   ❌ {blog_dir} לא קיים")
    
    # בדיקת קבצי פוסטים
    posts_dir = os.path.join(blog_dir, "posts")
    if os.path.exists(posts_dir):
        html_files = [f for f in os.listdir(posts_dir) if f.endswith('.html')]
        print(f"   ✅ {len(html_files)} קבצי פוסטים")
    else:
        print(f"   ❌ {posts_dir} לא קיים")
    
    print("\n✅ בדיקה הושלמה")
    return True

if __name__ == "__main__":
    test_server()
