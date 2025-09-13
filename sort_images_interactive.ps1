# Interactive Image Sorting Script
Write-Host "=== מיון תמונות אינטראקטיבי ===" -ForegroundColor Cyan

# Get all JPG files in root
$images = Get-ChildItem "*.jpg" | Sort-Object Name
$totalImages = $images.Count

Write-Host "נמצאו $totalImages תמונות למיון" -ForegroundColor Yellow
Write-Host ""

# Available folders
$folders = @(
    "bangkok-renew",
    "pai-neck", 
    "chang-mai-spf",
    "chang-rai-foam",
    "krabi-fade",
    "khao-sok-relax",
    "ko-pha-ngan-hydrate",
    "ko-chang-acurenew",
    "ko-samui-skin-tight",
    "thai-glow-serum",
    "koh-phi-phi-clear",
    "MIX"
)

Write-Host "תיקיות זמינות:" -ForegroundColor Green
for ($i = 0; $i -lt $folders.Count; $i++) {
    Write-Host "$($i + 1). $($folders[$i])" -ForegroundColor White
}
Write-Host "13. SKIP (דלג)" -ForegroundColor Gray
Write-Host "0. EXIT (יציאה)" -ForegroundColor Red
Write-Host ""

$currentIndex = 0
$moved = 0
$skipped = 0

while ($currentIndex -lt $totalImages) {
    $image = $images[$currentIndex]
    $size = [math]::Round($image.Length / 1MB, 2)
    
    Write-Host "=== תמונה $($currentIndex + 1) מתוך $totalImages ===" -ForegroundColor Cyan
    Write-Host "שם: $($image.Name)" -ForegroundColor White
    Write-Host "גודל: $size MB" -ForegroundColor Gray
    Write-Host "זמן: $($image.LastWriteTime.ToString('HH:mm'))" -ForegroundColor Gray
    Write-Host ""
    
    # Show image path for viewing
    Write-Host "נתיב לצפייה: $($image.FullName)" -ForegroundColor Yellow
    Write-Host ""
    
    $choice = Read-Host "בחר תיקיה (1-12=מוצר, 13=דלג, 0=יציאה)"
    
    if ($choice -eq "0") {
        Write-Host "יציאה..." -ForegroundColor Red
        break
    } elseif ($choice -eq "13") {
        Write-Host "דילגת על $($image.Name)" -ForegroundColor Gray
        $skipped++
    } elseif ($choice -match "^\d+$" -and [int]$choice -ge 1 -and [int]$choice -le 12) {
        $folderIndex = [int]$choice - 1
        $targetFolder = $folders[$folderIndex]
        $targetPath = "images\$targetFolder\$($image.Name)"
        
        try {
            Move-Item $image.FullName $targetPath -ErrorAction Stop
            Write-Host "✓ הועבר ל-$targetFolder" -ForegroundColor Green
            $moved++
        } catch {
            Write-Host "✗ שגיאה בהעברה: $($_.Exception.Message)" -ForegroundColor Red
        }
    } else {
        Write-Host "בחירה לא חוקית. נסה שוב." -ForegroundColor Red
        continue
    }
    
    $currentIndex++
    Write-Host ""
}

Write-Host ""
Write-Host "=== סיכום ===" -ForegroundColor Cyan
Write-Host "הועברו: $moved תמונות" -ForegroundColor Green
Write-Host "דולגו: $skipped תמונות" -ForegroundColor Yellow
Write-Host "נותרו: $((Get-ChildItem '*.jpg').Count) תמונות בשורש" -ForegroundColor White


