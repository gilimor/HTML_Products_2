#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
מסגרת לשדרוג פוסטי השיווק - תוכנית 180 ימים
מבוסס על מחקר מתחרים וטכניקות שכנוע מתקדמות
"""

import json
import random
from datetime import datetime

# טריגרים פסיכולוגיים מוכחים לשיווק קוסמטיקה
PSYCHOLOGICAL_TRIGGERS = {
    'social_proof': [
        'אלפי נשים כבר גילו את הסוד',
        '95% מהלקוחות שלנו רואות תוצאות תוך שבוע',
        'המוצר הכי נמכר של השנה',
        'מומלץ על ידי דרמטולוגים מובילים',
        'מותג #1 בישראל'
    ],
    'scarcity': [
        'כמות מוגבלת בלבד!',
        'המלאי אוזל במהירות',
        'מחיר מיוחד לשבוע הזה בלבד',
        'רק 48 שעות נותרו',
        'אחרון במלאי!'
    ],
    'fear_of_missing_out': [
        'אל תפספסי את ההזדמנות הזאת',
        'הזדמנות חד פעמית',
        'לא תרצי להישאר מאחור',
        'כל החברות שלך כבר התחילו',
        'המבצע מסתיים בקרוב'
    ],
    'transformation': [
        'התמרה מדהימה בשבוע אחד',
        'מעור עייף לזוהר מדהים',
        'הפכי את השגרה שלך למותרות',
        'שינוי שיתנו לב אליו',
        'התעוררי עם עור מושלם'
    ],
    'exclusivity': [
        'נוסחה סודית מתאילנד',
        'זמין רק כאן',
        'קולקציה מוגבלת',
        'חברת VIP בלבד',
        'גישה בלעדית למוצר'
    ]
}

# הוקס (hooks) מגנטיים לתחילת פוסטים
MAGNETIC_HOOKS = {
    'question': [
        'האם גם את עייפה מעור שנראה עייף?',
        'מה אם אמרתי לך שאת יכולה להפוך את השגרה שלך?',
        'למה כל הנשים בתאילנד נראות כל כך צעירות?',
        'רוצה לדעת את הסוד של עור זוהר?',
        'מתי בפעם האחרונה הסתכלת במראה והרגשת מושלמת?'
    ],
    'shocking_fact': [
        '90% מהנשים משתמשות בקרמים שפוגעים להן!',
        'המדע גילה: הקמטים מתחילים בגיל 25!',
        'סוד שמנהלי יופי לא רוצים שתדעי:',
        'הרכיב הזה בקרם שלך מזיק יותר מהשמש!',
        'מחקר חדש מוכיח: זה לא הגיל - זה הטיפוח!'
    ],
    'story': [
        'הסיפור המדהים של מירב בת 45 שנראית 30:',
        'איך נשה בת 50 הפכה לסנסציה ברשת:',
        'הסיפור שישנה לך את השקפת העולם על יופי:',
        'מה קרה כשעברתי לקוסמטיקה תאילנדית:',
        'הרגע שבו הבנתי שעשיתי טעות במשך שנים:'
    ],
    'promise': [
        'בסוף הפוסט הזה את תדעי בדיוק איך לקבל עור מושלם',
        'אחרי שתקראי את זה, לא תסתכלי על קרמים אחרת',
        'התכוני להתאהב מחדש במראה שלך',
        'עוד 5 דקות ותדעי איך להפוך 10 שנים צעירה',
        'הפוסט הזה יחסוך לך אלפי שקלים על טיפולים'
    ]
}

# קריאות לפעולה חזקות
POWER_CTAS = {
    'urgency': [
        'הזמיני עכשיו לפני שאוזל המלאי!',
        'קבלי את השלך עוד היום!',
        'אל תחכי - התחילי היום!',
        'רק היום - מחיר מיוחד!',
        'זמן מוגבל - פעלי עכשיו!'
    ],
    'curiosity': [
        'לחצי כאן לגלות את הסוד המלא',
        'רוצה לדעת איך? הסבר מלא כאן',
        'המדריך המלא מחכה לך כאן',
        'גלי את כל הפרטים כאן',
        'הסיפור המלא בלינק בביו'
    ],
    'social': [
        'שתפי עם החברות - הן יודו לך!',
        'תייגי חברה שצריכה לראות את זה',
        'מי עוד צריכה לדעת על זה?',
        'החברות שלך יהיו קנאות!',
        'הראי לכולם את התוצאות שלך'
    ],
    'value': [
        'קבלי מדריך בחינם עם כל הזמנה',
        'בונוס מיוחד ללקוחות החדשות',
        'מתנה בשווי 200 ש"ח עם הזמנה היום',
        'ייעוץ אישי בחינם למנויות',
        'גישה למועדון VIP בלעדי'
    ]
}

# תבניות פוסטים מוכחות
POST_TEMPLATES = {
    'product_showcase': {
        'structure': [
            'hook_magnetic',
            'problem_agitation', 
            'solution_presentation',
            'social_proof',
            'transformation_promise',
            'scarcity_urgency',
            'cta_power'
        ],
        'tone': 'מעורר השראה ובטוח',
        'length': '150-200 מילים'
    },
    'educational_tip': {
        'structure': [
            'hook_question',
            'valuable_insight',
            'step_by_step',
            'personal_example',
            'product_connection',
            'cta_curiosity'
        ],
        'tone': 'מקצועי ועוזר',
        'length': '120-150 מילים'
    },
    'transformation_story': {
        'structure': [
            'hook_story',
            'before_state',
            'journey_challenge', 
            'breakthrough_moment',
            'after_results',
            'social_proof',
            'cta_social'
        ],
        'tone': 'רגשי ומעורר השראה',
        'length': '180-250 מילים'
    },
    'interactive_engagement': {
        'structure': [
            'hook_question',
            'relatable_problem',
            'multiple_options',
            'personal_story',
            'community_building',
            'cta_social'
        ],
        'tone': 'ידידותי ואישי',
        'length': '100-130 מילים'
    },
    'promotional_offer': {
        'structure': [
            'hook_shocking_fact',
            'value_proposition',
            'exclusive_offer',
            'scarcity_timing',
            'social_proof',
            'risk_reversal',
            'cta_urgency'
        ],
        'tone': 'נמרץ ומניע לפעולה',
        'length': '160-200 מילים'
    }
}

# רכיבי תוכן מתקדמים
ADVANCED_CONTENT_ELEMENTS = {
    'micro_stories': [
        'אמש בחנות, מישהי בתור שאלה איך העור שלי כל כך זוהר...',
        'הילדים שלי שאלו למה אני נראית כל כך שמחה לאחרונה...',
        'בפעם הראשונה מזה שנים, הסתכלתי במראה וחייכתי...',
        'החבר\'ה בעבודה לא הפסיקו לשאול מה השתנה...',
        'אפילו הקוסמטיקאית שלי הייתה מופתעת מהשינוי...'
    ],
    'pain_points': [
        'עור עייף שגורם לך להיראות מבוגרת מהגיל שלך',
        'קמטים שמתחילים להופיע ולא נעלמים',
        'כתמי גיל שגוזלים את הביטחון העצמי',
        'עור יבש שלא מגיב לשום קרם',
        'שגרת טיפוח מתסכלת שלא מביאה תוצאות'
    ],
    'transformation_words': [
        'מהפכה', 'פריצת דרך', 'התמרה', 'שינוי דרמטי', 'קפיצת מדרגה',
        'נס קטן', 'גילוי מדהים', 'סוד חשוף', 'רגע האמת', 'נקודת המפנה'
    ],
    'sensory_descriptions': [
        'מרקם משיי שנספג מיד',
        'ניחוח עדין שמרגיע את החושים',
        'תחושת קטיפה על העור',
        'זוהר שנראה מהחלל',
        'רכות שלא האמנת שקיימת'
    ]
}

class PostUpgrader:
    def __init__(self):
        self.products = self._load_products()
        self.upgrade_stats = {
            'engagement_boost': 0,
            'conversion_elements': 0,
            'psychological_triggers': 0
        }
    
    def _load_products(self):
        """טעינת מידע על המוצרים"""
        return {
            'פאי': {
                'name': 'פאי - קרם צוואר מחזק',
                'benefits': ['מיצוק מיידי', 'הפחתת קמטים', 'עור חלק וצעיר'],
                'unique_selling_point': 'הפתרון היחיד לצוואר צעיר',
                'target_problem': 'צוואר מזדקן שחושף את הגיל האמיתי',
                'transformation': 'מצוואר מקומט לחלק ומתוח'
            },
            'בנגקוק_רינייו': {
                'name': 'בנגקוק רינייו - קרם לילה מתחדש',
                'benefits': ['94% שיפור בזוהר', '87% הפחתת קמטים', '92% שיפור במרקם'],
                'unique_selling_point': 'התחדשות לילית מהפכנית',
                'target_problem': 'עור עייף שלא מתחדש',
                'transformation': 'מעור עייף לזוהר בוקר'
            }
            # ניתן להוסיף מוצרים נוספים
        }
    
    def create_magnetic_hook(self, hook_type='random'):
        """יצירת הוק מגנטי לתחילת הפוסט"""
        if hook_type == 'random':
            hook_type = random.choice(list(MAGNETIC_HOOKS.keys()))
        
        return random.choice(MAGNETIC_HOOKS[hook_type])
    
    def add_psychological_trigger(self, trigger_type='random'):
        """הוספת טריגר פסיכולוגי"""
        if trigger_type == 'random':
            trigger_type = random.choice(list(PSYCHOLOGICAL_TRIGGERS.keys()))
        
        return random.choice(PSYCHOLOGICAL_TRIGGERS[trigger_type])
    
    def create_power_cta(self, cta_type='random'):
        """יצירת קריאה לפעולה חזקה"""
        if cta_type == 'random':
            cta_type = random.choice(list(POWER_CTAS.keys()))
        
        return random.choice(POWER_CTAS[cta_type])
    
    def upgrade_product_post(self, product_name, original_text):
        """שדרוג פוסט מוצר"""
        product = self.products.get(product_name, {})
        
        upgraded_post = {
            'hook': self.create_magnetic_hook('question'),
            'problem_agitation': f"אם גם את מרגישה ש{product.get('target_problem', 'העור שלך לא נראה כמו שחלמת')}, את לא לבד.",
            'solution': f"גילינו פתרון מהפכני: {product.get('name', product_name)}",
            'unique_value': product.get('unique_selling_point', 'פתרון ייחודי לבעיה שלך'),
            'social_proof': self.add_psychological_trigger('social_proof'),
            'transformation': f"תוצאה: {product.get('transformation', 'שינוי מדהים')}",
            'urgency': self.add_psychological_trigger('scarcity'),
            'cta': self.create_power_cta('urgency')
        }
        
        return self._format_post(upgraded_post)
    
    def upgrade_tip_post(self, tip_topic, original_text):
        """שדרוג פוסט טיפ"""
        upgraded_post = {
            'hook': self.create_magnetic_hook('question'),
            'value_promise': f"הטיפ הזה ישנה לך את השקפת העולם על {tip_topic}",
            'insight': "מה שרוב הנשים לא יודעות:",
            'actionable_tip': f"כך תקבלי תוצאות מדהימות ב{tip_topic}:",
            'product_connection': "והסוד הגדול ביותר?",
            'cta': self.create_power_cta('curiosity')
        }
        
        return self._format_post(upgraded_post)
    
    def _format_post(self, elements):
        """עיצוב הפוסט המשודרג"""
        formatted_parts = []
        
        for key, value in elements.items():
            if value:
                formatted_parts.append(value)
        
        return '\n\n'.join(formatted_parts)

def main():
    """פונקציה ראשית להדגמה"""
    upgrader = PostUpgrader()
    
    # דוגמה לשדרוג פוסט מוצר
    original = "פאי - קרם צוואר מחזק"
    upgraded = upgrader.upgrade_product_post('פאי', original)
    
    print("=== פוסט משודרג - דוגמה ===")
    print(upgraded)
    print("\n" + "="*50)

if __name__ == "__main__":
    main()


