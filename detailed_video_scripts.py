#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
תסריטים מפורטים לוידיאו טיקטוק - לימור שקד
כל תסריט כולל הוראות צילום, עריכה, מוזיקה וזמנים מדויקים
"""

import random
from real_tiktok_viral_research import REAL_VIRAL_FORMATS, TRENDING_AUDIO, REAL_VIRAL_HASHTAGS

def create_detailed_video_script(day, week, theme):
    """יצירת תסריט מפורט לוידיאו טיקטוק"""
    
    # בחירת פורמט ויראלי אמיתי
    format_type = random.choice(list(REAL_VIRAL_FORMATS.keys()))
    format_data = REAL_VIRAL_FORMATS[format_type]
    
    # יצירת תסריט מפורט
    if format_type == "pov_skincare_routine":
        return create_pov_routine_script(day, week, theme)
    elif format_type == "skincare_mistakes_ranking":
        return create_mistakes_ranking_script(day, week, theme)
    elif format_type == "before_after_transformation":
        return create_transformation_script(day, week, theme)
    elif format_type == "skincare_hack_reveal":
        return create_hack_reveal_script(day, week, theme)
    elif format_type == "skincare_myth_busting":
        return create_myth_busting_script(day, week, theme)
    elif format_type == "skincare_ingredient_breakdown":
        return create_ingredient_breakdown_script(day, week, theme)
    elif format_type == "skincare_challenge":
        return create_challenge_script(day, week, theme)
    else:  # skincare_dupe_finding
        return create_dupe_finding_script(day, week, theme)

def create_pov_routine_script(day, week, theme):
    """תסריט POV שגרת טיפוח"""
    return {
        "day": day,
        "week": week,
        "theme": theme,
        "format": "POV Skincare Routine",
        "duration": "30 שניות",
        "audio": random.choice(TRENDING_AUDIO["skincare_routine"]),
        "hashtags": random.sample(REAL_VIRAL_HASHTAGS["general"], 5) + ["#לימורשקד"],
        
        "script": {
            "0-2s": {
                "visual": "לימור מסתכלת למצלמה",
                "text_overlay": "POV: איך אני עושה שגרת טיפוח",
                "audio": "התחלת המוזיקה",
                "camera": "זום קרוב על הפנים",
                "lighting": "תאורה טבעית, רכה"
            },
            "2-8s": {
                "visual": "לימור מנקה את הפנים עם קצף ניקוי",
                "text_overlay": "שלב 1: ניקוי עמוק",
                "audio": "מוזיקה מתגברת",
                "camera": "POV - נקודת מבט ראשונה",
                "lighting": "תאורה בהירה",
                "action": "תנועות עגולות עדינות"
            },
            "8-14s": {
                "visual": "מריחת טונר עם כותנה",
                "text_overlay": "שלב 2: איזון pH",
                "audio": "מוזיקה מתגברת",
                "camera": "זום על הידיים",
                "lighting": "תאורה טבעית",
                "action": "טפיחות עדינות"
            },
            "14-20s": {
                "visual": "מריחת סרום ויטמין C",
                "text_overlay": "שלב 3: זוהר מיידי",
                "audio": "שיא המוזיקה",
                "camera": "זום על הפנים",
                "lighting": "תאורה זוהרת",
                "action": "עיסוי עדין"
            },
            "20-26s": {
                "visual": "מריחת קרם לחות",
                "text_overlay": "שלב 4: לחות עמוקה",
                "audio": "מוזיקה מתגברת",
                "camera": "POV מלא",
                "lighting": "תאורה רכה",
                "action": "תנועות עגולות"
            },
            "26-30s": {
                "visual": "תוצאה - עור זוהר",
                "text_overlay": "תוצאה: עור מושלם!",
                "audio": "סיום המוזיקה",
                "camera": "זום קרוב על התוצאה",
                "lighting": "תאורה זוהרת",
                "action": "חיוך למצלמה"
            }
        },
        
        "production_notes": {
            "equipment": "טלפון עם מצלמה איכותית, תאורה טבעית",
            "editing": "מעברים מהירים, אפקטי זוהר על התוצאה",
            "text_style": "פונט גדול ובולט, צבע לבן עם צל",
            "music_timing": "התחלה רכה, שיא באמצע, סיום חזק"
        }
    }

def create_mistakes_ranking_script(day, week, theme):
    """תסריט דירוג טעויות"""
    return {
        "day": day,
        "week": week,
        "theme": theme,
        "format": "Skincare Mistakes Ranking",
        "duration": "30 שניות",
        "audio": random.choice(TRENDING_AUDIO["hacks_tips"]),
        "hashtags": random.sample(REAL_VIRAL_HASHTAGS["general"], 5) + ["#לימורשקד"],
        
        "script": {
            "0-3s": {
                "visual": "לימור מסתכלת למצלמה ברצינות",
                "text_overlay": "5 טעויות שאת עושה בטיפוח",
                "audio": "התחלת המוזיקה",
                "camera": "זום בינוני",
                "lighting": "תאורה בהירה"
            },
            "3-6s": {
                "visual": "לימור מראה טעות - שימוש במוצר חזק מדי",
                "text_overlay": "5. מוצרים חזקים מדי",
                "audio": "סאונד של X",
                "camera": "זום על המוצר",
                "lighting": "תאורה טבעית",
                "animation": "אנימציה של X גדול"
            },
            "6-9s": {
                "visual": "לימור מראה טעות - לא מנקה לפני שינה",
                "text_overlay": "4. לא מנקה לפני שינה",
                "audio": "סאונד של X",
                "camera": "זום על הפנים",
                "lighting": "תאורה רכה",
                "animation": "אנימציה של X גדול"
            },
            "9-12s": {
                "visual": "לימור מראה טעות - משתמשת בכמות מוגזמת",
                "text_overlay": "3. כמות מוגזמת",
                "audio": "סאונד של X",
                "camera": "זום על הידיים",
                "lighting": "תאורה בהירה",
                "animation": "אנימציה של X גדול"
            },
            "12-15s": {
                "visual": "לימור מראה טעות - לא משתמשת בקרם הגנה",
                "text_overlay": "2. בלי קרם הגנה",
                "audio": "סאונד של X",
                "camera": "זום על הפנים",
                "lighting": "תאורה טבעית",
                "animation": "אנימציה של X גדול"
            },
            "15-18s": {
                "visual": "לימור מראה טעות - לא מחכה בין שלבים",
                "text_overlay": "1. לא מחכה בין שלבים",
                "audio": "סאונד של X",
                "camera": "זום על הידיים",
                "lighting": "תאורה בהירה",
                "animation": "אנימציה של X גדול"
            },
            "18-25s": {
                "visual": "לימור מראה את הדרך הנכונה",
                "text_overlay": "הדרך הנכונה:",
                "audio": "מוזיקה מתגברת",
                "camera": "זום על הפנים",
                "lighting": "תאורה זוהרת",
                "action": "הדגמה של השימוש הנכון"
            },
            "25-30s": {
                "visual": "לימור מחייכת למצלמה",
                "text_overlay": "עקבו לעוד טיפים!",
                "audio": "סיום המוזיקה",
                "camera": "זום קרוב על הפנים",
                "lighting": "תאורה רכה",
                "action": "חיוך רחב"
            }
        },
        
        "production_notes": {
            "equipment": "טלפון עם מצלמה איכותית, תאורה טבעית",
            "editing": "מעברים מהירים, אנימציות של X, אפקטי זוהר",
            "text_style": "פונט גדול ובולט, צבע אדום ל-X, ירוק ל-✓",
            "music_timing": "התחלה רכה, שיא בטעויות, סיום חזק"
        }
    }

def create_transformation_script(day, week, theme):
    """תסריט לפני ואחרי"""
    return {
        "day": day,
        "week": week,
        "theme": theme,
        "format": "Before After Transformation",
        "duration": "30 שניות",
        "audio": random.choice(TRENDING_AUDIO["transformation"]),
        "hashtags": random.sample(REAL_VIRAL_HASHTAGS["transformation"], 5) + ["#לימורשקד"],
        
        "script": {
            "0-3s": {
                "visual": "תמונה סטטית - עור לפני טיפול",
                "text_overlay": "לפני",
                "audio": "התחלת המוזיקה",
                "camera": "זום קרוב על הפנים",
                "lighting": "תאורה טבעית",
                "effect": "פילטר רך"
            },
            "3-6s": {
                "visual": "תמונה סטטית - עור אחרי טיפול",
                "text_overlay": "אחרי 7 ימים",
                "audio": "מוזיקה מתגברת",
                "camera": "זום קרוב על הפנים",
                "lighting": "תאורה זוהרת",
                "effect": "פילטר זוהר"
            },
            "6-12s": {
                "visual": "תהליך הטיפול (מהיר)",
                "text_overlay": "תהליך הטיפול",
                "audio": "שיא המוזיקה",
                "camera": "POV - נקודת מבט ראשונה",
                "lighting": "תאורה בהירה",
                "action": "תנועות מהירות"
            },
            "12-18s": {
                "visual": "תוצאה עם אפקטי זוהר",
                "text_overlay": "תוצאה מדהימה!",
                "audio": "מוזיקה מתגברת",
                "camera": "זום קרוב על התוצאה",
                "lighting": "תאורה זוהרת",
                "effect": "אפקטי זוהר וניצוצות"
            },
            "18-25s": {
                "visual": "לימור מסבירה על המוצר",
                "text_overlay": "תאי גלואו - ויטמין C",
                "audio": "מוזיקה מתגברת",
                "camera": "זום בינוני",
                "lighting": "תאורה טבעית",
                "action": "הצגת המוצר"
            },
            "25-30s": {
                "visual": "לימור מחייכת למצלמה",
                "text_overlay": "לפרטים: 054-7707838",
                "audio": "סיום המוזיקה",
                "camera": "זום קרוב על הפנים",
                "lighting": "תאורה רכה",
                "action": "חיוך רחב"
            }
        },
        
        "production_notes": {
            "equipment": "טלפון עם מצלמה איכותית, תאורה טבעית",
            "editing": "מעברים דרמטיים, אפקטי זוהר, פילטרים",
            "text_style": "פונט גדול ובולט, צבע לבן עם צל",
            "music_timing": "התחלה רכה, שיא באמצע, סיום חזק"
        }
    }

def create_hack_reveal_script(day, week, theme):
    """תסריט חשיפת טריק"""
    return {
        "day": day,
        "week": week,
        "theme": theme,
        "format": "Skincare Hack Reveal",
        "duration": "30 שניות",
        "audio": random.choice(TRENDING_AUDIO["hacks_tips"]),
        "hashtags": random.sample(REAL_VIRAL_HASHTAGS["general"], 5) + ["#לימורשקד"],
        
        "script": {
            "0-4s": {
                "visual": "לימור מסתכלת למצלמה ברצינות",
                "text_overlay": "הטריק שהקוסמטיקאית שלי לא רצתה שאדע",
                "audio": "התחלת המוזיקה",
                "camera": "זום קרוב על הפנים",
                "lighting": "תאורה רכה",
                "effect": "אפקט סוד/מסתורין"
            },
            "4-8s": {
                "visual": "לימור מראה את הטריק",
                "text_overlay": "חממו את הסרום בידיים",
                "audio": "מוזיקה מתגברת",
                "camera": "זום על הידיים",
                "lighting": "תאורה בהירה",
                "action": "הדגמה מעשית"
            },
            "8-15s": {
                "visual": "לימור מסבירה מפורט",
                "text_overlay": "זה עובד פי 2!",
                "audio": "שיא המוזיקה",
                "camera": "POV - נקודת מבט ראשונה",
                "lighting": "תאורה טבעית",
                "action": "הדגמה מפורטת"
            },
            "15-22s": {
                "visual": "תוצאה מדהימה",
                "text_overlay": "תוצאה מדהימה!",
                "audio": "מוזיקה מתגברת",
                "camera": "זום על התוצאה",
                "lighting": "תאורה זוהרת",
                "effect": "אפקטי זוהר"
            },
            "22-28s": {
                "visual": "לימור מסבירה למה זה עובד",
                "text_overlay": "למה זה עובד?",
                "audio": "מוזיקה מתגברת",
                "camera": "זום בינוני",
                "lighting": "תאורה טבעית",
                "action": "הסבר מדעי קצר"
            },
            "28-30s": {
                "visual": "לימור מחייכת למצלמה",
                "text_overlay": "שתפו עם חברות!",
                "audio": "סיום המוזיקה",
                "camera": "זום קרוב על הפנים",
                "lighting": "תאורה רכה",
                "action": "חיוך רחב"
            }
        },
        
        "production_notes": {
            "equipment": "טלפון עם מצלמה איכותית, תאורה טבעית",
            "editing": "מעברים מהירים, אפקטי סוד, אפקטי זוהר",
            "text_style": "פונט גדול ובולט, צבע לבן עם צל",
            "music_timing": "התחלה רכה, שיא באמצע, סיום חזק"
        }
    }

def create_myth_busting_script(day, week, theme):
    """תסריט הפרכת מיתוסים"""
    return {
        "day": day,
        "week": week,
        "theme": theme,
        "format": "Skincare Myth Busting",
        "duration": "30 שניות",
        "audio": random.choice(TRENDING_AUDIO["educational"]),
        "hashtags": random.sample(REAL_VIRAL_HASHTAGS["general"], 5) + ["#לימורשקד"],
        
        "script": {
            "0-3s": {
                "visual": "לימור מסתכלת למצלמה ברצינות",
                "text_overlay": "מיתוס: [הצהרה]",
                "audio": "התחלת המוזיקה",
                "camera": "זום בינוני",
                "lighting": "תאורה טבעית",
                "effect": "אנימציה של ✗"
            },
            "3-6s": {
                "visual": "לימור מראה את האמת",
                "text_overlay": "אמת: [הסבר]",
                "audio": "מוזיקה מתגברת",
                "camera": "זום על הפנים",
                "lighting": "תאורה בהירה",
                "effect": "אנימציה של ✓"
            },
            "6-12s": {
                "visual": "לימור מסבירה מדעית",
                "text_overlay": "הסבר מדעי",
                "audio": "שיא המוזיקה",
                "camera": "POV - נקודת מבט ראשונה",
                "lighting": "תאורה טבעית",
                "action": "הסבר מפורט"
            },
            "12-18s": {
                "visual": "דוגמה ויזואלית",
                "text_overlay": "דוגמה ויזואלית",
                "audio": "מוזיקה מתגברת",
                "camera": "זום על הדוגמה",
                "lighting": "תאורה בהירה",
                "action": "הדגמה מעשית"
            },
            "18-25s": {
                "visual": "לימור מסבירה למה זה חשוב",
                "text_overlay": "למה זה חשוב?",
                "audio": "מוזיקה מתגברת",
                "camera": "זום בינוני",
                "lighting": "תאורה טבעית",
                "action": "הסבר חשיבות"
            },
            "25-30s": {
                "visual": "לימור מחייכת למצלמה",
                "text_overlay": "תגיבו מה אתן חושבות!",
                "audio": "סיום המוזיקה",
                "camera": "זום קרוב על הפנים",
                "lighting": "תאורה רכה",
                "action": "חיוך רחב"
            }
        },
        
        "production_notes": {
            "equipment": "טלפון עם מצלמה איכותית, תאורה טבעית",
            "editing": "מעברים מהירים, אנימציות של ✓ ו-✗, אפקטי זוהר",
            "text_style": "פונט גדול ובולט, צבע אדום ל-✗, ירוק ל-✓",
            "music_timing": "התחלה רכה, שיא באמצע, סיום חזק"
        }
    }

def create_ingredient_breakdown_script(day, week, theme):
    """תסריט פירוק רכיבים"""
    return {
        "day": day,
        "week": week,
        "theme": theme,
        "format": "Skincare Ingredient Breakdown",
        "duration": "30 שניות",
        "audio": random.choice(TRENDING_AUDIO["educational"]),
        "hashtags": random.sample(REAL_VIRAL_HASHTAGS["general"], 5) + ["#לימורשקד"],
        
        "script": {
            "0-4s": {
                "visual": "לימור מסתכלת למצלמה ברצינות",
                "text_overlay": "מה באמת יש במוצר שלך?",
                "audio": "התחלת המוזיקה",
                "camera": "זום בינוני",
                "lighting": "תאורה טבעית",
                "effect": "אפקט כימיה/מדע"
            },
            "4-8s": {
                "visual": "לימור מראה את המוצר",
                "text_overlay": "תאי גלואו - ויטמין C",
                "audio": "מוזיקה מתגברת",
                "camera": "זום על המוצר",
                "lighting": "תאורה בהירה",
                "action": "הצגת המוצר"
            },
            "8-15s": {
                "visual": "לימור מסבירה על רכיב 1",
                "text_overlay": "ויטמין C - נוגד חמצון",
                "audio": "שיא המוזיקה",
                "camera": "POV - נקודת מבט ראשונה",
                "lighting": "תאורה טבעית",
                "action": "הסבר מפורט"
            },
            "15-22s": {
                "visual": "לימור מסבירה על רכיב 2",
                "text_overlay": "חומצה היאלורונית - לחות",
                "audio": "מוזיקה מתגברת",
                "camera": "זום על הפנים",
                "lighting": "תאורה בהירה",
                "action": "הסבר מפורט"
            },
            "22-28s": {
                "visual": "לימור מסבירה על רכיב 3",
                "text_overlay": "ניאצינמיד - איזון",
                "audio": "מוזיקה מתגברת",
                "camera": "זום בינוני",
                "lighting": "תאורה טבעית",
                "action": "הסבר מפורט"
            },
            "28-30s": {
                "visual": "לימור מחייכת למצלמה",
                "text_overlay": "למה זה עובד?",
                "audio": "סיום המוזיקה",
                "camera": "זום קרוב על הפנים",
                "lighting": "תאורה רכה",
                "action": "חיוך רחב"
            }
        },
        
        "production_notes": {
            "equipment": "טלפון עם מצלמה איכותית, תאורה טבעית",
            "editing": "מעברים מהירים, אפקטי כימיה/מדע, אפקטי זוהר",
            "text_style": "פונט גדול ובולט, צבע לבן עם צל",
            "music_timing": "התחלה רכה, שיא באמצע, סיום חזק"
        }
    }

def create_challenge_script(day, week, theme):
    """תסריט אתגר"""
    return {
        "day": day,
        "week": week,
        "theme": theme,
        "format": "Skincare Challenge",
        "duration": "30 שניות",
        "audio": random.choice(TRENDING_AUDIO["challenge"]),
        "hashtags": random.sample(REAL_VIRAL_HASHTAGS["challenge"], 5) + ["#לימורשקד"],
        
        "script": {
            "0-3s": {
                "visual": "לימור מסתכלת למצלמה ברצינות",
                "text_overlay": "אתגר 7 ימים",
                "audio": "התחלת המוזיקה",
                "camera": "זום בינוני",
                "lighting": "תאורה טבעית",
                "effect": "אפקט אתגר"
            },
            "3-6s": {
                "visual": "יום 1 - התחלה",
                "text_overlay": "יום 1 - התחלה",
                "audio": "מוזיקה מתגברת",
                "camera": "זום על הפנים",
                "lighting": "תאורה בהירה",
                "action": "תיעוד יומי"
            },
            "6-9s": {
                "visual": "יום 3 - התקדמות",
                "text_overlay": "יום 3 - התקדמות",
                "audio": "שיא המוזיקה",
                "camera": "זום על הפנים",
                "lighting": "תאורה טבעית",
                "action": "תיעוד יומי"
            },
            "9-12s": {
                "visual": "יום 5 - שיפור",
                "text_overlay": "יום 5 - שיפור",
                "audio": "מוזיקה מתגברת",
                "camera": "זום על הפנים",
                "lighting": "תאורה בהירה",
                "action": "תיעוד יומי"
            },
            "12-15s": {
                "visual": "יום 7 - תוצאה",
                "text_overlay": "יום 7 - תוצאה",
                "audio": "מוזיקה מתגברת",
                "camera": "זום על הפנים",
                "lighting": "תאורה זוהרת",
                "action": "תיעוד יומי"
            },
            "15-25s": {
                "visual": "השוואה לפני/אחרי",
                "text_overlay": "השוואה לפני/אחרי",
                "audio": "שיא המוזיקה",
                "camera": "זום על התוצאה",
                "lighting": "תאורה זוהרת",
                "effect": "אפקטי זוהר"
            },
            "25-30s": {
                "visual": "לימור מחייכת למצלמה",
                "text_overlay": "הצטרפו לאתגר!",
                "audio": "סיום המוזיקה",
                "camera": "זום קרוב על הפנים",
                "lighting": "תאורה רכה",
                "action": "חיוך רחב"
            }
        },
        
        "production_notes": {
            "equipment": "טלפון עם מצלמה איכותית, תאורה טבעית",
            "editing": "מעברים מהירים, אפקטי אתגר, אפקטי זוהר",
            "text_style": "פונט גדול ובולט, צבע לבן עם צל",
            "music_timing": "התחלה רכה, שיא באמצע, סיום חזק"
        }
    }

def create_dupe_finding_script(day, week, theme):
    """תסריט מציאת חלופה"""
    return {
        "day": day,
        "week": week,
        "theme": theme,
        "format": "Skincare Dupe Finding",
        "duration": "30 שניות",
        "audio": random.choice(TRENDING_AUDIO["hacks_tips"]),
        "hashtags": random.sample(REAL_VIRAL_HASHTAGS["general"], 5) + ["#לימורשקד"],
        
        "script": {
            "0-4s": {
                "visual": "לימור מסתכלת למצלמה ברצינות",
                "text_overlay": "מצאתי חלופה זולה",
                "audio": "התחלת המוזיקה",
                "camera": "זום בינוני",
                "lighting": "תאורה טבעית",
                "effect": "אפקט חיסכון"
            },
            "4-8s": {
                "visual": "הצגת המוצר היקר",
                "text_overlay": "מוצר יקר: 200₪",
                "audio": "מוזיקה מתגברת",
                "camera": "זום על המוצר",
                "lighting": "תאורה בהירה",
                "action": "הצגת המוצר"
            },
            "8-12s": {
                "visual": "הצגת החלופה הזולה",
                "text_overlay": "חלופה זולה: 50₪",
                "audio": "שיא המוזיקה",
                "camera": "זום על המוצר",
                "lighting": "תאורה בהירה",
                "action": "הצגת המוצר"
            },
            "12-18s": {
                "visual": "השוואת מחירים",
                "text_overlay": "הפרש: 150₪!",
                "audio": "מוזיקה מתגברת",
                "camera": "זום על המחירים",
                "lighting": "תאורה טבעית",
                "action": "השוואה ויזואלית"
            },
            "18-25s": {
                "visual": "הדגמת שימוש",
                "text_overlay": "תוצאה זהה!",
                "audio": "מוזיקה מתגברת",
                "camera": "POV - נקודת מבט ראשונה",
                "lighting": "תאורה טבעית",
                "action": "הדגמה מעשית"
            },
            "25-30s": {
                "visual": "לימור מחייכת למצלמה",
                "text_overlay": "שתפו עם חברות!",
                "audio": "סיום המוזיקה",
                "camera": "זום קרוב על הפנים",
                "lighting": "תאורה רכה",
                "action": "חיוך רחב"
            }
        },
        
        "production_notes": {
            "equipment": "טלפון עם מצלמה איכותית, תאורה טבעית",
            "editing": "מעברים מהירים, אפקטי חיסכון, אפקטי זוהר",
            "text_style": "פונט גדול ובולט, צבע לבן עם צל",
            "music_timing": "התחלה רכה, שיא באמצע, סיום חזק"
        }
    }

def generate_180_detailed_scripts():
    """יצירת 180 תסריטים מפורטים"""
    scripts = []
    
    for week in range(1, 27):  # 26 שבועות
        theme = f"שבוע {week}"
        print(f"📅 יוצר תסריטים לשבוע {week}")
        
        for day in range(1, 8):  # 7 ימים בשבוע
            day_number = (week - 1) * 7 + day
            if day_number <= 180:  # רק 180 ימים
                script = create_detailed_video_script(day_number, week, theme)
                scripts.append(script)
    
    return scripts

def main():
    """יצירת 180 תסריטים מפורטים לוידיאו"""
    print("🎬 יוצר 180 תסריטים מפורטים לוידיאו טיקטוק")
    print("=" * 50)
    
    scripts = generate_180_detailed_scripts()
    
    print(f"\n✅ 180 תסריטים מפורטים הושלמו!")
    print(f"📊 סה\"כ {len(scripts)} תסריטים")
    print(f"🎯 כל תסריט כולל:")
    print(f"   - הוראות צילום מפורטות")
    print(f"   - זמנים מדויקים (שניות)")
    print(f"   - הוראות עריכה")
    print(f"   - מוזיקה מומלצת")
    print(f"   - האשטאגים ויראליים")
    print(f"   - הוראות תאורה")
    print(f"   - אפקטים מיוחדים")
    
    return scripts

if __name__ == "__main__":
    main()


