#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
תוכנית 180 יום טיקטוק מחיי היום יום עם עצות קוסמטיקה מקצועיות!
כל יום מציג תרחיש מחיי היום יום עם טיפים מקצועיים מהפייסבוק של לימור שקד
"""

import random

def create_daily_life_tiktok_180_days():
    """יצירת תוכן מחיי היום יום עם עצות קוסמטיקה מקצועיות"""
    
    # תרחישי יום יום ויראליים
    daily_scenarios = [
        {
            "scenario": "נזיה באוטו ליד החלון",
            "hook": "POV: אתן נוסעות באוטו והשמש זורחת על הפנים...",
            "tip": "טיפ לחות במהלך נסיעה",
            "product": "סרום לחות עם SPF",
            "vs_cheap": "קרם לחות רגיל",
            "benefit": "הגנה מפני קרינת UV + לחות עמוקה",
            "price": "₪600",
            "cheap_price": "₪30"
        },
        {
            "scenario": "טיסה במטוס",
            "hook": "Things that just make sense: לטפל בעור במהלך טיסה...",
            "tip": "טיפ נגד יובש באוויר",
            "product": "מסכת לחות מקצועית",
            "vs_cheap": "מסכת פנים מהסופר",
            "benefit": "חדירה עמוקה פי 5 יותר טובה",
            "price": "₪400",
            "cheap_price": "₪25"
        },
        {
            "scenario": "הוצאת שחורים לפני אירוע",
            "hook": "Plot twist: אתן רוצות להוציא שחורים לפני אירוע...",
            "tip": "טיפ הכנה מקצועית",
            "product": "טיפול מיקרוניידלינג מקצועי",
            "vs_cheap": "סטריפים זולים",
            "benefit": "תוצאות מיידיות ללא נזק לעור",
            "price": "₪800",
            "cheap_price": "₪50"
        },
        {
            "scenario": "איך לקלף בננה",
            "hook": "Wait for it... אתן קולפות בננה ואני אגיד לכן איך זה קשור לעור...",
            "tip": "טיפ לחות טבעית",
            "product": "סרום חומצה היאלורונית",
            "vs_cheap": "קרם לחות רגיל",
            "benefit": "לחות טבעית כמו בבננה",
            "price": "₪500",
            "cheap_price": "₪35"
        },
        {
            "scenario": "כיף לאכול תפוזים",
            "hook": "This is why I'm obsessed: אתן אוכלות תפוזים ואני חושבת על ויטמין C...",
            "tip": "טיפ ויטמין C לעור",
            "product": "סרום ויטמין C בריכוז 20%",
            "vs_cheap": "קרם ויטמין C מהסופר",
            "benefit": "ריכוז פי 10 יותר גבוה",
            "price": "₪700",
            "cheap_price": "₪40"
        },
        {
            "scenario": "בילוי עם חברות",
            "hook": "Day in my life: יוצאות עם חברות ואני חושבת על טיפוח...",
            "tip": "טיפים מקצועיים לחברות",
            "product": "טיפול רדיו פריקוונסי",
            "vs_cheap": "מסכת פנים ביתית",
            "benefit": "תוצאות מקצועיות מיידיות",
            "price": "₪1,200",
            "cheap_price": "₪80"
        },
        {
            "scenario": "קניות בסופר",
            "hook": "Things that hit different: אתן קונות מוצרי יופי בסופר...",
            "tip": "השוואת מוצרים מקצועיים",
            "product": "סרום רטינול מקצועי",
            "vs_cheap": "קרם רטינול מהסופר",
            "benefit": "ריכוז גבוה פי 10",
            "price": "₪600",
            "cheap_price": "₪45"
        },
        {
            "scenario": "בישול במטבח",
            "hook": "Unpopular opinion: אתן מבשלות ואני חושבת על רכיבים לעור...",
            "tip": "טיפים לחות טבעית",
            "product": "סרום פפטידים",
            "vs_cheap": "קרם לחות רגיל",
            "benefit": "רכיבים פעילים כמו במטבח",
            "price": "₪800",
            "cheap_price": "₪50"
        },
        {
            "scenario": "ספורט בחדר כושר",
            "hook": "Before vs After: לפני ואחרי ספורט - איך לטפל בעור...",
            "tip": "טיפים לפני ואחרי ספורט",
            "product": "טיפול ניקוי עמוק",
            "vs_cheap": "סבון פנים רגיל",
            "benefit": "ניקוי עמוק ללא ייבוש",
            "price": "₪500",
            "cheap_price": "₪30"
        },
        {
            "scenario": "עבודה במשרד",
            "hook": "Things I wish I knew: איך לשמור על עור יפה במשרד...",
            "tip": "טיפים למראה מקצועי",
            "product": "סרום אנטי-אייג'ינג",
            "vs_cheap": "קרם לחות רגיל",
            "benefit": "הגנה מפני הזדקנות",
            "price": "₪900",
            "cheap_price": "₪60"
        },
        {
            "scenario": "שינה בלילה",
            "hook": "The truth nobody tells you: מה קורה לעור בלילה...",
            "tip": "טיפים לטיפוח לילי",
            "product": "סרום לילה מקצועי",
            "vs_cheap": "קרם לילה רגיל",
            "benefit": "תיקון נזקים בלילה",
            "price": "₪700",
            "cheap_price": "₪40"
        },
        {
            "scenario": "קפה בבוקר",
            "hook": "This is why my skin... אתן שותות קפה ואני חושבת על עור...",
            "tip": "טיפים לבוקר",
            "product": "סרום קפאין",
            "vs_cheap": "קרם לחות רגיל",
            "benefit": "התעוררות טבעית לעור",
            "price": "₪400",
            "cheap_price": "₪25"
        },
        {
            "scenario": "מקלחת בערב",
            "hook": "Things that are just... different: איך לטפל בעור במקלחת...",
            "tip": "טיפים למקלחת",
            "product": "ג'ל ניקוי מקצועי",
            "vs_cheap": "סבון רגיל",
            "benefit": "ניקוי עמוק ללא ייבוש",
            "price": "₪300",
            "cheap_price": "₪20"
        },
        {
            "scenario": "צפייה בטלוויזיה",
            "hook": "The hack that changed my life: איך לטפל בעור תוך כדי צפייה...",
            "tip": "טיפים לטיפוח בזמן צפייה",
            "product": "מסכת פנים מקצועית",
            "vs_cheap": "מסכת פנים מהסופר",
            "benefit": "תוצאות מקצועיות בזמן צפייה",
            "price": "₪350",
            "cheap_price": "₪30"
        },
        {
            "scenario": "ביקור אצל המשפחה",
            "hook": "This is why I'm obsessed: אתן אצל המשפחה ואני חושבת על עור...",
            "tip": "טיפים למראה משפחתי",
            "product": "סרום ויטמינים",
            "vs_cheap": "קרם לחות רגיל",
            "benefit": "ויטמינים טבעיים לעור",
            "price": "₪550",
            "cheap_price": "₪35"
        }
    ]
    
    # עצות קוסמטיקה מקצועיות מהפייסבוק של לימור
    professional_tips = [
        "צלקות הן לא רק עניין אסתטי, הן מצב עור שדורש אבחון מדויק והתאמה אישית",
        "אני משלבת טכנולוגיות מתקדמות עם ידע קליני של 30+ שנים",
        "העור שלכן זקוק לטיפול מקצועי, לא רק קוסמטיקה רגילה",
        "איכות המוצרים קובעת את איכות התוצאות",
        "השקעה בעור שלכן היא השקעה בעתיד שלכן",
        "מוצרים מקצועיים נותנים תוצאות מקצועיות",
        "העור שלכן ראוי לטיפול הטוב ביותר",
        "טכנולוגיה מתקדמת + ניסיון = תוצאות מושלמות",
        "העור שלכן הוא ההשקעה הכי חשובה",
        "איכות לא מתפשרת על מחיר זול"
    ]
    
    def generate_daily_life_script(day_number):
        """יצירת תסריט מחיי היום יום"""
        
        # בחירת תרחיש
        scenario_choice = random.choice(daily_scenarios)
        tip_choice = random.choice(professional_tips)
        
        # יצירת הוק ייחודי
        unique_hook = f"יום {day_number}: {scenario_choice['hook']}"
        
        # יצירת תוכן ויראלי
        script_content = f"""
        <h3>{unique_hook}</h3>
        <p><strong>🎬 תרחיש:</strong> {scenario_choice['scenario']}</p>
        <p><strong>💡 טיפ מקצועי:</strong> {scenario_choice['tip']}</p>
        <p><strong>🎵 מוזיקה:</strong> Trending upbeat / lifestyle track</p>
        <p><strong>🏷️ השטאגים:</strong> #לימורשקד #טיפיופי #עורמושלם #סודותיופי #טיקטוקישראל #יופיוטיפוח #מוצריטיפוח #dailylife #lifestyle #beautyhacks #skincaretips #professionalbeauty #limorshaked #viralbeauty #beautytips #skincareroutine #beautysecrets #professionalcare #beautyexpert #skincarescience #beautyadvice #beautyhacks #skincaretips #beautysecrets #professionalbeauty #beautyexpert #skincarescience #beautyadvice #beautyhacks #skincaretips #beautysecrets #professionalbeauty #beautyexpert #skincarescience #beautyadvice</p>
        <p><strong>💬 CTA:</strong> "איזה תרחיש אתן רוצות לראות מחר? ספרו לי בתגובות!"</p>

        <h4>תסריט מפורט עם תרחיש מחיי היום יום:</h4>
        <ul>
            <li><strong>0-3 שניות (פתיחה ויראלית):</strong>
                <p><strong>ויזואל:</strong> לימור בתרחיש {scenario_choice['scenario']}, מחזיקה {scenario_choice['product']} ביד אחת ו{scenario_choice['vs_cheap']} ביד השנייה. זום מהיר על הפנים.</p>
                <p><strong>טקסט:</strong> "{scenario_choice['hook']}"</p>
                <p><strong>הוראות מצלמה:</strong> צילום קרוב, תנועה מהירה בין המוצרים.</p>
                <p><strong>הוראות תאורה:</strong> תאורה טבעית מהתרחיש.</p>
            </li>
            <li><strong>3-8 שניות (בניית מתח):</strong>
                <p><strong>ויזואל:</strong> לימור מצביעה על המוצר הזול, עושה פרצוף "WTF", ואז מצביעה על המוצר המקצועי עם חיוך רחב.</p>
                <p><strong>טקסט:</strong> "...אתן משלמות {scenario_choice['cheap_price']} על {scenario_choice['vs_cheap']}..."</p>
                <p><strong>הוראות מצלמה:</strong> מעבר מהיר בין המוצרים, הבעות פנים מוגזמות.</p>
                <p><strong>הוראות תאורה:</strong> תאורה רכה על המוצר המקצועי.</p>
            </li>
            <li><strong>8-15 שניות (הפיתוח):</strong>
                <p><strong>ויזואל:</strong> לימור מדגימה מריחה של המוצר הזול על עורה, עושה פרצוף "meh", ואז מדגימה את המוצר המקצועי עם הבעת פנים מרשימה.</p>
                <p><strong>טקסט:</strong> "...ואני משלמת {scenario_choice['price']} על {scenario_choice['product']}..."</p>
                <p><strong>הוראות מצלמה:</strong> צילום תקריב של המריחה, הבעות פנים מוגזמות.</p>
                <p><strong>הוראות תאורה:</strong> תאורה בהירה ונקייה.</p>
            </li>
            <li><strong>15-25 שניות (הפאנץ' הגדול):</strong>
                <p><strong>ויזואל:</strong> לימור מדגימה את התוצאות - עור זוהר לעומת עור עייף. חיוך רחב וניצוץ בעיניים.</p>
                <p><strong>טקסט:</strong> "חכו לזה... {scenario_choice['benefit']}!"</p>
                <p><strong>הוראות מצלמה:</strong> צילום תקריב של התוצאות, מעבר מהיר בין לפני ואחרי.</p>
                <p><strong>הוראות תאורה:</strong> תאורה מחמיאה על התוצאות.</p>
            </li>
            <li><strong>25-30 שניות (סיכום ויראלי):</strong>
                <p><strong>ויזואל:</strong> לימור מסכמת, מביטה ישירות למצלמה עם חיוך מסתורי. כיתוב על המסך: "הטיפ הבא מחר!"</p>
                <p><strong>טקסט:</strong> "רוצות לגלות את הטיפ המלא? לינק בביו! והטיפ הבא מחר..."</p>
                <p><strong>הוראות מצלמה:</strong> צילום יציב, קלוז-אפ על הפנים.</p>
                <p><strong>הוראות תאורה:</strong> תאורה אחידה וטבעית.</p>
            </li>
        </ul>
        
        <div class="price-justification">
            <strong>💰 הצדקת מחיר:</strong> {tip_choice} - {scenario_choice['product']} נותן {scenario_choice['benefit']} לעומת {scenario_choice['vs_cheap']} שנותן תוצאות מוגבלות.
        </div>
        """
        
        return script_content
    
    def create_html_for_daily_life_tiktok_plan(num_days=180):
        """יצירת HTML עם תוכן מחיי היום יום"""
        
        html_content = """
        <!DOCTYPE html>
        <html lang="he" dir="rtl">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>תוכנית 180 ימי טיקטוק מחיי היום יום - עצות קוסמטיקה מקצועיות</title>
            <link rel="stylesheet" href="style.css">
            <style>
                body { 
                    font-family: Arial, sans-serif; 
                    line-height: 1.6; 
                    color: #333; 
                    margin: 0; 
                    padding: 0; 
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    min-height: 100vh;
                }
                .container { 
                    width: 90%; 
                    max-width: 1200px; 
                    margin: 20px auto; 
                    background: #fff; 
                    padding: 30px; 
                    border-radius: 20px; 
                    box-shadow: 0 20px 40px rgba(0,0,0,0.1);
                }
                h1 { 
                    color: #ff6b6b; 
                    text-align: center; 
                    margin-bottom: 30px; 
                    font-size: 2.5em;
                    text-shadow: 2px 2px 4px rgba(0,0,0,0.1);
                }
                .day-section { 
                    background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 100%);
                    border-left: 8px solid #ff6b6b; 
                    padding: 20px; 
                    margin-bottom: 25px; 
                    border-radius: 15px; 
                    box-shadow: 0 10px 20px rgba(0,0,0,0.1);
                    transition: transform 0.3s ease;
                }
                .day-section:hover {
                    transform: translateY(-5px);
                }
                .day-section h3 { 
                    color: #d63384; 
                    margin-top: 0; 
                    font-size: 1.4em;
                    text-shadow: 1px 1px 2px rgba(0,0,0,0.1);
                }
                .day-section ul { 
                    list-style-type: none; 
                    padding: 0; 
                }
                .day-section ul li { 
                    background: rgba(255,255,255,0.8); 
                    margin-bottom: 15px; 
                    padding: 15px; 
                    border-radius: 10px; 
                    border: 2px solid #ff6b6b;
                    box-shadow: 0 5px 10px rgba(0,0,0,0.1);
                }
                .day-section ul li strong { 
                    color: #d63384; 
                    font-size: 1.1em;
                }
                .day-section p { 
                    margin-bottom: 8px; 
                    font-size: 1.05em;
                }
                .price-justification {
                    background: linear-gradient(135deg, #ffecd2 0%, #fcb69f 100%);
                    padding: 15px;
                    border-radius: 10px;
                    margin: 15px 0;
                    border-right: 5px solid #ff6b6b;
                    font-weight: bold;
                    font-size: 1.1em;
                    box-shadow: 0 5px 10px rgba(0,0,0,0.1);
                }
                
                /* Navigation Styles */
                .main-nav {
                    background: linear-gradient(135deg, #ff6b6b, #ee5a24);
                    padding: 20px 0;
                    margin-bottom: 30px;
                    border-radius: 20px;
                    box-shadow: 0 15px 30px rgba(0,0,0,0.2);
                }
                
                .nav-container {
                    max-width: 1200px;
                    margin: 0 auto;
                    display: flex;
                    justify-content: space-between;
                    align-items: center;
                    padding: 0 20px;
                }
                
                .logo {
                    color: white;
                    font-size: 2em;
                    font-weight: bold;
                    text-decoration: none;
                    text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
                }
                
                .nav-list {
                    display: flex;
                    list-style: none;
                    margin: 0;
                    padding: 0;
                    gap: 30px;
                }
                
                .nav-item {
                    position: relative;
                }
                
                .nav-link {
                    color: white;
                    text-decoration: none;
                    font-weight: bold;
                    font-size: 1.1em;
                    padding: 10px 20px;
                    border-radius: 25px;
                    transition: all 0.3s ease;
                    text-shadow: 1px 1px 2px rgba(0,0,0,0.3);
                }
                
                .nav-link:hover {
                    background: rgba(255,255,255,0.2);
                    transform: translateY(-2px);
                }
                
                .nav-dropdown {
                    position: relative;
                }
                
                .dropdown-content {
                    display: none;
                    position: absolute;
                    top: 100%;
                    left: 0;
                    background: white;
                    min-width: 250px;
                    border-radius: 15px;
                    box-shadow: 0 10px 25px rgba(0,0,0,0.2);
                    z-index: 1000;
                    padding: 10px 0;
                }
                
                .nav-dropdown:hover .dropdown-content {
                    display: block;
                }
                
                .dropdown-link {
                    color: #333;
                    text-decoration: none;
                    display: block;
                    padding: 12px 20px;
                    transition: all 0.3s ease;
                    border-radius: 10px;
                    margin: 0 10px;
                }
                
                .dropdown-link:hover {
                    background: #ff6b6b;
                    color: white;
                    transform: translateX(5px);
                }
                
                .lang-switch {
                    color: white;
                    text-decoration: none;
                    font-weight: bold;
                    padding: 10px 20px;
                    border: 2px solid white;
                    border-radius: 25px;
                    transition: all 0.3s ease;
                }
                
                .lang-switch:hover {
                    background: white;
                    color: #ff6b6b;
                }
            </style>
        </head>
        <body>
            <header class="main-nav">
                <nav class="nav-container">
                    <a href="index.html" class="logo">לימור שקד</a>
                    <ul class="nav-list">
                        <li class="nav-item"><a href="index.html" class="nav-link">דף הבית</a></li>
                        <li class="nav-item"><a href="about.html" class="nav-link">אודות</a></li>
                        <li class="nav-item"><a href="products.html" class="nav-link">מוצרים</a></li>
                        <li class="nav-item"><a href="science.html" class="nav-link">המדע שלנו</a></li>
                        <li class="nav-item nav-dropdown">
                            <a href="marketing-plan.html" class="nav-link">תוכנית שיווק</a>
                            <div class="dropdown-content">
                                <a href="marketing-weeks/week-1.html" class="dropdown-link">180 פוסטים יומיים</a>
                                <a href="daily_life_tiktok_180_days_complete.html" class="dropdown-link">180 ימי טיקטוק - מחיי היום יום</a>
                                <a href="tiktok_script_example_detailed.html" class="dropdown-link">דוגמאות תסריטים</a>
                                <a href="marketing-tips.html" class="dropdown-link">טיפים מקצועיים</a>
                            </div>
                        </li>
                        <li class="nav-item"><a href="../../en/index.html" class="lang-switch">EN</a></li>
                    </ul>
                </nav>
            </header>
            <div class="container">
                <h1>🎬 תוכנית 180 ימי טיקטוק מחיי היום יום - עצות קוסמטיקה מקצועיות! 🎬</h1>
                <p style="text-align: center; font-size: 1.2em; color: #666; margin-bottom: 40px;">
                    כל יום עם תרחיש מחיי היום יום וטיפים מקצועיים מהפייסבוק של לימור שקד!
                </p>
        """
        
        for i in range(1, num_days + 1):
            html_content += f"""
                <div class="day-section">
                    {generate_daily_life_script(i)}
                </div>
            """
        
        html_content += """
            </div>
        </body>
        </html>
        """
        
        return html_content
    
    # יצירת התוכן
    print("🎬 יוצר 180 ימי טיקטוק מחיי היום יום עם עצות קוסמטיקה מקצועיות...")
    daily_life_tiktok_html = create_html_for_daily_life_tiktok_plan(180)
    
    # שמירת הקובץ
    file_name = "daily_life_tiktok_180_days_complete.html"
    with open(file_name, "w", encoding="utf-8") as f:
        f.write(daily_life_tiktok_html)
    
    print("✅ כל 180 הימים נוצרו עם תרחישי יום יום וטיפים מקצועיים!")
    print(f"📁 הקובץ נשמר כ: {file_name}")
    print("🎯 כל יום עם תרחיש ייחודי מחיי היום יום!")
    print("🔥 מוכן להפוך לויראלי עם תוכן אותנטי ומקצועי!")

if __name__ == "__main__":
    create_daily_life_tiktok_180_days()


