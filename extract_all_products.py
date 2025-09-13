import re
import json
import os

def clean_inci_final(inci_text):
    """ניקוי סופי של INCI - הסרת מילים שאינן רכיבים"""
    # הסרת מילים שאינן רכיבים
    unwanted_words = [
        'Repairing', 'Renewal', 'Cream', 'Serum', 'Advanced', 'Firming', 
        'Ultra', 'Lift', 'Contour', 'Defining', 'Moisturizer', 'RADIANCE',
        'Deeply', 'Hydrating', 'and', 'the', 'for', 'with', 'Anti-Aging'
    ]
    
    for word in unwanted_words:
        inci_text = re.sub(rf'\b{word}\b', '', inci_text, flags=re.IGNORECASE)
    
    # ניקוי רווחים וסימנים מיותרים
    inci_text = re.sub(r'\s+', ' ', inci_text)
    inci_text = re.sub(r',\s*,', ',', inci_text)
    inci_text = re.sub(r'^\s*,|,\s*$', '', inci_text)
    
    return inci_text.strip()

def extract_inci_from_lines(lines, start_line_idx):
    """חילוץ INCI משורות - מתחיל מהשורה עם INGREDIENTS"""
    inci_parts = []
    
    # התחלה מהשורה עם INGREDIENTS
    first_line = lines[start_line_idx]
    ingredients_match = re.search(r'INGREDIENTS:\s*(.+)', first_line)
    if ingredients_match:
        first_part = ingredients_match.group(1)
        first_part = re.sub(r'[\u202a-\u202e\u2066-\u2069]', '', first_part)
        first_part = first_part.strip()
        if first_part:
            inci_parts.append(first_part)
    
    # המשך לשורות הבאות
    for i in range(start_line_idx + 1, len(lines)):
        line = lines[i].strip()
        
        # עצירה אם מגיעים לחלק חדש
        if any(keyword in line for keyword in ['אזהרות', 'מיוצר', 'הוראות שימוש', 'רכיבים פעילים']):
            break
            
        # חילוץ רכיבי INCI
        if re.search(r'\u202b\u202a[A-Z]', line):
            english_part = re.search(r'\u202b\u202a([A-Za-z0-9\s,\-/()]+)', line)
            if english_part:
                ingredient_text = english_part.group(1)
                ingredient_text = re.sub(r'[\u202a-\u202e\u2066-\u2069]', '', ingredient_text)
                ingredient_text = ingredient_text.strip()
                
                if (ingredient_text and 
                    ',' in ingredient_text and
                    not re.search(r'(ML|FL\.OZ|הוראות|אזהרות)', ingredient_text)):
                    inci_parts.append(ingredient_text)
    
    # חיבור וניקוי
    full_inci = ' '.join(inci_parts)
    return clean_inci_final(full_inci) if full_inci else 'TODO'

def extract_product_data(file_path):
    """חילוץ מידע מלא מקובץ"""
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    content = ''.join(lines)
    
    # חיפוש שורה עם INGREDIENTS
    ingredients_line = -1
    for i, line in enumerate(lines):
        if 'INGREDIENTS:' in line:
            ingredients_line = i
            break
    
    # חילוץ INCI
    if ingredients_line >= 0:
        inci = extract_inci_from_lines(lines, ingredients_line)
    else:
        inci = 'TODO'
    
    # חילוץ נפח
    volume_match = re.search(r'(\d+\s*ML.*?FL\.OZ)', content)
    volume = volume_match.group(1).strip() if volume_match else 'TODO'
    
    # חילוץ אזהרות
    warnings_match = re.search(r'אזהרות:\s*(.+?)(?=מיוצר|$)', content, re.DOTALL)
    if warnings_match:
        warnings = warnings_match.group(1).strip()
        warnings = re.sub(r'[\u202a-\u202e\u2066-\u2069]', '', warnings)
        warnings = re.sub(r'\s+', ' ', warnings)
    else:
        warnings = 'TODO'
    
    # חילוץ הוראות שימוש
    directions_match = re.search(r'הוראות שימוש:\s*(.+?)(?=INGREDIENTS|אזהרות|רכיבים פעילים)', content, re.DOTALL)
    if directions_match:
        directions = directions_match.group(1).strip()
        directions = re.sub(r'[\u202a-\u202e\u2066-\u2069]', '', directions)
        directions = re.sub(r'\s+', ' ', directions)
    else:
        directions = 'TODO'
    
    return {
        'inci': inci,
        'volume': volume,
        'warnings': warnings,
        'directions': directions
    }

# מיפוי קבצים למוצרים
file_to_product = {
    'LimorShaked-1-Creams.txt': 'ko-pha-ngan-hydrate',
    'LimorShaked-1-Serums.txt': 'ko-samui-skin-tight', 
    'LimorShaked-2-Creams.txt': 'bangkok-renew',
    'LimorShaked-2-Serums.txt': 'thai-glow-serum',
    'LimorShaked-3-Creams.txt': 'chang-mai-spf',
    'LimorShaked-3-Serums.txt': 'ko-chang-acurenew',
    'LimorShaked-4-Creams.txt': 'pai-neck',
    'LimorShaked-5-Creams.txt': 'krabi-fade',
    'LimorShaked-6-Creams.txt': 'khao-sok-relax',
    'LimorShaked-7-Creams.txt': 'chang-rai-foam',
    'LimorShaked-8-Creams.txt': 'koh-phi-phi-clear',
    'LimorShaked-Cleansers-1.txt': 'chang-rai-foam',  # זה ינוסף לנתונים הקיימים
    'LimorShaked-Cleansers-2.txt': 'koh-phi-phi-clear'  # זה ינוסף לנתונים הקיימים
}

print("🔍 מחלץ מידע מכל קבצי ה-PDF...")
results = {}

for filename, product_id in file_to_product.items():
    file_path = f'ocr/{filename}'
    if os.path.exists(file_path):
        print(f"📄 מעבד: {filename} -> {product_id}")
        data = extract_product_data(file_path)
        
        # אם זה מוצר שכבר קיים (למשל cleanser), נוסיף מידע נוסף
        if product_id in results:
            # נשווה ונבחר את המידע הטוב יותר
            existing = results[product_id]
            if data['inci'] != 'TODO' and existing['inci'] == 'TODO':
                existing['inci'] = data['inci']
            if data['volume'] != 'TODO' and existing['volume'] == 'TODO':
                existing['volume'] = data['volume']
            # עבור cleanser נוסיף גם volume שני
            if 'cleanser' in filename.lower():
                existing['cleanser_volume'] = data['volume']
        else:
            results[product_id] = data
        
        # הדפסת תוצאות
        print(f"   Volume: {data['volume']}")
        print(f"   INCI: {data['inci'][:80]}...")
        print()

# שמירת התוצאות
with open('extracted_pdf_final.json', 'w', encoding='utf-8') as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

print(f"✅ הושלם! נשמרו נתונים עבור {len(results)} מוצרים ב-extracted_pdf_final.json")

# הדפסת סיכום
print("\n📊 סיכום המוצרים:")
for product_id, data in results.items():
    print(f"- {product_id}: {data['volume']}")










