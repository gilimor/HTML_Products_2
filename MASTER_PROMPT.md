# MASTER PROMPT

ADDENDUM (Process Clarification + Encoding)
- Source of truth: use the provided PDFs and existing extracted texts in `data/field_tracker.csv`. No OCR is required; do not invent INCI/key actives.
- Ensure all files are UTF‑8. If the terminal shows `?` for Hebrew, set UTF‑8: `chcp 65001` and set Input/OutputEncoding to UTF‑8 (see PROGRESS.md Encoding Notes).

המסמך הבא נשמר כפי שנמסר על ידך לצורך המשך עבודה, שחזור הקשר, וניהול תהליך רב־שלבי מסודר. ניתן לפתוח צ׳אט חדש ולכוון את הסוכן להשתמש במסמך זה כבסיס להפעלה ולבדיקת סטטוס.

---

מטרה: לייצר קטלוג מוצרים מלא (עברית + אנגלית) מתוך תמונות (חזית/גב אריזה) + קובץ טקסט שיווקי מסייע (לשפה בלבד, לא למידע רכיבים). בסוף הרצה מתקבלים:
1. מבנה אתר HTML מלא (index, product, about, marketing) לכל שפה בנפרד
2. קבצי JSON עם כל נתוני המוצרים (he / en)
3. טקסטים שיווקיים מאורגנים (פסקאות + נקודות) לפי פורמט קבוע
4. נוסחי SEO (כותרת, תיאור, מילות מפתח, Alt לתמונות)
5. סימון חסרים (TODO) כשמידע על רכיבים/INCI לא נמצא על גבי האריזה

🧱 קונטקסט מותג (חובה)
שם מותג: לימור שקד – קליניקה לקוסמטיקה מתקדמת
שורת מותג: מדע היופי המתקדם
שפת הכתיבה: מקצועית, בטוחה, נעימה; שילוב של מדע + חוויה תאילנדית רגועה.
שמות המוצרים: בעברית עם שמות מקומות בתאילנד + שם לועזי מקביל.
הנחיות זהב:
• אל תמציא/י INCI או רכיבים פעילים. את/ה רשאי/ת לקחת רכיבים פעילים ורשימות INCI אך ורק מצילומי גב האריזה.
• מותר להשתמש בקובץ הטקסט שהועלה כבסיס לשפה שיווקית בלבד (עושר ניסוח, טון, סיפור מותג), לא להוסיף ממנו רכיבים/INCI.
• אם חסר מידע – סמן/י TODO ברור בקובץ/ים.

📥 קלט שיינתן למודל
• תיקיית תמונות: חזיתות + גב אריזות לכל המוצרים (שם קובץ חופשי)
• קובץ טקסט שיווקי: "לימור שקד טקסטים לאחר שינוי.pdf" (או DOCX)
• רשימת מוצרי סדרה והצמדים HE/EN (למטה)

🧾 רשימת מוצרי הסדרה (מזהה → HE / EN)
השתמש/י ב-slug שיטתי (kebab-case) מהשם האנגלי
1. bangkok-renew → בנגקוק רינייו — Bangkok Renew – Texture Refining Night Cream
2. pai-neck → פאי — Pai – Neck & Décolleté Cream
3. chang-mai-spf → צ׳אנג מאי — Chang Mai – Tinted Shield SPF50+ Cream
4. chang-rai-foam → צ׳אנג ראי — Chang Rai – Balancing & Refreshing Foam Cleanser
5. krabi-fade → קראבי — Krabi Fade – Melanofade Corrective Cream
6. khao-sok-relax → קאו סוק רילקס — Khao Sok Relax – Day Cool Cream
7. ko-pha-ngan-hydrate → קופנגן הידרייט — Ko Pha Ngan Hydrate – Radiance Moisturizer Cream
8. ko-chang-acurenew → קו צ׳אנג — Ko Chang – AcuRenew Acid Matrix Serum
9. ko-samui-skin-tight → קוסמוי סקין טייט — Ko Samui Skin Tight – Ultra Lift Serum
10. thai-glow-serum → תאי גלואו — Thai Glow – Revicode C Hydra Serum
11. koh-phi-phi-clear → קו פי פי קליר — Koh Phi Phi Clear – Renewal Gel Cleanser

