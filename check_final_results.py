#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
בדיקת התוצאות הסופיות של תיקון המדיות
"""

import glob

def check_final_results():
    print("🔍 בדיקת התוצאות הסופיות של תיקון המדיות")
    print("=" * 50)
    
    # קריאת כל קבצי HTML
    html_files = glob.glob("dist/blog/posts/*.html")
    print(f"📁 סך הכל קבצי HTML: {len(html_files)}")
    
    # ספירת פוסטים עם מדיה עובדת
    working_media = 0
    empty_media = 0
    no_media = 0
    
    for html_file in html_files:
        try:
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            if '<div class="media-item">' in content:
                working_media += 1
            elif '<div class="media"></div>' in content:
                empty_media += 1
            else:
                no_media += 1
                
        except Exception as e:
            print(f"❌ שגיאה בקריאת {html_file}: {e}")
    
    print(f"\n📊 תוצאות:")
    print(f"   • פוסטים עם מדיה עובדת: {working_media}")
    print(f"   • פוסטים עם div.media ריק: {empty_media}")
    print(f"   • פוסטים ללא מדיה כלל: {no_media}")
    print(f"   • סך הכל: {working_media + empty_media + no_media}")
    
    # בדיקת דוגמאות פוסטים עם מדיה עובדת
    print(f"\n🔍 דוגמאות פוסטים עם מדיה עובדת:")
    count = 0
    for html_file in html_files:
        try:
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            if '<div class="media-item">' in content:
                filename = html_file.split('\\')[-1]
                print(f"   {count + 1}. {filename}")
                count += 1
                if count >= 5:
                    break
        except Exception as e:
            continue
    
    if count == 0:
        print("   ❌ לא נמצאו פוסטים עם מדיה עובדת")
    elif count < 5:
        print(f"   ✅ נמצאו {count} פוסטים עם מדיה עובדת")
    else:
        print(f"   ✅ נמצאו לפחות 5 פוסטים עם מדיה עובדת")

if __name__ == "__main__":
    check_final_results()
