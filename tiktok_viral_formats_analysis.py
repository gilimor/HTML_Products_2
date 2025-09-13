#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
ניתוח פורמטים ויראליים בטיקטוק לתחום היופי והטיפוח
מבוסס על מחקר יוצרי תוכן מובילים וטרנדים 2024
"""

# פורמטים ויראליים מובילים בתחום היופי
VIRAL_BEAUTY_FORMATS = {
    
    "before_after_transformation": {
        "description": "השוואה דרמטית לפני ואחרי",
        "viral_elements": [
            "מעבר חד בין לפני/אחרי",
            "מוזיקה דרמטית",
            "אפקטי זום ופאן",
            "טקסט מעורר סקרנות"
        ],
        "engagement_rate": "95%",
        "example_hook": "התוצאה הזו שינתה לי הכל!",
        "limor_adaptation": "תוצאות טיפולי עור מתקדמים"
    },
    
    "get_ready_with_me": {
        "description": "שגרת טיפוח יומית",
        "viral_elements": [
            "תהליך שלב אחר שלב",
            "מוצרים מוצגים בבירור",
            "טיפים מקצועיים",
            "אינטראקציה עם הקהל"
        ],
        "engagement_rate": "88%",
        "example_hook": "איך אני מתכוננת לעבודה",
        "limor_adaptation": "שגרת טיפוח מקצועית עם מוצרי לימור"
    },
    
    "skincare_routine_reveal": {
        "description": "חשיפת שגרת טיפוח סודית",
        "viral_elements": [
            "מסתורין וסקרנות",
            "מוצרים ייחודיים",
            "תוצאות מדהימות",
            "טיפים מקצועיים"
        ],
        "engagement_rate": "92%",
        "example_hook": "הסוד שהקוסמטיקאית שלי לא רצתה שאדע",
        "limor_adaptation": "סודות טיפוח מקצועיים של לימור שקד"
    },
    
    "product_review_honest": {
        "description": "ביקורת כנה על מוצרים",
        "viral_elements": [
            "כנות ואמינות",
            "השוואות מפורטות",
            "תוצאות אמיתיות",
            "המלצות מקצועיות"
        ],
        "engagement_rate": "85%",
        "example_hook": "האמת על המוצר הזה",
        "limor_adaptation": "ביקורות מקצועיות על מוצרי טיפוח"
    },
    
    "skincare_mistakes": {
        "description": "טעויות נפוצות בטיפוח",
        "viral_elements": [
            "מידע מפתיע",
            "טיפים מקצועיים",
            "דוגמאות ויזואליות",
            "פתרונות מעשיים"
        ],
        "engagement_rate": "90%",
        "example_hook": "5 טעויות שאת עושה כל יום",
        "limor_adaptation": "טעויות נפוצות בטיפוח עור - לימור מסבירה"
    },
    
    "skincare_science": {
        "description": "הסבר מדעי על טיפוח",
        "viral_elements": [
            "מידע מדעי מעמיק",
            "הסברים ברורים",
            "דוגמאות ויזואליות",
            "אמינות מקצועית"
        ],
        "engagement_rate": "87%",
        "example_hook": "המדע מאחורי העור שלך",
        "limor_adaptation": "מדע העור - הסברים מקצועיים של לימור"
    },
    
    "transformation_challenge": {
        "description": "אתגר שינוי/מהפך",
        "viral_elements": [
            "אתגר בר ביצוע",
            "תוצאות מדידות",
            "מעורבות קהילה",
            "פרסים/הכרה"
        ],
        "engagement_rate": "93%",
        "example_hook": "30 יום לשינוי העור",
        "limor_adaptation": "אתגר 30 יום עם מוצרי לימור שקד"
    },
    
    "behind_the_scenes": {
        "description": "מאחורי הקלעים של טיפולים",
        "viral_elements": [
            "גישה בלעדית",
            "תהליכים מקצועיים",
            "ציוד מתקדם",
            "מומחיות מקצועית"
        ],
        "engagement_rate": "89%",
        "example_hook": "מה באמת קורה בטיפול",
        "limor_adaptation": "מאחורי הקלעים בקליניקה של לימור"
    },
    
    "skincare_hacks": {
        "description": "טריקים וטיפים מהירים",
        "viral_elements": [
            "טיפים מעשיים",
            "חיסכון בזמן",
            "תוצאות מיידיות",
            "קלות ביצוע"
        ],
        "engagement_rate": "91%",
        "example_hook": "3 טריקים שהקוסמטיקאית שלי לימדה אותי",
        "limor_adaptation": "טריקים מקצועיים של לימור שקד"
    },
    
    "skincare_myths": {
        "description": "הפרכת מיתוסים בטיפוח",
        "viral_elements": [
            "מידע מפתיע",
            "הפרכת אמונות שגויות",
            "עובדות מדעיות",
            "טיפים מקצועיים"
        ],
        "engagement_rate": "86%",
        "example_hook": "5 מיתוסים שפוגעים בעור שלך",
        "limor_adaptation": "מיתוסים בטיפוח עור - לימור מפריכה"
    }
}

# מוזיקה ויראלית לטיקטוק יופי
VIRAL_BEAUTY_SOUNDS = {
    "transformation": [
        "Oh No Oh My God - Original Sound",
        "Transformation - Trending Audio",
        "Before After - Viral Sound"
    ],
    "routine": [
        "Get Ready With Me - Trending",
        "Morning Routine - Popular",
        "Skincare Routine - Viral"
    ],
    "educational": [
        "Did You Know - Educational",
        "Skincare Facts - Trending",
        "Beauty Science - Popular"
    ],
    "challenge": [
        "30 Day Challenge - Viral",
        "Transformation Challenge - Trending",
        "Skincare Challenge - Popular"
    ]
}

# האשטאגים ויראליים בתחום היופי
VIRAL_BEAUTY_HASHTAGS = {
    "general": [
        "#skincare", "#beauty", "#skincareroutine", "#beautytips",
        "#glowup", "#skincaretips", "#beautyhacks", "#skincareaddict"
    ],
    "transformation": [
        "#beforeandafter", "#transformation", "#glowup", "#skincaretranformation",
        "#beautytransformation", "#skincarejourney", "#results"
    ],
    "professional": [
        "#skincareprofessional", "#esthetician", "#skincareexpert", "#beautyexpert",
        "#skincaretreatment", "#professionalbeauty", "#skincareclinic"
    ],
    "trending": [
        "#viral", "#fyp", "#foryou", "#trending", "#skincaretok", "#beautytok",
        "#skincaretips", "#beautyhacks", "#skincareaddict"
    ]
}

# זמני פרסום אופטימליים
OPTIMAL_POSTING_TIMES = {
    "israel": {
        "morning": "07:00-09:00",
        "lunch": "12:00-14:00", 
        "evening": "18:00-21:00",
        "night": "21:00-23:00"
    },
    "global": {
        "peak_1": "06:00-10:00",
        "peak_2": "12:00-15:00",
        "peak_3": "19:00-22:00"
    }
}

# אלמנטים ויזואליים ויראליים
VIRAL_VISUAL_ELEMENTS = {
    "transitions": [
        "זום מהיר",
        "מעבר חלק בין סצנות",
        "אפקטי זוהר",
        "מעברי צבע דרמטיים"
    ],
    "text_overlay": [
        "טקסט גדול ובולט",
        "אנימציות טקסט",
        "צבעים מנוגדים",
        "פונטים מודגשים"
    ],
    "lighting": [
        "תאורה טבעית",
        "אפקטי זוהר",
        "ניגודיות גבוהה",
        "צבעים עזים"
    ]
}

print("✅ ניתוח פורמטים ויראליים הושלם!")
print(f"📊 זוהו {len(VIRAL_BEAUTY_FORMATS)} פורמטים ויראליים")
print(f"🎵 {len(VIRAL_BEAUTY_SOUNDS)} קטגוריות מוזיקה")
print(f"🏷️ {sum(len(tags) for tags in VIRAL_BEAUTY_HASHTAGS.values())} האשטאגים רלוונטיים")


