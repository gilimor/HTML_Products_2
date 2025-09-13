# Simple Image List Script
Write-Host "=== רשימת תמונות ===" -ForegroundColor Cyan

$images = Get-ChildItem "*.jpg" | Sort-Object LastWriteTime | Select-Object -First 20

Write-Host "20 התמונות הראשונות (לפי זמן):" -ForegroundColor Yellow
Write-Host ""

foreach ($image in $images) {
    $size = [math]::Round($image.Length / 1MB, 2)
    $time = $image.LastWriteTime.ToString('HH:mm:ss')
    Write-Host "$($image.Name) | $size MB | $time" -ForegroundColor White
}

Write-Host ""
Write-Host "סה'כ תמונות בשורש: $((Get-ChildItem '*.jpg').Count)" -ForegroundColor Cyan