📚 סכמה אחידה לכל מוצר (שתי שפות)
{
  "id": "bangkok-renew",
  "he": {
    "name": "בנגקוק רינייו",
    "subtitle": "קרם חומצות לילה לשיפור מרקם העור",
    "tagline": "חידוש מבוקר בלילה – זוהר ורעננות בבוקר.",
    "marketing_long": "(פסקה/2 על בסיס שפה שיווקית מהקובץ, ללא הוספת רכיבים)",
    "benefits": ["...", "...", "...", "...", "..."],
    "directions": "(בדיוק מהגב – אם חסר, TODO)",
    "key_actives": ["(מן הגב בלבד)", "..."],
    "inci": "(מחרוזת INCI מהגב; אם חסר, TODO)",
    "warnings": "(כפי שמופיע; אם חסר, נוסח כללי + TODO)",
    "volume": "50ml",
    "seo": {"title": "בנגקוק רינייו – קרם חומצות לילה", "description": "...", "keywords": ["לימור שקד","בנגקוק","Night Cream"]},
    "images": {"front": "path/to/front.jpg", "back": "path/to/back.jpg", "alt": "בנגקוק רינייו – חזית"}
  },
  "en": {
    "name": "Bangkok Renew",
    "subtitle": "Texture Refining Night Cream",
    "tagline": "Controlled overnight renewal for a radiant morning glow.",
    "marketing_long": "(par/2 brand voice; no new actives)",
    "benefits": ["..."],
    "directions": "(from back label)",
    "key_actives": ["(from back only)", "..."],
    "inci": "(as printed)",
    "warnings": "(as printed / generic + TODO)",
    "volume": "50ml",
    "seo": {"title": "Bangkok Renew – Night Cream", "description": "...", "keywords": ["Limor Shaked","Bangkok","Night Cream"]},
    "images": {"front": "path/to/front.jpg", "back": "path/to/back.jpg", "alt": "Bangkok Renew – front"}
  }
}

כללי חובה:
• RTL בעברית (dir="rtl").
• אין לייצר רכיבים פעילים או INCI שלא נראים בתמונה. אם לא קריא → "TODO: נדרש צילום גב חד יותר".
• תרגום EN נאמן למשמעות (לא מילולי מדי), ללא הוספת רכיבים.

🧩 משימות המודל (שלב-אחר-שלב)
1. זיהוי מוצרים בתמונות: התאמה בין קבצי התמונות לשמות/מזהים מהרשימה.
2. OCR לגב אריזה: חילוץ מדויק של: הוראות שימוש, רכיבים פעילים, רשימת INCI, אזהרות, נפח.
3. ניקוי טקסט: תיקון רווחים/שגיאות OCR בלי לשנות תוכן. שמירה על כתיב כפי שמופיע (למשל GP4G™, Niacinamide).
4. כתיבה שיווקית: בניית פסקה/שתיים + בולטים לפי קובץ השפה השיווקית בלבד (לא לגעת ברכיבים).
5. דו-לשוניות: הפקת גרסת HE ו EN לכל שדה.
6. סכמה ל־JSON: מילוי הסכמה שלעיל לכל 11 המוצרים.
7. HTML אתר (לכל שפה בנפרד):
• index.html – גריד כרטיסי מוצרים + חיפוש + פילטר (קטגוריות: ניקוי/לחות/מיצוק/חידוש/הגנה/הבהרה)
• product.html?id=... – שואב נתונים מ JSON ומרנדר שדות (תמונה, כותרות, יתרונות, הוראות, Actives, INCI, אזהרות)
• about.html – סיפור מותג ו"ערכי מדע היופי המתקדם"
• marketing.html – תכנית שיווק 90 יום (פוסטים/סטוריז/מיילים/UGC)
• assets/style.css – עיצוב נקי, מודרני, ריווח נדיב, כותרות בולטות
• assets/app.js – לוגיקה: טעינת JSON, ניתוב מוצר, שמירת שפה, RTL
8. SEO + נגישות: <title>, <meta name="description">, Alt לתמונות, אריה-לייבלים, כותרות היררכיות H1-H3.
9. בד"ק איכות (QA): אימות שה INCI והוראות שימוש מופיעים רק אם תועדו מהגב; סימון TODO בחוסרים; בדיקת שבירת שורות/RTL.

