@echo off
echo 🚀 תיקון מדיה בפוסטים - גרסה פשוטה
echo =====================================

cd /d "%~dp0"

echo 📊 סורק קבצי HTML...
for %%f in (dist\blog\posts\fb_*.html) do (
    echo עובד על: %%~nf
    python -c "
import os
import re
from pathlib import Path

html_file = '%%f'
post_id = '%%~nf'.replace('fb_', '')
media_dir = f'dist/blog/media/{post_id}'

if os.path.exists(media_dir):
    media_files = [f for f in os.listdir(media_dir) if os.path.isfile(os.path.join(media_dir, f))]
    if media_files:
        with open(html_file, 'r', encoding='utf-8') as f:
            content = f.read()
        
        if '<div class=\"media-item\">' not in content and '<div class=\"media\"></div>' in content:
            # בניית HTML של מדיה
            media_html = '<div class=\"media\">\\n    <div class=\"media-item\">\\n'
            
            has_video = any(f.endswith(('.mp4', '.avi', '.mov', '.wmv')) for f in media_files)
            has_image = any(f.endswith(('.jpg', '.jpeg', '.png', '.gif', '.bmp')) for f in media_files)
            
            if has_video and has_image:
                media_html += '        <h3>📷📹 מדיה:</h3>\\n'
            elif has_video:
                media_html += '        <h3>📹 סרטון:</h3>\\n'
            else:
                media_html += '        <h3>📷 תמונה:</h3>\\n'
            
            for i, media_file in enumerate(media_files):
                if media_file.endswith(('.mp4', '.avi', '.mov', '.wmv')):
                    media_html += f'        <video controls style=\"max-width: 100%; height: auto; border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.1);{\" margin-bottom: 10px;\" if i < len(media_files) - 1 else \"\"}>\">\\n'
                    media_html += f'            <source src=\"../media/{post_id}/{media_file}\" type=\"video/mp4\">\\n'
                    media_html += '            הדפדפן שלך לא תומך בווידאו.\\n'
                    media_html += '        </video>\\n'
                else:
                    media_html += f'        <img src=\"../media/{post_id}/{media_file}\" alt=\"טיפול קוסמטי\" style=\"max-width: 100%; height: auto; border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.1);{\" margin-bottom: 10px;\" if i < len(media_files) - 1 else \"\"}\" onclick=\"openImageModal(this.src)\">\\n'
            
            media_html += '    </div>\\n</div>'
            
            # החלפת התוכן
            new_content = content.replace('<div class=\"media\"></div>', media_html)
            
            # שמירת הקובץ
            with open(html_file, 'w', encoding='utf-8') as f:
                f.write(new_content)
            
            print(f'✅ תוקן: {post_id} - {len(media_files)} קבצי מדיה')
        else:
            print(f'⏭️ דולג: {post_id} - כבר תוקן או אין div.media ריק')
    else:
        print(f'❌ אין קבצי מדיה: {post_id}')
else:
    print(f'❌ אין תיקיית מדיה: {post_id}')
"

echo.
echo ✅ תיקון הושלם!
pause
