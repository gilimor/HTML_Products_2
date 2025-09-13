import re
import json

def extract_directions_warnings(file_path):
    """חילוץ הוראות שימוש ואזהרות"""
    with open(file_path, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    
    content = ''.join(lines)
    
    # חיפוש הוראות שימוש
    directions = 'TODO'
    for i, line in enumerate(lines):
        if 'הוראות שימוש' in line:
            # חילוץ ה-text מהשורה הזו והשורות הבאות
            direction_lines = []
            
            # התחלה מהשורה הנוכחית
            current_line = line
            directions_match = re.search(r'הוראות שימוש:\s*(.+)', current_line)
            if directions_match:
                direction_lines.append(directions_match.group(1))
            
            # המשך לשורות הבאות עד INGREDIENTS או אזהרות
            for j in range(i + 1, min(i + 5, len(lines))):
                next_line = lines[j].strip()
                if next_line and not any(keyword in next_line for keyword in ['INGREDIENTS', 'אזהרות', 'מיוצר']):
                    direction_lines.append(next_line)
                else:
                    break
            
            if direction_lines:
                directions = ' '.join(direction_lines)
                directions = re.sub(r'[\u202a-\u202e\u2066-\u2069]', '', directions)
                directions = re.sub(r'\s+', ' ', directions).strip()
            break
    
    # חיפוש אזהרות
    warnings = 'TODO'
    for i, line in enumerate(lines):
        if 'אזהרות' in line:
            # חילוץ ה-text מהשורה הזו והשורות הבאות
            warning_lines = []
            
            # התחלה מהשורה הנוכחית
            current_line = line
            warnings_match = re.search(r'אזהרות:\s*(.+)', current_line)
            if warnings_match:
                warning_lines.append(warnings_match.group(1))
            
            # המשך לשורות הבאות עד מיוצר או סוף
            for j in range(i + 1, min(i + 10, len(lines))):
                next_line = lines[j].strip()
                if next_line and 'מיוצר' not in next_line:
                    warning_lines.append(next_line)
                else:
                    break
            
            if warning_lines:
                warnings = ' '.join(warning_lines)
                warnings = re.sub(r'[\u202a-\u202e\u2066-\u2069]', '', warnings)
                warnings = re.sub(r'\s+', ' ', warnings).strip()
            break
    
    return directions, warnings

# בדיקה על קובץ אחד
print("🔍 חילוץ הוראות ואזהרות מ-PDF ראשון...")

directions, warnings = extract_directions_warnings('ocr/LimorShaked-1-Creams.txt')

print("📋 הוראות שימוש:")
print(directions)
print()

print("⚠️ אזהרות:")
print(warnings)
print()

# עדכון הקובץ הקיים
print("📁 מעדכן קובץ JSON...")

with open('extracted_pdf_final_fixed.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

# רק עדכון למוצר הראשון כדוגמה
if 'ko-pha-ngan-hydrate' in data:
    data['ko-pha-ngan-hydrate']['directions'] = directions
    data['ko-pha-ngan-hydrate']['warnings'] = warnings

# שמירה
with open('extracted_pdf_final_fixed.json', 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("✅ עודכן בהצלחה!")










