# Simple Image Organization Tool
Write-Host "=== Image Organization Tool ===" -ForegroundColor Cyan

# Get all JPG files
$jpgFiles = Get-ChildItem "*.jpg" | Sort-Object LastWriteTime

Write-Host "Found $($jpgFiles.Count) JPG files" -ForegroundColor Green
Write-Host ""

# Product options
Write-Host "Product options:" -ForegroundColor Yellow
Write-Host "1. bangkok-renew"
Write-Host "2. pai-neck"  
Write-Host "3. chang-mai-spf"
Write-Host "4. chang-rai-foam"
Write-Host "5. krabi-fade"
Write-Host "6. khao-sok-relax"
Write-Host "7. ko-pha-ngan-hydrate"
Write-Host "8. ko-chang-acurenew"
Write-Host "9. ko-samui-skin-tight"
Write-Host "10. thai-glow-serum"
Write-Host "11. koh-phi-phi-clear"
Write-Host "M. MIX (multiple products)"
Write-Host "S. SKIP"
Write-Host "Q. QUIT"
Write-Host ""

$products = @{
    "1" = "bangkok-renew"
    "2" = "pai-neck" 
    "3" = "chang-mai-spf"
    "4" = "chang-rai-foam"
    "5" = "krabi-fade"
    "6" = "khao-sok-relax"
    "7" = "ko-pha-ngan-hydrate"
    "8" = "ko-chang-acurenew"
    "9" = "ko-samui-skin-tight"
    "10" = "thai-glow-serum"
    "11" = "koh-phi-phi-clear"
    "M" = "MIX"
}

$organized = 0

foreach ($file in $jpgFiles) {
    Write-Host "File: $($file.Name)" -ForegroundColor White
    Write-Host "Size: $([math]::Round($file.Length / 1MB, 2)) MB"
    
    $choice = Read-Host "Select destination (1-11, M, S, Q)"
    
    if ($choice.ToUpper() -eq "Q") {
        Write-Host "Exiting..."
        break
    }
    
    if ($choice.ToUpper() -eq "S") {
        Write-Host "Skipping..." -ForegroundColor Yellow
        continue
    }
    
    $folderName = $products[$choice]
    if ($folderName) {
        $destination = "images\$folderName\$($file.Name)"
        Move-Item $file.FullName $destination
        Write-Host "Moved to $folderName" -ForegroundColor Green
        $organized++
    } else {
        Write-Host "Invalid choice" -ForegroundColor Red
    }
    Write-Host ""
}

Write-Host "Organized $organized files" -ForegroundColor Green


