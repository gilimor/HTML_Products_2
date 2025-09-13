@echo off
chcp 65001 >nul
title בלוג לימור שקד - אתחול מערכת

echo.
echo ==========================================
echo    🌟 בלוג לימור שקד - אתחול מערכת 🌟
echo ==========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python לא מותקן במערכת
    echo אנא התקן Python מ: https://python.org
    pause
    exit /b 1
)

echo ✅ Python מותקן במערכת
echo.

REM Check if Facebook posts directory exists
if not exist "Facebook posts" (
    echo ❌ תיקיית הפוסטים של פייסבוק לא נמצאה
    echo אנא וודא שהקבצים הורדו מ-Facebook
    pause
    exit /b 1
)

echo ✅ תיקיית הפוסטים של פייסבוק נמצאה
echo.

REM Run the blog system generator
echo 🔄 מפעיל את מערכת יצירת הבלוג...
echo.

python facebook_blog_system.py

if errorlevel 1 (
    echo ❌ שגיאה ביצירת הבלוג
    pause
    exit /b 1
)

echo.
echo ✅ מערכת הבלוג נוצרה בהצלחה!
echo.

REM Ask if user wants to start the server
set /p start_server="האם להפעיל את שרת הבלוג עכשיו? (y/n): "
if /i "%start_server%"=="y" (
    echo.
    echo 🚀 מפעיל את שרת הבלוג...
    call start_blog_server.cmd
) else (
    echo.
    echo 💡 להפעלת השרת בעתיד, הרץ: start_blog_server.cmd
)

echo.
pause


