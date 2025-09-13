@echo off
echo Testing basic files...
echo Current directory: %CD%

echo.
echo Checking files...

if exist "dist\blog\posts.db" (
    echo Database exists
    for %%A in ("dist\blog\posts.db") do echo Database size: %%~zA bytes
) else (
    echo Database not found
    pause
    exit
)

if exist "dist\blog\posts" (
    echo Posts directory exists
    dir /b "dist\blog\posts\*.html" | find /c /v "" > temp_count.txt
    set /p html_count=<temp_count.txt
    del temp_count.txt
    echo HTML files count: !html_count!
) else (
    echo Posts directory not found
    pause
    exit
)

if exist "dist\blog\media" (
    echo Media directory exists
    dir /b /ad "dist\blog\media" | find /c /v "" > temp_count.txt
    set /p media_count=<temp_count.txt
    del temp_count.txt
    echo Media directories count: !media_count!
) else (
    echo Media directory not found
    pause
    exit
)

echo.
echo Basic test completed successfully!
pause
