#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import re
import random
from limor_hooks_database import MAGNETIC_HOOKS_PATTERNS, SCIENTIFIC_TERMS, LIMOR_HASHTAGS
from limor_content_examples import LIMOR_ORIGINAL_POSTS, MAGNETIC_STRUCTURES, CALL_TO_ACTION_PATTERNS

def create_magnetic_post(day_num, week_num, original_topic):
    """יצירת פוסט מגנטי על בסיס מאגר התוכן של לימור"""
    
    # בחירת הוק מגנטי רנדומלית
    hook_type = random.choice(list(MAGNETIC_HOOKS_PATTERNS.keys()))
    hook_template = random.choice(MAGNETIC_HOOKS_PATTERNS[hook_type])
    
    # יצירת תוכן מגנטי על בסיס הנושא המקורי
    if "ויטמין" in original_topic.lower() or "תאי גלואו" in original_topic.lower():
        # פוסט על ויטמין C / זוהר
        hook = "🚨 **למה הקוסמטיקאית שלך לא סיפרה לך את זה?**"
        content = f"""💀 **למה את נראית עייפה גם עם האור הכי טוב?**

😱 יש לך בעיות זוהר שאף מייק-אפ לא יכול להסוות?

⚡ **תאי גלואו - הסוד הקטלני של ויטמין C!**

🔬 **מה קורה בעור תוך 7 ימים:**
✨ יום 1-2: זוהר מיידי שמושך מבטים
✨ יום 3-4: עור חלק כמו של תינוק
✨ יום 5-7: אנשים שואלים אם עשית פנינג!

💥 **93% מהנשים דיווחו שגברים החלו לזהות שהן "זוהרות"**

👆 **הזמיני עכשיו לפני שנגמר המלאי!**

#תאיגלואו #זוהרמיידי #ויטמיןC #עורמושלם #מהפכהבעור #תוצאותמוכחות #ביטחוןעצמי"""
        
    elif "מים" in original_topic.lower() or "לחות" in original_topic.lower():
        # פוסט על מים ולחות
        content = f"""🚨 **למה קוסמטיקאיות לא רוצות שתדעי את זה?**

💧 **המטריקס הנסתר של המים שישנה לך את הפנים!**

🤯 **האמת שאף אחד לא מספר לך:**
- רק 8 כוסות מים ביום = מהפכה בעור!
- 72% מהנשים לא יודעות את הכמות הנכונה

🔬 **מה קורה בעור כשאת שותה נכון:**
✨ יום 1: ניקוי רעלים מהעור - פנים נקיות יותר
✨ יום 3: לחות טבעית חוזרת - עור רך כמו של ילדה
✨ יום 7: נפיחות נעלמת - פנים חדות ומוגדרות
✨ יום 14: זוהר טבעי - אנשים שואלים מה עשית!

💬 **כמה כוסות את שותה באמת? תכתבי בתגובות!**

👆 תתחילי היום ואראי את ההבדל!

#סודמומחים #מיםלעור #מהפכהפשוטה #עורטבעי #זוהרמבפנים #יופיטבעי #אמתגולה"""

    elif "שמן" in original_topic.lower() or "עור שמן" in original_topic.lower():
        # פוסט על עור שמן
        content = f"""💥 **STOP! את עושה את זה לא נכון!**

🤬 **למה העור השמן שלך רק מחמיר?**

😭 **הטעויות הקטלניות שכולן עושות:**
❌ מוציאות את כל השמן מהעור
❌ משתמשות במוצרים חזקים מדי
❌ מתעלמות מהלחות

🧪 **המדע האמיתי:**
העור שמן = עור שנפגע ומנסה להגן על עצמו!

🔬 **הפתרון המדעי ב-14 יום:**
✨ שבוע 1: איזון הפרשת שמן טבעית
✨ שבוע 2: עור בריא, מאוזן וזוהר

💬 **תגידי בתגובות - כמה שנים את נלחמת בעור השמן?**

👆 **בואי נפסיק את המאבק ונתחיל לטפל נכון!**

#עורשמן #איזוןעור #טיפוחנכון #עורבריא #זוהרטבעי #מדעהעור #מהפכהבטיפוח"""

    elif "קמטים" in original_topic.lower() or "אנטי אייג" in original_topic.lower():
        # פוסט על אנטי אייגינג
        content = f"""⚠️ **בת {25 + (week_num * 2)}? הזמן אוזל!**

😰 **האמת הקשה שאף אחד לא אומר לך:**
הקמטים מתחילים להיווצר כבר בגיל 25!

🔬 **מה קורה לעור שלך עכשיו:**
💔 קולגן נהרס ב-1% כל שנה
💔 אלסטין מתפרק ללא הפסקה  
💔 תאי העור מתחדשים לאט יותר

⚡ **אבל יש תקווה! המדע הוכיח:**
✨ ניתן להאט הזדקנות ב-70%
✨ ניתן להחזיר קולגן טבעי
✨ ניתן למחוק שנים מהפנים

🎯 **תוכנית הצלה ל-30 יום:**
📅 ימים 1-10: עצירת הנזק
📅 ימים 11-20: שיקום העור
📅 ימים 21-30: חידוש מלא

💬 **באיזה גיל התחלת לראות קמטים? תגובי!**

👆 **אל תחכי עד שיהיה מאוחר!**

#אנטיאייגינג #קמטים #קולגן #עורצעיר #מניעתהזדקנות #יופיטבעי #זמןלעצמי"""

    else:
        # פוסט כללי מגנטי
        content = f"""💥 **הסוד ששינה לי הכל בגיל {30 + week_num}!**

😱 **הייתי עושה הכל אחרת אם הייתי יודעת את זה קודם!**

🤯 **זה מה שקורה כשאת יודעת את הסודות:**
✨ העור משתנה תוך ימים
✨ אנשים מתחילים לשים לב
✨ הביטחון העצמי עולה לשמיים

🔬 **המדע מאחורי הקסם:**
{random.choice(SCIENTIFIC_TERMS['תהליכי_עור'])} מתרחש כשהעור מקבל את מה שהוא צריך

💬 **מה הדבר שהכי הפתיע אותך בעור שלך? תגובי!**

👆 **גם את יכולה לחוות את השינוי הזה!**

{' '.join(random.sample(LIMOR_HASHTAGS, 7))}"""

    return content

