@echo off
echo 🚀 בדיקה בסיסית - מתחיל...
echo 📁 תיקייה נוכחית: %CD%

echo.
echo 🔍 בודק קבצים...

if exist "dist\blog\posts.db" (
    echo ✅ מסד נתונים קיים
    for %%A in ("dist\blog\posts.db") do echo 📏 גודל מסד נתונים: %%~zA bytes
) else (
    echo ❌ מסד נתונים לא קיים
    pause
    exit
)

if exist "dist\blog\posts" (
    echo ✅ תיקיית פוסטים קיימת
    dir /b "dist\blog\posts\*.html" | find /c /v "" > temp_count.txt
    set /p html_count=<temp_count.txt
    del temp_count.txt
    echo 📄 מספר קובצי HTML: !html_count!
) else (
    echo ❌ תיקיית פוסטים לא קיימת
    pause
    exit
)

if exist "dist\blog\media" (
    echo ✅ תיקיית מדיה קיימת
    dir /b /ad "dist\blog\media" | find /c /v "" > temp_count.txt
    set /p media_count=<temp_count.txt
    del temp_count.txt
    echo 📷 מספר תיקיות מדיה: !media_count!
) else (
    echo ❌ תיקיית מדיה לא קיימת
    pause
    exit
)

echo.
echo ✅ בדיקה הושלמה בהצלחה!
pause
