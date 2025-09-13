# Quick batch review of images
Write-Host "=== סקירה מהירה של תמונות ===" -ForegroundColor Cyan

# Get DSC images starting from 614
$images = Get-ChildItem "DSC_*.JPG" | Sort-Object Name | Select-Object -Skip 53 -First 20

Write-Host "מציג 20 תמונות מ-DSC_0614 ואילך..." -ForegroundColor Yellow
Write-Host ""

foreach ($image in $images) {
    $size = [math]::Round($image.Length / 1MB, 1)
    Write-Host ">>> $($image.Name) - $size MB <<<" -ForegroundColor Cyan
    Write-Host "נתיב: file:///$($image.FullName.Replace('\', '/'))" -ForegroundColor Gray
    Write-Host ""
    
    # Pause for manual review
    $input = Read-Host "לחץ Enter לתמונה הבאה, או הקלד מוצר: (1=bangkok, 2=pai, 3=chang-mai, 4=chang-rai, 5=krabi, 6=khao-sok, 7=ko-pha-ngan, 8=ko-chang, 9=ko-samui, 10=thai-glow, 11=koh-phi-phi, m=MIX, s=SKIP)"
    
    if ($input -eq "s") {
        continue
    } elseif ($input -eq "1") {
        Move-Item $image.FullName "images\bangkok-renew\"
        Write-Host "✓ הועבר ל-bangkok-renew" -ForegroundColor Green
    } elseif ($input -eq "2") {
        Move-Item $image.FullName "images\pai-neck\"
        Write-Host "✓ הועבר ל-pai-neck" -ForegroundColor Green
    } elseif ($input -eq "3") {
        Move-Item $image.FullName "images\chang-mai-spf\"
        Write-Host "✓ הועבר ל-chang-mai-spf" -ForegroundColor Green
    } elseif ($input -eq "4") {
        Move-Item $image.FullName "images\chang-rai-foam\"
        Write-Host "✓ הועבר ל-chang-rai-foam" -ForegroundColor Green
    } elseif ($input -eq "5") {
        Move-Item $image.FullName "images\krabi-fade\"
        Write-Host "✓ הועבר ל-krabi-fade" -ForegroundColor Green
    } elseif ($input -eq "6") {
        Move-Item $image.FullName "images\khao-sok-relax\"
        Write-Host "✓ הועבר ל-khao-sok-relax" -ForegroundColor Green
    } elseif ($input -eq "7") {
        Move-Item $image.FullName "images\ko-pha-ngan-hydrate\"
        Write-Host "✓ הועבר ל-ko-pha-ngan-hydrate" -ForegroundColor Green
    } elseif ($input -eq "8") {
        Move-Item $image.FullName "images\ko-chang-acurenew\"
        Write-Host "✓ הועבר ל-ko-chang-acurenew" -ForegroundColor Green
    } elseif ($input -eq "9") {
        Move-Item $image.FullName "images\ko-samui-skin-tight\"
        Write-Host "✓ הועבר ל-ko-samui-skin-tight" -ForegroundColor Green
    } elseif ($input -eq "10") {
        Move-Item $image.FullName "images\thai-glow-serum\"
        Write-Host "✓ הועבר ל-thai-glow-serum" -ForegroundColor Green
    } elseif ($input -eq "11") {
        Move-Item $image.FullName "images\koh-phi-phi-clear\"
        Write-Host "✓ הועבר ל-koh-phi-phi-clear" -ForegroundColor Green
    } elseif ($input -eq "m") {
        Move-Item $image.FullName "images\MIX\"
        Write-Host "✓ הועבר ל-MIX" -ForegroundColor Yellow
    }
    
    Write-Host ""
}


