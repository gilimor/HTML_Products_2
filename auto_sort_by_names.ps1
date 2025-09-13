# Auto-sort images by product names in filenames
Write-Host "=== מיון אוטומטי לפי שמות מוצרים ===" -ForegroundColor Cyan

# Product name mappings
$productMappings = @{
    "bangkok" = "bangkok-renew"
    "pai" = "pai-neck"
    "chang-mai" = "chang-mai-spf"
    "chang-rai" = "chang-rai-foam"
    "krabi" = "krabi-fade"
    "khao-sok" = "khao-sok-relax"
    "ko-pha-ngan" = "ko-pha-ngan-hydrate"
    "ko-chang" = "ko-chang-acurenew"
    "ko-samui" = "ko-samui-skin-tight"
    "thai-glow" = "thai-glow-serum"
    "koh-phi-phi" = "koh-phi-phi-clear"
}

# Get all JPG files in root
$images = Get-ChildItem "*.jpg" | Sort-Object Name
$totalImages = $images.Count

Write-Host "נמצאו $totalImages תמונות למיון" -ForegroundColor Yellow
Write-Host ""

$moved = 0
$mixMoved = 0
$skipped = 0

foreach ($image in $images) {
    $filename = $image.Name.ToLower()
    $foundProducts = @()
    
    # Check which products are mentioned in filename
    foreach ($product in $productMappings.Keys) {
        if ($filename -contains $product -or $filename -match $product) {
            $foundProducts += $productMappings[$product]
        }
    }
    
    # Determine destination
    if ($foundProducts.Count -eq 0) {
        # No product found - move to MIX
        $destination = "MIX"
        $reason = "לא זוהה מוצר"
    } elseif ($foundProducts.Count -eq 1) {
        # Single product - move to product folder
        $destination = $foundProducts[0]
        $reason = "מוצר יחיד: $destination"
    } else {
        # Multiple products - move to MIX
        $destination = "MIX"
        $reason = "מספר מוצרים: $($foundProducts -join ', ')"
    }
    
    # Move the file
    $targetPath = "images\$destination\$($image.Name)"
    
    try {
        Move-Item $image.FullName $targetPath -ErrorAction Stop
        Write-Host "✓ $($image.Name) → $destination ($reason)" -ForegroundColor Green
        
        if ($destination -eq "MIX") {
            $mixMoved++
        } else {
            $moved++
        }
    } catch {
        Write-Host "✗ שגיאה בהעברת $($image.Name): $($_.Exception.Message)" -ForegroundColor Red
        $skipped++
    }
}

Write-Host ""
Write-Host "=== סיכום מיון אוטומטי ===" -ForegroundColor Cyan
Write-Host "הועברו למוצרים: $moved תמונות" -ForegroundColor Green
Write-Host "הועברו ל-MIX: $mixMoved תמונות" -ForegroundColor Yellow
Write-Host "שגיאות: $skipped תמונות" -ForegroundColor Red
Write-Host "נותרו בשורש: $((Get-ChildItem '*.jpg').Count) תמונות" -ForegroundColor White


