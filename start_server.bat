@echo off
echo Starting Limor Shaked Website Server...
echo.

REM Check if Python is available
python --version >nul 2>&1
if errorlevel 1 (
    echo Python is not installed or not in PATH
    echo Please install Python from: https://python.org
    pause
    exit /b 1
)

REM Check if dist directory exists
if not exist "dist" (
    echo Dist directory not found
    echo Please make sure the website files exist
    pause
    exit /b 1
)

REM Start the simple server
echo Starting server...
python simple_server.py

pause
