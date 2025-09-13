#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
תוכנית 180 יום טיקטוק ויראלית עם הומור, פאנץ' והפתעות!
כל יום משלב טרנדים לוהטים, הומור ויראלי ומוצרים מקצועיים של לימור שקד
"""

import random

def create_viral_humor_180_days():
    """יצירת תוכן ויראלי עם הומור ופאנץ'"""
    
    # פורמטים ויראליים לוהטים
    viral_formats = [
        "POV: You're...",
        "Things that just make sense:",
        "Plot twist:",
        "This is why I'm...",
        "Things that hit different:",
        "Unpopular opinion:",
        "Day in my life:",
        "Before vs After:",
        "Things I wish I knew:",
        "Things that aged poorly:",
        "Wait for it...",
        "You won't believe what happened next:",
        "The secret that changed everything:",
        "This is why my skin...",
        "Things that make me go WTF:",
        "The truth nobody tells you:",
        "Things that are just... different:",
        "This is why I'm obsessed:",
        "Things that actually work:",
        "The hack that changed my life:"
    ]
    
    # הוקים ויראליים מצחיקים
    viral_hooks = [
        "חכו לזה... זה הולך לשנות לכן את החיים!",
        "אתם לא תאמינו מה קרה כשניסיתי את זה...",
        "זה הסוד שאף אחד לא רוצה שתדעו!",
        "האמת המזעזעת על מוצרי יופי זולים...",
        "זה למה העור שלי נראה כמו של תינוק!",
        "הטוויסט המפתיע שגרם לי לזרוק הכל לפח!",
        "זה הסוד שהפך אותי לאובססיבית!",
        "האמת הכואבת על מה שאתן שמות על הפנים...",
        "זה למה אני משלמת פי 16 יותר!",
        "הסוד שהפך את העור שלי לזוהר!",
        "זה למה אני לא קונה יותר מהסופר!",
        "האמת המזעזעת על קרמים זולים...",
        "זה הסוד שהפך אותי למקצוענית!",
        "הטוויסט שגרם לי לזרוק 500 שקל לפח!",
        "זה למה העור שלי נראה כמו של מלכה!",
        "הסוד שאף קוסמטיקאית לא רוצה שתדעו!",
        "זה למה אני משלמת על איכות!",
        "האמת הכואבת על מה שאתן עושות לעצמכן...",
        "זה הסוד שהפך אותי לאובססיבית ליופי!",
        "הטוויסט שגרם לי להבין הכל!"
    ]
    
    # בדיחות ופאנץ'ים
    humor_punchlines = [
        "Plot twist: המוצר היקר הוא בעצם זול יותר לשימוש!",
        "Wait for it... העור שלי התחיל לזרוח כמו פנס!",
        "You won't believe this... הלקוחה שלי חשבה שאני בת 25!",
        "The truth: המוצר הזול עלה לי פי 3 יותר!",
        "Plot twist: זה לא קסם, זה מדע!",
        "Wait for it... העור שלי הפך לזוהר כמו יהלום!",
        "You won't believe this... הלקוחה שלי שאלה אם אני בת 20!",
        "The truth: המוצר היקר שווה כל שקל!",
        "Plot twist: זה לא יופי, זה מדע!",
        "Wait for it... העור שלי הפך למושלם!",
        "You won't believe this... הלקוחה שלי חשבה שאני אחות שלי!",
        "The truth: איכות שווה השקעה!",
        "Plot twist: זה לא יופי, זה אמנות!",
        "Wait for it... העור שלי הפך לזוהר!",
        "You won't believe this... הלקוחה שלי שאלה אם אני בת 18!",
        "The truth: המוצר היקר שווה כל שקל!",
        "Plot twist: זה לא יופי, זה מדע!",
        "Wait for it... העור שלי הפך למושלם!",
        "You won't believe this... הלקוחה שלי חשבה שאני אחות שלי!",
        "The truth: איכות שווה השקעה!"
    ]
    
    # מוצרים מקצועיים של לימור שקד
    premium_products = [
        {
            "product": "סרום ויטמין C בריכוז 20% עם פפטידים",
            "vs_cheap": "קרם ויטמין C מהסופר פארם (2% ריכוז)",
            "benefit": "חדירה עמוקה פי 10 יותר טובה",
            "price": "₪800",
            "cheap_price": "₪50",
            "justification": "מחקר של 3 שנים + רכיבים פעילים בריכוז גבוה"
        },
        {
            "product": "טיפול מיקרוניידלינג מקצועי",
            "vs_cheap": "דרמה רולר זול מאליאקספרס",
            "benefit": "תוצאות פי 20 יותר טובות",
            "price": "₪1,200",
            "cheap_price": "₪80",
            "justification": "טכנולוגיה מקצועית + מכשיר מתקדם"
        },
        {
            "product": "סרום רטינול בריכוז 1%",
            "vs_cheap": "קרם רטינול מהפארם (0.1% ריכוז)",
            "benefit": "תוצאות פי 10 יותר מהירות",
            "price": "₪600",
            "cheap_price": "₪40",
            "justification": "ריכוז גבוה + טכנולוגיה מתקדמת"
        },
        {
            "product": "טיפול רדיו פריקוונסי",
            "vs_cheap": "מסכת פנים מהסופר",
            "benefit": "הרמת עור מיידית",
            "price": "₪800",
            "cheap_price": "₪30",
            "justification": "טכנולוגיה מקצועית + תוצאות מיידיות"
        },
        {
            "product": "סרום חומצה היאלורונית",
            "vs_cheap": "קרם לחות רגיל",
            "benefit": "הלחות נשארת 24 שעות",
            "price": "₪400",
            "cheap_price": "₪25",
            "justification": "חומצה היאלורונית טהורה + טכנולוגיה מתקדמת"
        }
    ]
    
    def generate_viral_script(day_number):
        """יצירת תסריט ויראלי עם הומור ופאנץ'"""
        
        # בחירת פורמט ויראלי
        format_choice = random.choice(viral_formats)
        hook_choice = random.choice(viral_hooks)
        punchline_choice = random.choice(humor_punchlines)
        product_choice = random.choice(premium_products)
        
        # יצירת הוק ייחודי
        unique_hook = f"יום {day_number}: {hook_choice}"
        
        # יצירת תוכן ויראלי
        script_content = f"""
        <h3>{unique_hook}</h3>
        <p><strong>🎬 פורמט:</strong> {format_choice} {product_choice['product']}</p>
        <p><strong>🎵 מוזיקה:</strong> Trending upbeat / mysterious track</p>
        <p><strong>🏷️ השטאגים:</strong> #לימורשקד #טיפיופי #עורמושלם #סודותיופי #טיקטוקישראל #יופיוטיפוח #מוצריטיפוח #skincaresecrets #viralbeauty #plotwist #waitforit #youwontbelieve #pov #thingshittdifferent</p>
        <p><strong>💬 CTA:</strong> "איזה סוד אתן רוצות שאחשוף ביום הבא? ספרו לי בתגובות!"</p>

        <h4>תסריט מפורט עם הומור ופאנץ':</h4>
        <ul>
            <li><strong>0-3 שניות (פתיחה ויראלית):</strong>
                <p><strong>ויזואל:</strong> לימור מופיעה עם הבעת פנים דרמטית, מחזיקה {product_choice['product']} ביד אחת ו{product_choice['vs_cheap']} ביד השנייה. זום מהיר על הפנים.</p>
                <p><strong>טקסט:</strong> "{format_choice} אתן משלמות {product_choice['cheap_price']} על {product_choice['vs_cheap']}..."</p>
                <p><strong>הוראות מצלמה:</strong> צילום קרוב, תנועה מהירה בין הידיים.</p>
                <p><strong>הוראות תאורה:</strong> תאורה דרמטית עם ניגודיות גבוהה.</p>
            </li>
            <li><strong>3-8 שניות (בניית מתח):</strong>
                <p><strong>ויזואל:</strong> לימור מצביעה על המוצר הזול, עושה פרצוף "WTF", ואז מצביעה על המוצר המקצועי עם חיוך רחב.</p>
                <p><strong>טקסט:</strong> "...ואני משלמת {product_choice['price']} על {product_choice['product']}..."</p>
                <p><strong>הוראות מצלמה:</strong> מעבר מהיר בין המוצרים, הבעות פנים מוגזמות.</p>
                <p><strong>הוראות תאורה:</strong> תאורה רכה על המוצר המקצועי.</p>
            </li>
            <li><strong>8-15 שניות (הפיתוח):</strong>
                <p><strong>ויזואל:</strong> לימור מדגימה מריחה של המוצר הזול על עורה, עושה פרצוף "meh", ואז מדגימה את המוצר המקצועי עם הבעת פנים מרשימה.</p>
                <p><strong>טקסט:</strong> "חכו לזה... {product_choice['benefit']}!"</p>
                <p><strong>הוראות מצלמה:</strong> צילום תקריב של המריחה, הבעות פנים מוגזמות.</p>
                <p><strong>הוראות תאורה:</strong> תאורה בהירה ונקייה.</p>
            </li>
            <li><strong>15-25 שניות (הפאנץ' הגדול):</strong>
                <p><strong>ויזואל:</strong> לימור מדגימה את התוצאות - עור זוהר לעומת עור עייף. חיוך רחב וניצוץ בעיניים.</p>
                <p><strong>טקסט:</strong> "{punchline_choice}"</p>
                <p><strong>הוראות מצלמה:</strong> צילום תקריב של התוצאות, מעבר מהיר בין לפני ואחרי.</p>
                <p><strong>הוראות תאורה:</strong> תאורה מחמיאה על התוצאות.</p>
            </li>
            <li><strong>25-30 שניות (סיכום ויראלי):</strong>
                <p><strong>ויזואל:</strong> לימור מסכמת, מביטה ישירות למצלמה עם חיוך מסתורי. כיתוב על המסך: "הסוד הבא מחר!"</p>
                <p><strong>טקסט:</strong> "רוצות לגלות את הסוד המלא? לינק בביו! והסוד הבא מחר..."</p>
                <p><strong>הוראות מצלמה:</strong> צילום יציב, קלוז-אפ על הפנים.</p>
                <p><strong>הוראות תאורה:</strong> תאורה אחידה וטבעית.</p>
            </li>
        </ul>
        
        <div class="price-justification">
            <strong>💰 הצדקת מחיר:</strong> {product_choice['justification']}
        </div>
        """
        
        return script_content
    
    def create_html_for_viral_tiktok_plan(num_days=180):
        """יצירת HTML עם תוכן ויראלי"""
        
        html_content = """
        <!DOCTYPE html>
        <html lang="he" dir="rtl">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>תוכנית 180 ימי טיקטוק ויראלית - הומור ופאנץ'</title>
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
                                <a href="viral_humor_tiktok_180_days_complete.html" class="dropdown-link">180 ימי טיקטוק - ויראלי עם הומור</a>
                                <a href="tiktok_script_example_detailed.html" class="dropdown-link">דוגמאות תסריטים</a>
                                <a href="marketing-tips.html" class="dropdown-link">טיפים מקצועיים</a>
                            </div>
                        </li>
                        <li class="nav-item"><a href="../../en/index.html" class="lang-switch">EN</a></li>
                    </ul>
                </nav>
            </header>
            <div class="container">
                <h1>🎬 תוכנית 180 ימי טיקטוק ויראלית - הומור ופאנץ'! 🎬</h1>
                <p style="text-align: center; font-size: 1.2em; color: #666; margin-bottom: 40px;">
                    כל יום עם תוכן ויראלי, הומור מצחיק ופאנץ' מפתיע שיגרום לצופים לרצות לראות עוד!
                </p>
        """
        
        for i in range(1, num_days + 1):
            html_content += f"""
                <div class="day-section">
                    {generate_viral_script(i)}
                </div>
            """
        
        html_content += """
            </div>
        </body>
        </html>
        """
        
        return html_content
    
    # יצירת התוכן
    print("🎬 יוצר 180 ימי טיקטוק ויראליים עם הומור ופאנץ'...")
    viral_tiktok_html = create_html_for_viral_tiktok_plan(180)
    
    # שמירת הקובץ
    file_name = "viral_humor_tiktok_180_days_complete.html"
    with open(file_name, "w", encoding="utf-8") as f:
        f.write(viral_tiktok_html)
    
    print("✅ כל 180 הימים נוצרו עם תוכן ויראלי, הומור ופאנץ'!")
    print(f"📁 הקובץ נשמר כ: {file_name}")
    print("🎯 כל יום עם פורמט ויראלי, הומור מצחיק ופאנץ' מפתיע!")
    print("🔥 מוכן להפוך לויראלי עם עשרות אלפי לייקים!")

if __name__ == "__main__":
    create_viral_humor_180_days()


