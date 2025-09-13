#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
from datetime import datetime

def add_requirement(requirement_id, title, description, status="🔄 בתהליך", details=""):
    """מוסיף דרישה חדשה לקובץ הדרישות"""
    
    requirements_file = "PROJECT_REQUIREMENTS.md"
    
    if not os.path.exists(requirements_file):
        print("❌ קובץ דרישות לא נמצא")
        return False
    
    # קורא את הקובץ
    with open(requirements_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # מוצא את המקום להוסיף דרישה חדשה
    history_section = "## היסטוריית דרישות"
    if history_section not in content:
        print("❌ לא נמצא קטע היסטוריית דרישות")
        return False
    
    # יוצר דרישה חדשה
    new_requirement = f"""
### דרישה {requirement_id}: {title}
- **תאריך**: {datetime.now().strftime("%d/%m/%Y")}
- **תיאור**: {description}
- **סטטוס**: {status}
- **פרטים**:
  {details}
"""
    
    # מוסיף את הדרישה לפני הקטע "## הערות חשובות"
    notes_section = "## הערות חשובות"
    if notes_section in content:
        content = content.replace(notes_section, new_requirement + "\n" + notes_section)
    else:
        # אם אין קטע הערות, מוסיף בסוף
        content += new_requirement
    
    # שומר את הקובץ
    with open(requirements_file, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✅ דרישה {requirement_id} נוספה בהצלחה")
    return True

def update_requirement_status(requirement_id, new_status):
    """מעדכן סטטוס דרישה"""
    
    requirements_file = "PROJECT_REQUIREMENTS.md"
    
    if not os.path.exists(requirements_file):
        print("❌ קובץ דרישות לא נמצא")
        return False
    
    # קורא את הקובץ
    with open(requirements_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # מחפש את הדרישה ומעדכן את הסטטוס
    import re
    pattern = rf"(### דרישה {requirement_id}: .*?)(- \*\*סטטוס\*\*: )([^\n]+)"
    replacement = rf"\1\2{new_status}"
    
    new_content = re.sub(pattern, replacement, content, flags=re.DOTALL)
    
    if new_content == content:
        print(f"❌ דרישה {requirement_id} לא נמצאה")
        return False
    
    # שומר את הקובץ
    with open(requirements_file, 'w', encoding='utf-8') as f:
        f.write(new_content)
    
    print(f"✅ סטטוס דרישה {requirement_id} עודכן ל-{new_status}")
    return True

def list_requirements():
    """מציג רשימת דרישות"""
    
    requirements_file = "PROJECT_REQUIREMENTS.md"
    
    if not os.path.exists(requirements_file):
        print("❌ קובץ דרישות לא נמצא")
        return
    
    # קורא את הקובץ
    with open(requirements_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # מחפש דרישות
    import re
    pattern = r"### דרישה (\d+): ([^\n]+)\n- \*\*תאריך\*\*: ([^\n]+)\n- \*\*תיאור\*\*: ([^\n]+)\n- \*\*סטטוס\*\*: ([^\n]+)"
    matches = re.findall(pattern, content)
    
    if not matches:
        print("❌ לא נמצאו דרישות")
        return
    
    print("📋 רשימת דרישות:")
    print("=" * 50)
    
    for match in matches:
        req_id, title, date, description, status = match
        print(f"דרישה {req_id}: {title}")
        print(f"  תאריך: {date}")
        print(f"  תיאור: {description}")
        print(f"  סטטוס: {status}")
        print("-" * 30)

def main():
    print("📝 ניהול דרישות פרויקט")
    print("=" * 30)
    print("1. הוסף דרישה חדשה")
    print("2. עדכן סטטוס דרישה")
    print("3. הצג רשימת דרישות")
    
    choice = input("\nבחר אפשרות (1-3): ")
    
    if choice == "1":
        req_id = input("מספר דרישה: ")
        title = input("כותרת: ")
        description = input("תיאור: ")
        status = input("סטטוס (ברירת מחדל: 🔄 בתהליך): ") or "🔄 בתהליך"
        details = input("פרטים נוספים: ")
        
        add_requirement(req_id, title, description, status, details)
        
    elif choice == "2":
        req_id = input("מספר דרישה: ")
        status = input("סטטוס חדש: ")
        
        update_requirement_status(req_id, status)
        
    elif choice == "3":
        list_requirements()
        
    else:
        print("❌ אפשרות לא תקינה")

if __name__ == "__main__":
    main()


