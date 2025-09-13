#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
שדרוג כל השבועות 3-26 עם תוכן מגנטי בסגנון לימור שקד
מבוסס על ניתוח מקיף של הפייסבוק המקצועי שלה
"""

import os
import re
from limor_extended_content_database import LimorPostGenerator, WEEKLY_TOPICS

def upgrade_week_file(week_number, topics):
    """משדרג קובץ שבוע עם תוכן מגנטי"""
    file_path = f"dist/he/marketing-weeks/week-{week_number}.html"
    
    if not os.path.exists(file_path):
        print(f"קובץ {file_path} לא נמצא!")
        return False
    
    generator = LimorPostGenerator()
    
    # קורא את הקובץ
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # משדרג כל פוסט
    for i, topic in enumerate(topics, 1):
        day_number = (week_number - 1) * 7 + i
        
        # יוצר פוסט חדש
        if i == 1:  # יום ראשון - חינוכי
            new_post = generator.generate_educational_post(topic, day_number)
        elif i == 2:  # יום שני - מוצר
            new_post = generator.generate_product_post(topic, "serum_focus", day_number)
        elif i == 3:  # יום שלישי - חינוכי
            new_post = generator.generate_educational_post(topic, day_number)
        elif i == 4:  # יום רביעי - מוצר
            new_post = generator.generate_product_post(topic, "cleanser_focus", day_number)
        elif i == 5:  # יום חמישי - תוצאות
            new_post = generator.generate_results_post(day_number)
        elif i == 6:  # יום שישי - אישי
            new_post = generator.generate_personal_post(day_number)
        else:  # יום שבת - מוצר
            new_post = generator.generate_product_post(topic, "moisturizer_focus", day_number)
        
        # מוצא את הפוסט הקיים ומחליף אותו
        post_pattern = rf'<div class="post-text">.*?</div>'
        posts = re.findall(post_pattern, content, re.DOTALL)
        
        if i <= len(posts):
            # מחליף את הפוסט ה-i
            old_post = posts[i-1]
            new_post_html = f'<div class="post-text">{new_post}</div>'
            content = content.replace(old_post, new_post_html, 1)
            print(f"שדרגתי יום {day_number} - {topic}")
        else:
            print(f"לא נמצא פוסט ליום {day_number}")
    
    # שומר את הקובץ המעודכן
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"שדרגתי בהצלחה את שבוע {week_number}")
    return True

def main():
    """משדרג את כל השבועות 3-26"""
    print("מתחיל שדרוג כל השבועות 3-26 עם תוכן מגנטי בסגנון לימור שקד...")
    
    success_count = 0
    total_weeks = 0
    
    for week_num in range(3, 27):
        if week_num in WEEKLY_TOPICS:
            topics = WEEKLY_TOPICS[f"week_{week_num}"]
            total_weeks += 1
            
            print(f"\nמשדרג שבוע {week_num}...")
            if upgrade_week_file(week_num, topics):
                success_count += 1
            else:
                print(f"שגיאה בשדרוג שבוע {week_num}")
    
    print(f"\nסיכום:")
    print(f"שדרגתי {success_count} מתוך {total_weeks} שבועות")
    print(f"סך הכל {success_count * 7} פוסטים שודרגו!")
    
    if success_count == total_weeks:
        print("🎉 כל השבועות שודרגו בהצלחה!")
    else:
        print("⚠️  חלק מהשבועות לא שודרגו - בדוק את השגיאות")

if __name__ == "__main__":
    main()


