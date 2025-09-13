import json
import re

def clean_inci_hebrew(inci_text):
    """ניקוי עברית מ-INCI"""
    if inci_text == 'TODO':
        return inci_text
    
    # הסרת טקסט עברי
    inci_text = re.sub(r'[א-ת\u0590-\u05FF\u200E\u200F\u202A-\u202E\u2066-\u2069]+', '', inci_text)
    
    # הסרת מילים שאינן רכיבים
    unwanted_words = [
        'דרך', 'במחקרים', 'קליניים', 'מתקדמות', 'מאמינה', 'אישה', 'ראויה',
        'עוצמתיים', 'אפילציה', 'הבהרה', 'ועוד', 'Formula', 'Stabilized', 'Vitamin',
        'סדרת', 'מוצרים', 'פורצת', 'המגובה', 'Décolleté', 'וטכנולוגיות',
        'sebum', 'balance', 'Reactive', 'Skin'
    ]
    
    for word in unwanted_words:
        inci_text = re.sub(rf'\b{word}\b', '', inci_text, flags=re.IGNORECASE)
    
    # ניקוי סימנים מיותרים
    inci_text = re.sub(r'[.–,\s]+', ' ', inci_text)
    inci_text = re.sub(r'\s+', ' ', inci_text)
    inci_text = re.sub(r'^\s*[,\s]+|[,\s]+\s*$', '', inci_text)
    
    # החזרת פסיקים במקומות הנכונים
    inci_text = re.sub(r'\s+', ', ', inci_text)
    inci_text = re.sub(r',\s*,', ',', inci_text)
    
    return inci_text.strip()

# קריאת הקובץ הקיים
with open('extracted_pdf_final.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

print("🧹 מנקה INCI מעברית ומילים מיותרות...")

cleaned_count = 0
for product_id, product_data in data.items():
    original_inci = product_data['inci']
    cleaned_inci = clean_inci_hebrew(original_inci)
    
    if cleaned_inci != original_inci:
        product_data['inci'] = cleaned_inci
        cleaned_count += 1
        print(f"✅ נוקה: {product_id}")
        print(f"   לפני: {original_inci[:80]}...")
        print(f"   אחרי: {cleaned_inci[:80]}...")
        print()

# שמירת הקובץ המעודכן
with open('extracted_pdf_cleaned.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print(f"✅ הושלם! נוקו {cleaned_count} מוצרים")
print("📁 נשמר ב-extracted_pdf_cleaned.json")

# הדפסת דוגמאות
print("\n📋 דוגמאות INCI נקיות:")
for product_id, product_data in data.items():
    if product_data['inci'] != 'TODO':
        print(f"- {product_id}: {product_data['inci'][:60]}...")
        if len([p for p in data.values() if p['inci'] != 'TODO']) >= 3:
            break










