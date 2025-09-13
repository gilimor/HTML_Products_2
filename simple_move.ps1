# Simple image moving script
Write-Host "Moving images based on mapping..." -ForegroundColor Cyan

# Read mapping file
$mapping = Get-Content "image_mapping.txt" | Where-Object { $_ -and $_ -notlike "#*" }

$moved = 0
$skipped = 0

foreach ($line in $mapping) {
    $parts = $line -split '\|', 2
    if ($parts.Count -eq 2) {
        $fileName = $parts[0].Trim()
        $destination = $parts[1].Trim()
        
        if (Test-Path $fileName) {
            $targetPath = "images\$destination\$fileName"
            try {
                Move-Item $fileName $targetPath -ErrorAction Stop
                Write-Host "✓ $fileName → $destination" -ForegroundColor Green
                $moved++
            } catch {
                Write-Host "✗ Failed to move $fileName : $($_.Exception.Message)" -ForegroundColor Red
                $skipped++
            }
        } else {
            Write-Host "✗ File not found: $fileName" -ForegroundColor Yellow
            $skipped++
        }
    }
}

Write-Host ""
Write-Host "Move complete!" -ForegroundColor Cyan
Write-Host "Moved: $moved files" -ForegroundColor Green
Write-Host "Skipped: $skipped files" -ForegroundColor Yellow


