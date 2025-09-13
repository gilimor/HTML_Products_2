import os
import re
import shutil
from pathlib import Path

def find_all_missing_media():
    """מוצא את כל הקבצי מדיה החסרים ומעתיק אותם לתיקיית blog/media"""
    
    posts_dir = Path("blog/posts")
    media_dir = Path("blog/media")
    facebook_dir = Path("facebook_posts")
    
    # וודא שתיקיית המדיה קיימת
    media_dir.mkdir(exist_ok=True)
    
    missing_files = []
    copied_files = 0
    
    print("מחפש קבצי מדיה חסרים...")
    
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
                    # חפש אותו בתיקיות הפייסבוק
                    found_files = list(facebook_dir.rglob(f"*{filename}*"))
                    
                    if found_files:
                        source_file = found_files[0]  # קח את הראשון שנמצא
                        try:
                            shutil.copy2(source_file, media_file)
                            copied_files += 1
                            print(f"✅ הועתק: {filename}")
                        except Exception as e:
                            print(f"❌ שגיאה בהעתקת {filename}: {e}")
                            missing_files.append(filename)
                    else:
                        missing_files.append(filename)
                        print(f"⚠️ לא נמצא: {filename}")
        
        except Exception as e:
            print(f"❌ שגיאה בקריאת {html_file}: {e}")
    
    print(f"\n📊 סיכום:")
    print(f"✅ קבצים שהועתקו: {copied_files}")
    print(f"❌ קבצים שלא נמצאו: {len(missing_files)}")
    
    if missing_files:
        print(f"\nקבצים שלא נמצאו:")
        for filename in missing_files[:10]:  # הראה רק 10 ראשונים
            print(f"  - {filename}")
        if len(missing_files) > 10:
            print(f"  ... ועוד {len(missing_files) - 10} קבצים")

if __name__ == "__main__":
    find_all_missing_media()
