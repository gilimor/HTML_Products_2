#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
ניקוי סופי של כל ההזכרות לתאילנד
"""

import os
import re

def final_cleanup_file(file_path):
    """ניקוי סופי של קובץ יחיד"""
    if not os.path.exists(file_path):
        return False
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # החלפות מקיפות יותר
        additional_replacements = [
            # ביטויים נוספים שעלולים להשאר
            (r'חוכמה תאילנדית', 'חוכמה עתיקה'),
            (r'תרבות תאילנדית', 'תרבות עתיקה'),
            (r'מסורת תאילנדית', 'מסורת עתיקה'),
            (r'ידע תאילנדי', 'ידע עתיק'),
            (r'רפואה תאילנדית', 'רפואה טבעית'),
            (r'עיסוי תאילנדי', 'עיסוי טבעי'),
            (r'שיטה תאילנדית', 'שיטה טבעית'),
            (r'נוסחה תאילנדית', 'נוסחה טבעית'),
            
            # ביטויים ספציפיים לערים
            (r'מבנגקוק', 'טבעי'),
            (r'בבנגקוק', 'בטבע'),
            (r'צ\'אנג מאי', 'טיפוח טבעי'),
            (r'פאי תאילנד', 'פאי'),
            (r'קראבי תאילנד', 'קראבי'),
            
            # משפטים כלליים
            (r'ברחוב קטן בבנגקוק', 'במקום רחוק'),
            (r'ג\'ונגל התאילנדי', 'הג\'ונגל'),
            (r'כפר תאילנדי', 'כפר מרוחק'),
            
            # עוד ביטויים שיכולים להשאר
            (r'בתאילנד נראות', 'נראות'),
            (r'תאילנד מסתירות', 'מסתירות'),
            (r'תאילנד להיראות', 'להיראות'),
        ]
        
        # החלפה של כל הביטויים
        for old, new in additional_replacements:
            content = re.sub(old, new, content, flags=re.IGNORECASE)
        
        # החלפת מילה בודדת "תאילנד" שעלולה להשאר
        content = re.sub(r'\bתאילנד\b', 'טבע', content)
        
        # שמירת הקובץ
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return True
        
    except Exception as e:
        print(f"❌ שגיאה בתיקון {file_path}: {e}")
        return False

def main():
    """ניקוי סופי של כל השבועות"""
    print("🧹 מבצע ניקוי סופי של הזכרות תאילנד...")
    
    successful_fixes = 0
    total_files = 0
    
    # ניקוי כל השבועות
    for week in range(1, 27):
        file_path = f"dist/he/marketing-weeks/week-{week}.html"
        total_files += 1
        
        if final_cleanup_file(file_path):
            successful_fixes += 1
            print(f"✅ שבוע {week} נוקה")
        else:
            print(f"❌ שבוע {week} נכשל")
    
    print(f"\n🎉 ניקוי סופי הושלם!")
    print(f"✅ קבצים שנוקו: {successful_fixes}/{total_files}")

if __name__ == "__main__":
    main()


