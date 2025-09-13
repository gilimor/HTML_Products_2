import re
import json

def clean_text(text):
    """נקיון טקסט מתווי RTL ורווחים מיותרים"""
    text = re.sub(r'[‫‬]+', '', text)
    text = re.sub(r'\s+', ' ', text)
    return text.strip()

def extract_inci(content):
    """חילוץ INCI"""
    pattern = r'INGREDIENTS:\s*(.+?)(?=אזהרות|מיוצר|$)'
    match = re.search(pattern, content, re.DOTALL)
    if match:
        return clean_text(match.group(1))
    return 'TODO'

def extract_warnings(content):
    """חילוץ אזהרות"""
    pattern = r'אזהרות:\s*(.+?)(?=מיוצר|$)'
    match = re.search(pattern, content, re.DOTALL)
    if match:
        return clean_text(match.group(1))
    return 'TODO'

def extract_volume(content):
    """חילוץ נפח"""
    match = re.search(r'(\d+\s*ML.*?FL\.OZ)', content)
    return match.group(1).strip() if match else 'TODO'

def extract_directions(content):
    """חילוץ הוראות שימוש"""
    pattern = r'הוראות שימוש:\s*(.+?)(?=INGREDIENTS|רכיבים פעילים|אזהרות|$)'
    match = re.search(pattern, content, re.DOTALL)
    if match:
        return clean_text(match.group(1))
    return 'TODO'

def extract_key_actives(content):
    """חילוץ רכיבים פעילים"""
    pattern = r'רכיבים פעילים:\s*(.+?)(?=הוראות שימוש|אזהרות|$)'
    match = re.search(pattern, content, re.DOTALL)
    if match:
        return clean_text(match.group(1))
    return 'TODO'

print("🔍 מתחיל חילוץ מידע...")

# בדיקה על קובץ אחד
print("\n📄 בודק קובץ ראשון...")
with open('ocr/LimorShaked-1-Creams.txt', 'r', encoding='utf-8') as f:
    content = f.read()

inci = extract_inci(content)
warnings = extract_warnings(content)
volume = extract_volume(content)
directions = extract_directions(content)
key_actives = extract_key_actives(content)

print(f"Volume: {volume}")
print(f"INCI (first 100 chars): {inci[:100]}")
print(f"Warnings (first 100 chars): {warnings[:100]}")
print(f"Directions (first 100 chars): {directions[:100]}")
print(f"Key Actives (first 100 chars): {key_actives[:100]}")

print("\n✅ בדיקה הושלמה!")










