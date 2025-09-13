# Prepare image sorter with actual image list
Write-Host "מכין כלי מיון תמונות..." -ForegroundColor Cyan

# Get all images in MIX folder
$images = Get-ChildItem "images\MIX\*.jpg" | Sort-Object Name | ForEach-Object { $_.Name }

if ($images.Count -eq 0) {
    Write-Host "לא נמצאו תמונות ב-MIX!" -ForegroundColor Red
    exit
}

Write-Host "נמצאו $($images.Count) תמונות" -ForegroundColor Green

# Create JavaScript array
$jsArray = ($images | ForEach-Object { "'$_'" }) -join ",`n                "

# Read the HTML template
$html = Get-Content "sorter.html" -Raw -Encoding UTF8

# Replace the placeholder function with actual image list
$newGetImageList = @"
        // Get actual image list from PowerShell
        async function getImageList() {
            return [
                $jsArray
            ];
        }
"@

# Replace the function in HTML
$html = $html -replace "(?s)// Simulate getting image list.*?return \[.*?\];.*?}", $newGetImageList

# Write the updated HTML
Set-Content "sorter_ready.html" $html -Encoding UTF8

Write-Host ""
Write-Host "✅ הכלי מוכן!" -ForegroundColor Green
Write-Host "פתח את הקובץ: sorter_ready.html" -ForegroundColor Yellow
Write-Host "או הפעל שרת מקומי: python -m http.server 8000" -ForegroundColor Cyan











