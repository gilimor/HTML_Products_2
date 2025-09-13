#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import subprocess
import os

def check_requirements_before_run():
    """בודק דרישות לפני הרצת סקריפט"""
    print("🔍 בודק דרישות לפני הרצה...")
    
    try:
        result = subprocess.run([sys.executable, "check_requirements.py"], 
                              capture_output=True, text=True, encoding='utf-8')
        
        if result.returncode == 0:
            print("✅ כל הדרישות מתקיימות - ממשיך להרצה")
            return True
        else:
            print("❌ יש בעיות בדרישות:")
            print(result.stdout)
            print(result.stderr)
            return False
            
    except Exception as e:
        print(f"❌ שגיאה בבדיקת דרישות: {e}")
        return False

def run_script(script_name, *args):
    """מריץ סקריפט אחרי בדיקת דרישות"""
    
    if not check_requirements_before_run():
        print("🛑 עוצר הרצה בגלל בעיות בדרישות")
        return False
    
    print(f"🚀 מריץ {script_name}...")
    
    try:
        cmd = [sys.executable, script_name] + list(args)
        result = subprocess.run(cmd, encoding='utf-8')
        return result.returncode == 0
    except Exception as e:
        print(f"❌ שגיאה בהרצת {script_name}: {e}")
        return False

def main():
    if len(sys.argv) < 2:
        print("שימוש: python run_with_requirements_check.py <script_name> [args...]")
        print("דוגמה: python run_with_requirements_check.py create_blog_with_media.py")
        return
    
    script_name = sys.argv[1]
    args = sys.argv[2:]
    
    if not os.path.exists(script_name):
        print(f"❌ קובץ {script_name} לא נמצא")
        return
    
    success = run_script(script_name, *args)
    
    if success:
        print("✅ הסקריפט הושלם בהצלחה")
    else:
        print("❌ הסקריפט נכשל")

if __name__ == "__main__":
    main()


