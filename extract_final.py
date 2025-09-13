import re
import json
import os

def extract_inci_from_lines(lines, start_line_idx):
    """חילוץ INCI משורות - מתחיל מהשורה עם INGREDIENTS"""
    inci_parts = []
    
    # התחלה מהשורה עם INGREDIENTS
    first_line = lines[start_line_idx]
    # חילוץ החלק הראשון של INCI מהשורה הראשונה
    ingredients_match = re.search(r'INGREDIENTS:\s*(.+)', first_line)
    if ingredients_match:
        first_part = ingredients_match.group(1)
        # ניקוי RTL characters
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
            
        # חילוץ רכיבי INCI בלבד
        # מחפשים שורות שמתחילות עם RTL characters ומכילות רכיבים
        if re.search(r'\u202b\u202a[A-Z]', line):
            # חילוץ החלק האנגלי
            english_part = re.search(r'\u202b\u202a([A-Za-z0-9\s,\-/()]+)', line)
            if english_part:
                ingredient_text = english_part.group(1)
                # ניקוי וסינון
                ingredient_text = re.sub(r'[\u202a-\u202e\u2066-\u2069]', '', ingredient_text)
                ingredient_text = ingredient_text.strip()
                
                # בדיקה שזה באמת נראה כמו רכיבי INCI
                if (ingredient_text and 
                    ',' in ingredient_text and
                    not re.search(r'(ML|FL\.OZ|הוראות|אזהרות)', ingredient_text)):
                    inci_parts.append(ingredient_text)
    
    # חיבור כל החלקים
    full_inci = ' '.join(inci_parts)
    
    # ניקוי סופי
    full_inci = re.sub(r'\s+', ' ', full_inci)
    full_inci = re.sub(r',\s*,', ',', full_inci)
    full_inci = full_inci.strip().strip(',')
    
    return full_inci if full_inci else 'TODO'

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

# בדיקה על קובץ אחד
print("🧪 בדיקה מפורטת על קובץ ראשון...")
result = extract_product_data('ocr/LimorShaked-1-Creams.txt')

print(f"📏 Volume: {result['volume']}")
print(f"🧬 INCI: {result['inci']}")
print(f"⚠️ Warnings: {result['warnings'][:100]}...")
print(f"📋 Directions: {result['directions'][:100]}...")

print("\n✅ בדיקה הושלמה!")










