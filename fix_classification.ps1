# Fix over-classification - move most images back to MIX
Write-Host "Fixing over-classification..." -ForegroundColor Cyan

# Move most images from ko-chang-acurenew to MIX (keep only 3-5)
$koChangFiles = Get-ChildItem "images\ko-chang-acurenew" | Sort-Object LastWriteTime
$keepCount = 5
$moveCount = 0

for ($i = $keepCount; $i -lt $koChangFiles.Count; $i++) {
    $file = $koChangFiles[$i]
    try {
        Move-Item $file.FullName "images\MIX\$($file.Name)" -ErrorAction Stop
        Write-Host "Moved $($file.Name) to MIX" -ForegroundColor Yellow
        $moveCount++
    } catch {
        Write-Host "Failed to move $($file.Name)" -ForegroundColor Red
    }
}

# Move most images from ko-pha-ngan-hydrate to MIX (keep only 3-5)
$koPhaFiles = Get-ChildItem "images\ko-pha-ngan-hydrate" | Sort-Object LastWriteTime
$keepCount = 5

for ($i = $keepCount; $i -lt $koPhaFiles.Count; $i++) {
    $file = $koPhaFiles[$i]
    try {
        Move-Item $file.FullName "images\MIX\$($file.Name)" -ErrorAction Stop
        Write-Host "Moved $($file.Name) to MIX" -ForegroundColor Yellow
        $moveCount++
    } catch {
        Write-Host "Failed to move $($file.Name)" -ForegroundColor Red
    }
}

Write-Host ""
Write-Host "Fixed classification!" -ForegroundColor Cyan
Write-Host "Moved $moveCount files back to MIX" -ForegroundColor Green

# Show final counts
Write-Host ""
Write-Host "Final counts:" -ForegroundColor Cyan
Write-Host "ko-chang-acurenew: $((Get-ChildItem 'images\ko-chang-acurenew').Count) files" -ForegroundColor White
Write-Host "ko-pha-ngan-hydrate: $((Get-ChildItem 'images\ko-pha-ngan-hydrate').Count) files" -ForegroundColor White
Write-Host "MIX: $((Get-ChildItem 'images\MIX').Count) files" -ForegroundColor White


