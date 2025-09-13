@echo off
chcp 65001 >nul
title Limor Shaked Website Server

echo.
echo ==========================================
echo    Limor Shaked Website Server
echo ==========================================
echo.

REM Change to script directory
cd /d "%~dp0"

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Python is not installed
    echo Please install Python from: https://python.org
    pause
    exit /b 1
)

REM Check if dist directory exists
if not exist "dist" (
    echo Dist directory not found
    echo Please make sure the main website exists
    pause
    exit /b 1
)

REM Check if Hebrew index.html exists
if not exist "dist\he\index.html" (
    echo index.html not found in he directory
    echo Please make sure the main website exists
    pause
    exit /b 1
)

REM Check if Python server script exists
if not exist "start_blog_server.py" (
    echo start_blog_server.py not found
    echo Please make sure all project files exist
    pause
    exit /b 1
)

echo Requirements check completed successfully
echo.

REM Start the server
echo Starting website server...
echo.

python start_blog_server.py %1

echo.
echo Server stopped
pause
