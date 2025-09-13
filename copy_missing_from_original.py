import os
import re
import shutil
from pathlib import Path

def copy_missing_media_from_original():
    """מעתיק קבצי מדיה חסרים מהתיקייה המקורית Facebook posts לתיקיית blog/media"""
    
    posts_dir = Path("blog/posts")
    media_dir = Path("blog/media")
    original_facebook_dir = Path("Facebook posts")  # התיקייה המקורית עם רווחים
    
    # וודא שתיקיית המדיה קיימת
    media_dir.mkdir(exist_ok=True)
    
    missing_files = []
    copied_files = 0
    skipped_files = 0
    
    print("מחפש קבצי מדיה חסרים בתיקייה המקורית...")
    
    # עבור על כל הפוסטים
    for html_file in posts_dir.glob("*.html"):
        try:
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # חפש את הקריאה ל-findAndLoadMedia
            pattern = r'findAndLoadMedia\(["\']([^"\']+)["\']'
            matches = re.findall(pattern, content)
            
            for filename in matches:
                media_file = media_dir / filename
                
                # אם הקובץ לא קיים בתיקיית המדיה
                if not media_file.exists():
                    # חפש אותו בתיקייה המקורית
                    found_files = list(original_facebook_dir.rglob(f"*{filename}*"))
                    
                    if found_files:
                        source_file = found_files[0]  # קח את הראשון שנמצא
                        try:
                            # שימוש ב-robocopy עבור קבצים בנתיבים ארוכים
                            source_dir = source_file.parent
                            cmd = f'robocopy "{source_dir}" "{media_dir}" "{source_file.name}" /NFL /NDL'
                            result = os.system(cmd)
                            
                            if result == 1:  # robocopy מחזיר 1 עבור הצלחה
                                copied_files += 1
                                print(f"✅ הועתק: {filename}")
                            else:
                                # נסה עם shutil כחלופה
                                shutil.copy2(source_file, media_file)
                                copied_files += 1
                                print(f"✅ הועתק (shutil): {filename}")
                        except Exception as e:
                            print(f"❌ שגיאה בהעתקת {filename}: {e}")
                            missing_files.append(filename)
                    else:
                        missing_files.append(filename)
                        print(f"⚠️ לא נמצא: {filename}")
                else:
                    skipped_files += 1
        
        except Exception as e:
            print(f"❌ שגיאה בקריאת {html_file}: {e}")
    
    print(f"\n📊 סיכום:")
    print(f"✅ קבצים שהועתקו: {copied_files}")
    print(f"⏭️ קבצים שכבר קיימים: {skipped_files}")
    print(f"❌ קבצים שלא נמצאו: {len(missing_files)}")
    
    if missing_files:
        print(f"\nקבצים שלא נמצאו:")
        for filename in missing_files[:20]:  # הראה רק 20 ראשונים
            print(f"  - {filename}")
        if len(missing_files) > 20:
            print(f"  ... ועוד {len(missing_files) - 20} קבצים")

if __name__ == "__main__":
    copy_missing_media_from_original()
