# Smart sorting by file patterns and size
Write-Host "=== מיון חכם לפי דפוסים ===" -ForegroundColor Cyan

# Get all JPG files in root
$images = Get-ChildItem "*.jpg" | Sort-Object Name
$totalImages = $images.Count

Write-Host "נמצאו $totalImages תמונות למיון" -ForegroundColor Yellow
Write-Host ""

$moved = 0
$mixMoved = 0
$groups = @{}

# Group images by size ranges (similar products likely have similar file sizes)
foreach ($image in $images) {
    $sizeMB = [math]::Round($image.Length / 1MB, 1)
    $sizeRange = ""
    
    if ($sizeMB -lt 2) { $sizeRange = "Small" }
    elseif ($sizeMB -lt 5) { $sizeRange = "Medium" }
    elseif ($sizeMB -lt 8) { $sizeRange = "Large" }
    else { $sizeRange = "XLarge" }
    
    if (-not $groups.ContainsKey($sizeRange)) {
        $groups[$sizeRange] = @()
    }
    $groups[$sizeRange] += $image
}

Write-Host "קיבוץ לפי גודל:" -ForegroundColor Cyan
foreach ($group in $groups.Keys) {
    Write-Host "$group : $($groups[$group].Count) תמונות" -ForegroundColor White
}
Write-Host ""

# Move most images to MIX for manual sorting (safer approach)
foreach ($image in $images) {
    $sizeMB = [math]::Round($image.Length / 1MB, 1)
    $destination = "MIX"  # Default to MIX for manual review
    
    # Only auto-assign very small files (likely details) to MIX
    $targetPath = "images\$destination\$($image.Name)"
    
    try {
        Move-Item $image.FullName $targetPath -ErrorAction Stop
        Write-Host "✓ $($image.Name) ($sizeMB MB) → $destination" -ForegroundColor Green
        $mixMoved++
    } catch {
        Write-Host "✗ שגיאה בהעברת $($image.Name): $($_.Exception.Message)" -ForegroundColor Red
    }
}

Write-Host ""
Write-Host "=== סיכום ===" -ForegroundColor Cyan
Write-Host "הועברו ל-MIX למיון ידני: $mixMoved תמונות" -ForegroundColor Yellow
Write-Host "עכשיו תוכל לעבור על התמונות ב-MIX ולמיין אותן ידנית לתיקיות המוצרים" -ForegroundColor Green


