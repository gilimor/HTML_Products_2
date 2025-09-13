import re
import json
import os

def clean_inci(text):
    """ניקוי מיוחד ל-INCI - הסרת טקסט שאינו רכיבים"""
    # הסרת תווי RTL
    text = re.sub(r'[\u202a-\u202e\u2066-\u2069]', '', text)
    
    # הסרת טקסט באנגלית שאינו רכיבים (כותרות, תיאורים)
    text = re.sub(r'\b(Cream|Serum|Repairing|Renewal|Advanced|Firming|Ultra|Lift|Contour|Defining|Moisturizer|RADIANCE)\b', '', text)
    
    # הסרת רווחים מיותרים וניקוי
    text = re.sub(r'\s+', ' ', text)
    text = re.sub(r',\s*,', ',', text)  # הסרת פסיקים כפולים
    text = text.strip().strip(',')
    
    return text

def extract_full_inci(content):
    """חילוץ INCI מלא - מ-INGREDIENTS עד סוף הרשימה"""
    pattern = r'INGREDIENTS:\s*(.+?)(?=\n\s*(?:אזהרות|מיוצר|הוראות|$))'
    match = re.search(pattern, content, re.DOTALL)
    if match:
        inci_text = match.group(1)
        
        # ניקוי שלב אחר שלב
        # 1. הסרת שורות שאינן רכיבים
        lines = inci_text.split('\n')
        clean_lines = []
        
        for line in lines:
            line = line.strip()
            # דילוג על שורות ריקות או שורות עם טקסט לא רלוונטי
            if (line and 
                not re.search(r'^\s*[\u202a-\u202e\u2066-\u2069]+', line) and
                not re.search(r'(Cream|Serum|Advanced|Ultra|RADIANCE|Firming|Lift)', line) and
                len(line) > 5):
                clean_lines.append(line)
        
        # 2. חיבור השורות וניקוי
        full_text = ' '.join(clean_lines)
        return clean_inci(full_text)
    
    return 'TODO'

def extract_warnings(content):
    """חילוץ אזהרות"""
    pattern = r'אזהרות:\s*(.+?)(?=מיוצר|$)'
    match = re.search(pattern, content, re.DOTALL)
    if match:
        warnings = match.group(1).strip()
        warnings = re.sub(r'[\u202a-\u202e\u2066-\u2069]', '', warnings)
        warnings = re.sub(r'\s+', ' ', warnings)
        return warnings
    return 'TODO'

def extract_directions(content):
    """חילוץ הוראות שימוש"""
    pattern = r'הוראות שימוש:\s*(.+?)(?=INGREDIENTS|אזהרות|$)'
    match = re.search(pattern, content, re.DOTALL)
    if match:
        directions = match.group(1).strip()
        directions = re.sub(r'[\u202a-\u202e\u2066-\u2069]', '', directions)
        directions = re.sub(r'\s+', ' ', directions)
        return directions
    return 'TODO'

def extract_volume(content):
    """חילוץ נפח"""
    match = re.search(r'(\d+\s*ML.*?FL\.OZ)', content)
    return match.group(1).strip() if match else 'TODO'

# בדיקה מפורטת על קובץ אחד
print("🧪 בדיקה מפורטת...")

with open('ocr/LimorShaked-1-Creams.txt', 'r', encoding='utf-8') as f:
    content = f.read()

print("📄 קובץ: LimorShaked-1-Creams.txt (ko-pha-ngan-hydrate)")
print()

# INCI
inci = extract_full_inci(content)
print(f"🧬 INCI: {inci}")
print()

# Volume
volume = extract_volume(content)
print(f"📏 Volume: {volume}")
print()

# Warnings
warnings = extract_warnings(content)
print(f"⚠️ Warnings: {warnings[:100]}...")
print()

# Directions
directions = extract_directions(content)
print(f"📋 Directions: {directions[:100]}...")

print("\n✅ בדיקה הושלמה!")










