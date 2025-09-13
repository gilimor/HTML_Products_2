#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
from pathlib import Path

def remove_double_fb_files():
    """מוחק קבצים עם fb_fb_ (כפול)"""
    
    print("🧹 מוחק קבצים עם fb_fb_ (כפול)...")
    
    posts_dir = Path("dist/blog/posts")
    
    # מוצא קבצים עם fb_fb_
    double_files = list(posts_dir.glob("fb_fb_*.html"))
    
    print(f"נמצאו {len(double_files)} קבצים עם fb_fb_")
    
    # מוחק את הקבצים הכפולים
    deleted_count = 0
    for file_path in double_files:
        try:
            file_path.unlink()
            deleted_count += 1
            if deleted_count % 100 == 0:
                print(f"נמחקו {deleted_count} קבצים...")
        except Exception as e:
            print(f"❌ שגיאה במחיקת {file_path}: {e}")
    
    print(f"✅ נמחקו {deleted_count} קבצים כפולים")
    
    # בודק כמה קבצים נשארו
    remaining_files = list(posts_dir.glob("fb_*.html"))
    print(f"📊 נשארו {len(remaining_files)} קבצי פוסטים")
    
    return len(remaining_files)

def main():
    print("🧹 מחיקת קבצים כפולים")
    print("=" * 40)
    
    remaining_count = remove_double_fb_files()
    
    print(f"\n🎉 סיום מחיקה!")
    print(f"📊 נשארו {remaining_count} פוסטים ייחודיים")
    print("🌐 הבלוג זמין ב: http://localhost:8000/blog/index.html")

if __name__ == "__main__":
    main()


