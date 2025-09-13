import os
from pathlib import Path

def check_navigation_status():
    """בודק כמה פוסטים יש להם תפריט ניווט מקצועי וכמה צריכים תיקון"""
    
    posts_dir = Path("blog/posts")
    
    total_posts = 0
    posts_with_professional_nav = 0
    posts_with_simple_nav = 0
    posts_without_nav = 0
    
    print("בודק סטטוס ניווט בכל הפוסטים...")
    
    for html_file in posts_dir.glob("*.html"):
        total_posts += 1
        
        try:
            with open(html_file, 'r', encoding='utf-8') as f:
                content = f.read()
            
            # בדיקה אם יש תפריט ניווט מקצועי
            if 'class="navigation-menu"' in content or 'gradient(' in content and 'nav' in content.lower():
                posts_with_professional_nav += 1
            # בדיקה אם יש רק קישור פשוט
            elif 'חזרה לבלוג' in content or 'back-link' in content:
                posts_with_simple_nav += 1
            else:
                posts_without_nav += 1
                
        except Exception as e:
            print(f"❌ שגיאה בקריאת {html_file}: {e}")
            posts_without_nav += 1
    
    print(f"\n📊 סיכום סטטוס ניווט:")
    print(f"📁 סה\"כ פוסטים: {total_posts}")
    print(f"✅ פוסטים עם תפריט מקצועי: {posts_with_professional_nav}")
    print(f"⚠️ פוסטים עם קישור פשוט: {posts_with_simple_nav}")
    print(f"❌ פוסטים ללא ניווט: {posts_without_nav}")
    print(f"🔧 פוסטים שצריכים תיקון: {posts_with_simple_nav + posts_without_nav}")

if __name__ == "__main__":
    check_navigation_status()
