#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
from datetime import datetime

def log_requirement_update(action, details=""):
    """מתעד עדכון דרישות"""
    
    log_file = "requirements_log.txt"
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(f"[{timestamp}] {action}: {details}\n")
    
    print(f"📝 נרשם: {action} - {details}")

def check_and_update_requirements():
    """בודק ומעדכן דרישות אוטומטית"""
    
    print("🔍 בודק דרישות אוטומטית...")
    
    # מריץ בדיקת דרישות
    import subprocess
    result = subprocess.run([sys.executable, "check_requirements.py"], 
                          capture_output=True, text=True, encoding='utf-8')
    
    if result.returncode == 0:
        print("✅ כל הדרישות מתקיימות")
        log_requirement_update("בדיקת דרישות", "כל הדרישות מתקיימות")
        return True
    else:
        print("⚠️ יש בעיות בדרישות:")
        print(result.stdout)
        log_requirement_update("בדיקת דרישות", "נמצאו בעיות - נדרש תיקון")
        return False

def add_requirement_from_action(action_description, details=""):
    """מוסיף דרישה חדשה מפעולה שבוצעה"""
    
    # קורא את קובץ הדרישות
    with open("PROJECT_REQUIREMENTS.md", 'r', encoding='utf-8') as f:
        content = f.read()
    
    # מוצא את מספר הדרישה הבא
    import re
    pattern = r"### דרישה (\d+):"
    matches = re.findall(pattern, content)
    
    if matches:
        next_id = max(int(match) for match in matches) + 1
    else:
        next_id = 1
    
    # יוצר דרישה חדשה
    new_requirement = f"""
### דרישה {next_id}: {action_description}
- **תאריך**: {datetime.now().strftime("%d/%m/%Y")}
- **תיאור**: {action_description}
- **סטטוס**: 🔄 בתהליך
- **פרטים**:
  {details}
"""
    
    # מוסיף את הדרישה לפני הקטע "## הערות חשובות"
    notes_section = "## הערות חשובות"
    if notes_section in content:
        content = content.replace(notes_section, new_requirement + "\n" + notes_section)
    else:
        content += new_requirement
    
    # שומר את הקובץ
    with open("PROJECT_REQUIREMENTS.md", 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✅ דרישה {next_id} נוספה: {action_description}")
    log_requirement_update("הוספת דרישה", f"דרישה {next_id}: {action_description}")

def main():
    print("🤖 מערכת עדכון דרישות אוטומטית")
    print("=" * 40)
    
    # בודק דרישות
    if check_and_update_requirements():
        print("🎉 המערכת עובדת תקין")
    else:
        print("⚠️ נדרש תיקון בעיות")

if __name__ == "__main__":
    main()


