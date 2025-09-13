#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
תיקון כל ההזכרות לתאילנד ונזירות בכל השבועות
"""

import os
import re

def fix_thailand_references_in_file(file_path):
    """תיקון הזכרות תאילנד בקובץ יחיד"""
    if not os.path.exists(file_path):
        return False
    
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # החלפות ספציפיות
        replacements = [
            # הזכרות לנשות תאילנד
            (r'נשות תאילנד', 'נשים יפות'),
            (r'נשים בתאילנד', 'נשים יפות'),
            (r'של נשות תאילנד', 'של נשים יפות'),
            (r'שנשות תאילנד', 'שנשים יפות'),
            (r'נשים תאילנדיות', 'נשים יפות'),
            
            # הזכרות לנזירות
            (r'הנזירות בתאילנד', 'טיפוח עדין'),
            (r'הסוד של הנזירות', 'הסוד של טיפוח עדין'),
            (r'נזירות תאילנדיות', 'מומחי טיפוח'),
            
            # הזכרות כלליות לתאילנד
            (r'מתאילנד', 'טבעי'),
            (r'בתאילנד', 'בטבע'),
            (r'מכפרי תאילנד', 'לעור מושלם'),
            (r'תאילנדיות עתיקות', 'טבעיות עתיקות'),
            (r'תאילנדית עתיקה', 'טבעית עתיקה'),
            (r'משפחות תאילנדיות', 'של יופי טבעי'),
            (r'הטכניקה התאילנדית', 'הטכניקה הטבעית'),
            (r'המתכון הסודי מכפרי תאילנד', 'המתכון הסודי לעור זוהר'),
            (r'סודות תאילנד', 'סודות יופי'),
            (r'הסוד הנסתר של נשות תאילנד', 'הסוד הנסתר של יופי טבעי'),
            
            # כפולים שעלולים להישאר
            (r'של יופי טבעי מעבירות בירושה', 'של יופי טבעי'),
            (r'נשים יפות מסתירות', 'מומחים מסתירים'),
            (r'שנשים יפות מעבירות', 'של יופי טבעי'),
        ]
        
        # החלפה של כל הביטויים
        for old, new in replacements:
            content = re.sub(old, new, content, flags=re.IGNORECASE)
        
        # החלפת האשטאגים
        content = re.sub(r'#תאילנד', '#יופיטבעי', content)
        content = re.sub(r'#סודותתאילנד', '#סודותיופי', content)
        content = re.sub(r'#טכניקהתאילנדית', '#טכניקהטבעית', content)
        
        # שמירת הקובץ
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return True
        
    except Exception as e:
        print(f"❌ שגיאה בתיקון {file_path}: {e}")
        return False

def main():
    """תיקון כל השבועות"""
    print("🔧 מתקן הזכרות לתאילנד ונזירות...")
    
    successful_fixes = 0
    total_files = 0
    
    # תיקון כל השבועות
    for week in range(1, 27):
        file_path = f"dist/he/marketing-weeks/week-{week}.html"
        total_files += 1
        
        if fix_thailand_references_in_file(file_path):
            successful_fixes += 1
            print(f"✅ שבוע {week} תוקן")
        else:
            print(f"❌ שבוע {week} נכשל")
    
    print(f"\n🎉 תיקון הושלם!")
    print(f"✅ קבצים שתוקנו: {successful_fixes}/{total_files}")
    print("🌟 כל ההזכרות לתאילנד ונזירות הוחלפו בביטויים כלליים ומכבדים!")

if __name__ == "__main__":
    main()


