import os
import re
from pathlib import Path

def create_professional_navigation():
    """יוצר תפריט ניווט מקצועי לפוסטים"""
    return '''
    <!-- תפריט ניווט מקצועי -->
    <nav class="navigation-menu" style="
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 15px 20px;
        margin: -30px -30px 20px -30px;
        border-radius: 15px 15px 0 0;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
    ">
        <div style="display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 15px;">
            <div style="display: flex; align-items: center; gap: 20px; flex-wrap: wrap;">
                <a href="../../he/index.html" style="
                    color: white !important;
                    text-decoration: none;
                    font-weight: bold;
                    font-size: 1.1em;
                    padding: 8px 15px;
                    border-radius: 20px;
                    background: rgba(255,255,255,0.2);
                    transition: all 0.3s ease;
                " onmouseover="this.style.background='rgba(255,255,255,0.3)'" onmouseout="this.style.background='rgba(255,255,255,0.2)'">
                    🏠 דף הבית
                </a>
                <a href="../index.html" style="
                    color: white !important;
                    text-decoration: none;
                    font-weight: bold;
                    padding: 8px 15px;
                    border-radius: 20px;
                    background: rgba(255,255,255,0.2);
                    transition: all 0.3s ease;
                " onmouseover="this.style.background='rgba(255,255,255,0.3)'" onmouseout="this.style.background='rgba(255,255,255,0.2)'">
                    📰 בלוג
                </a>
                <a href="../win_management.html" style="
                    color: white !important;
                    text-decoration: none;
                    font-weight: bold;
                    padding: 8px 15px;
                    border-radius: 20px;
                    background: rgba(255,255,255,0.2);
                    transition: all 0.3s ease;
                " onmouseover="this.style.background='rgba(255,255,255,0.3)'" onmouseout="this.style.background='rgba(255,255,255,0.2)'">
                    ⚙️ ניהול WIN
                </a>
            </div>
            <div style="display: flex; align-items: center; gap: 15px;">
                <input type="text" placeholder="חיפוש בפוסטים..." style="
                    padding: 8px 15px;
                    border: none;
                    border-radius: 20px;
                    background: rgba(255,255,255,0.9);
                    color: #333;
                    width: 200px;
                    font-size: 0.9em;
                " onkeyup="if(event.key==='Enter') alert('פונקציית חיפוש בפיתוח')">
                <button onclick="alert('פונקציית חיפוש בפיתוח')" style="
                    background: rgba(255,255,255,0.2);
                    border: none;
                    color: white !important;
                    padding: 8px 12px;
                    border-radius: 50%;
                    cursor: pointer;
                    transition: all 0.3s ease;
                " onmouseover="this.style.background='rgba(255,255,255,0.3)'" onmouseout="this.style.background='rgba(255,255,255,0.2)'">
                    🔍
                </button>
            </div>
        </div>
    </nav>
    '''

def fix_post_navigation():
    """מתקן את תפריט הניווט בכל הפוסטים"""
    
    posts_dir = Path("blog/posts")
    fixed_posts = 0
    skipped_posts = 0
    
    professional_nav = create_professional_navigation()
    
    print("מתחיל תיקון תפריט ניווט בכל הפוסטים...")
    
    for html_file in posts_dir.glob("*.html"):
        try:
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # בדיקה אם כבר יש תפריט מקצועי
            if 'class="navigation-menu"' in content:
                skipped_posts += 1
                continue
            
            # חיפוש המקום הנכון להוספת התפריט - אחרי ה-header
            header_pattern = r'(<div class="header">.*?</div>)'
            header_match = re.search(header_pattern, content, re.DOTALL)
            
            if header_match:
                # הוספת התפריט אחרי ה-header
                new_content = content.replace(
                    header_match.group(1),
                    header_match.group(1) + professional_nav
                )
            else:
                # אם לא נמצא header, נוסיף אחרי תחילת ה-container
                container_pattern = r'(<div class="container">)'
                new_content = re.sub(
                    container_pattern,
                    r'\1' + professional_nav,
                    content
                )
            
            # הסרת הקישור הישן "חזרה לבלוג" אם קיים
            new_content = re.sub(
                r'<a href="\.\.\/index\.html"[^>]*>←\s*חזרה לבלוג</a>',
                '',
                new_content
            )
            
            # שמירת הקובץ המעודכן
            with open(html_file, 'w', encoding='utf-8') as f:
                f.write(new_content)
            
            fixed_posts += 1
            
            if fixed_posts % 100 == 0:
                print(f"✅ תוקנו {fixed_posts} פוסטים...")
                
        except Exception as e:
            print(f"❌ שגיאה בתיקון {html_file}: {e}")
    
    print(f"\n📊 סיכום תיקון תפריט ניווט:")
    print(f"✅ פוסטים שתוקנו: {fixed_posts}")
    print(f"⏭️ פוסטים שדולגו (כבר מתוקנים): {skipped_posts}")
    print(f"📁 סה\"כ פוסטים: {fixed_posts + skipped_posts}")

if __name__ == "__main__":
    fix_post_navigation()