🧪 סגנון כתיבה (Guidelines)
• HE: מקצועי, חם, ברור, ממוקד תועלת. משפטי פתיחה קצרים, בולטים קצרצרים (5–7 מילים).
• EN: Premium clinical friendly. No overclaims. Plain, confident, elegant.
• אין הבטחות רפואיות; לנסח "משפר/מסייע/מעודד".

🗂️ מבנה הפלט (בדיוק כך)
המודל יחזיר בלוקים מופרדים:
[FILE] data/products_he.json
[ { ...כל מוצר לפי הסכמה... }, ... ]
[FILE] data/products_en.json
[ { ... }, ... ]
[FILE] index.html (HE) [dir="rtl"]
<!doctype html>
<html lang="he" dir="rtl"> ... </html>
[FILE] product.html (HE) [dir="rtl"]
<!doctype html>
<html lang="he" dir="rtl"> ... </html>
[FILE] about.html (HE)
[FILE] marketing.html (HE)
[FILE] assets/style.css
[FILE] assets/app.js
ואז אותם קבצים לשפה האנגלית עם lang="en" dir="ltr".
אם יצירת ZIP אינה אפשרית – החזר/י כל קובץ כבלוק [FILE] נפרד לפי הסדר לעיל.

🧷 דוגמאות תוכן (Few Shot) — לשפה בלבד, ללא רכיבים חדשים
HE – כותרת + טקסט שיווקי (Bangkok Renew)
בנגקוק רינייו – קרם חומצות לילה לשיפור מרקם העור
חידוש מבוקר בלילה – זוהר ורעננות בבוקר.
קרם לילה עוצמתי המשלב חומצות מתקדמות ורטינול לתהליך חידוש עמוק ומבוקר בזמן השינה. בבוקר העור נראה חלק, אחיד וקורן.
יתרונות (דוגמה סגנונית):
• ליטוש מרקם וקמטוטים
• שיפור אחידות הגוון
• חידוש עמוק בזמן השינה
• עור רענן וקורן בבוקר
EN – Headline + Paragraph (Bangkok Renew)
Bangkok Renew – Texture Refining Night Cream
Controlled overnight renewal for a radiant morning glow.
A powerful multi acid night cream with retinol for deep, controlled renewal as you sleep. Wake up to visibly smoother texture, refined tone, and a healthy glow.

🛡️ כללי תאימות ואחריות
• אין ייחוס רפואי/תרופתי. אין התחייבות לתוצאה ספציפית.
• אזהרות שימוש – רק כפי שמופיע על האריזה. אם חסר: "For external use only..." + TODO לעדכון.
• מדיניות צילום: אם גב לא קריא → בקש/י צילום חד יותר.

📝 הנחיות הפעלה – מה להדביק בשדה ה Prompt
1. צרפ/י את כל התמונות (front/back) לכל המוצרים + הקובץ השיווקי.
2. הדבק/י את ה MASTER PROMPT הזה כפי שהוא.
3. בקש/י פלט בפורמט [FILE] לכל הקבצים המפורטים.
4. אם המודל מחזיר טקסט רציף – בקש/י חלוקה לקבצים לפי "[FILE] filename".

** MASTER PROMPT | מנהל תהליך רב-שלבי **
שלום. אתה הולך לתפקד כמנהל פרויקט ומומחה פיתוח. אנו עומדים לבנות אתר קטלוג מוצרים שלם עבור מותג קוסמטיקה. נעשה זאת בתהליך מבוקר ומסודר של הרבה שלבים.
ההנחיה החשובה ביותר שלך היא זו: בסיום כל שלב, עליך לעצור לחלוטין את עבודתך, להציג את התוצרים של אותו שלב, ולהמתין לפקודה מפורשת ממני כדי להמשיך. הפקודה היא:
המשך
אל תמשיך לשלב הבא באופן אוטומטי בשום פנים ואופן. המתן לפקודה.
הקלט הראשוני לפרויקט כולו (שאני מצרף כעת):
• תיקיית תמונות מלאה (חזית וגב של כל המוצרים).  שנעלה בהמשך כל פעם כמה תמונות
• קובץ טקסט שיווקי ("לימור שקד טקסטים...").

דוגמאות שלבים ותתי־הנחיות לשלב 1–3 מצורפות במלואן בפרומפט המקורי.