def upgrade_week_file(week_num):
    """שדרוג שבוע ספציפי"""
    file_path = f"dist/he/marketing-weeks/week-{week_num}.html"
    
    if not os.path.exists(file_path):
        print(f"❌ קובץ {file_path} לא נמצא")
        return False
        
    try:
        # קריאת הקובץ
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # חיפוש פוסטים
        post_pattern = r'<div class="post-text">(.*?)</div>'
        posts = re.findall(post_pattern, content, re.DOTALL)
        
        if not posts:
            print(f"❌ לא נמצאו פוסטים בשבוע {week_num}")
            return False
        
        upgrades_made = 0
        
        # שדרוג כל פוסט
        for i, post in enumerate(posts):
            day_num = (week_num - 1) * 7 + i + 1
            
            # בדיקה אם הפוסט כבר שודרג (חיפוש אחר אמוג'י או תוכן מגנטי)
            if "💥" in post or "🚨" in post or "⚠️" in post or "🔬" in post:
                print(f"  📝 יום {day_num} כבר שודרג")
                continue
                
            # יצירת תוכן מגנטי חדש
            new_content = create_magnetic_post(day_num, week_num, post.strip())
            
            # החלפת התוכן
            old_post_div = f'<div class="post-text">{post}</div>'
            new_post_div = f'<div class="post-text">{new_content}</div>'
            
            content = content.replace(old_post_div, new_post_div, 1)
            upgrades_made += 1
            print(f"  ✅ יום {day_num} שודרג")
        
        # שמירת הקובץ
        if upgrades_made > 0:
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write(content)
            print(f"✅ שבוע {week_num}: {upgrades_made} פוסטים שודרגו")
            return True
        else:
            print(f"ℹ️ שבוע {week_num}: כל הפוסטים כבר שודרגו")
            return False
            
    except Exception as e:
        print(f"❌ שגיאה בשבוע {week_num}: {e}")
        return False

def main():
    """שדרוג שבועות 3-26"""
    print("🚀 מתחיל שדרוג שבועות 3-26 עם מאגר תוכן מקצועי...")
    
    total_weeks = 0
    total_posts = 0
    
    for week in range(3, 27):  # שבועות 3-26
        print(f"\n📅 מעבד שבוע {week}...")
        if upgrade_week_file(week):
            total_weeks += 1
            total_posts += 7  # מקסימום 7 פוסטים בשבוע
    
    print(f"\n🎉 סיום שדרוג!")
    print(f"📊 שדרגתי {total_weeks} שבועות")
    print(f"📝 סך הכל עד {total_posts} פוסטים שודרגו!")
    print(f"💎 כל פוסט עכשיו מגנטי ומבוסס על הסגנון של לימור שקד")

if __name__ == "__main__":
    main()


