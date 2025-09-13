import re
import os
import json

def extract_product_info(file_path):
    """חילוץ מידע מקובץ OCR של מוצר"""
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # חיפוש INCI - מחפשים מהמילה INGREDIENTS עד לאזהרות או סוף הטקסט
    inci_pattern = r'INGREDIENTS:\s*(.+?)(?=אזהרות|$)'
    inci_match = re.search(inci_pattern, content, re.DOTALL)
    if inci_match:
        inci = re.sub(r'[‫‬]+', '', inci_match.group(1).strip())
        inci = re.sub(r'\s+', ' ', inci)  # נקיון רווחים מיותרים
    else:
        inci = 'TODO'
    
    # חיפוש אזהרות - כל השורות אחרי "אזהרות:"
    warnings_pattern = r'אזהרות:\s*(.+?)(?=מיוצר|$)'
    warnings_match = re.search(warnings_pattern, content, re.DOTALL)
    if warnings_match:
        warnings = warnings_match.group(1).strip()
        warnings = re.sub(r'[‫‬]+', '', warnings)
        warnings = re.sub(r'\s+', ' ', warnings)
    else:
        warnings = 'TODO'
    
    # חיפוש נפח
    volume_match = re.search(r'(\d+\s*ML.*?FL\.OZ)', content)
    volume = volume_match.group(1).strip() if volume_match else 'TODO'
    
    # חיפוש רכיבים פעילים - אחרי "רכיבים פעילים:"
    key_actives_pattern = r'רכיבים פעילים:\s*(.+?)(?=הוראות שימוש|$)'
    key_actives_match = re.search(key_actives_pattern, content, re.DOTALL)
    if key_actives_match:
        key_actives = key_actives_match.group(1).strip()
        key_actives = re.sub(r'[‫‬]+', '', key_actives)
        key_actives = re.sub(r'\s+', ' ', key_actives)
    else:
        key_actives = 'TODO'
    
    # חיפוש הוראות שימוש - אחרי "הוראות שימוש:"
    directions_pattern = r'הוראות שימוש:\s*(.+?)(?=INGREDIENTS|רכיבים פעילים|$)'
    directions_match = re.search(directions_pattern, content, re.DOTALL)
    if directions_match:
        directions = directions_match.group(1).strip()
        directions = re.sub(r'[‫‬]+', '', directions)
        directions = re.sub(r'\s+', ' ', directions)
    else:
        directions = 'TODO'
    
    return {
        'inci': inci,
        'warnings': warnings, 
        'volume': volume,
        'key_actives': key_actives,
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
    'LimorShaked-Cleansers-1.txt': 'chang-rai-foam',
    'LimorShaked-Cleansers-2.txt': 'koh-phi-phi-clear'
}

print("🔍 מחלץ מידע מ-PDFs...")
results = {}

for filename, product_id in file_to_product.items():
    file_path = f'ocr/{filename}'
    if os.path.exists(file_path):
        print(f"📄 מעבד: {filename} -> {product_id}")
        data = extract_product_info(file_path)
        results[product_id] = data
        
        # הדפסת תוצאות חלקיות
        print(f"   Volume: {data['volume']}")
        print(f"   INCI: {data['inci'][:50]}...")
        print(f"   Warnings: {data['warnings'][:50]}...")
        print()

# שמירת התוצאות
with open('extracted_pdf_data.json', 'w', encoding='utf-8') as f:
    json.dump(results, f, ensure_ascii=False, indent=2)

print(f"✅ הושלם! נשמרו נתונים עבור {len(results)} מוצרים ב-extracted_pdf_data.json")
