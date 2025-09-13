# Auto-classify remaining images based on patterns
Write-Host "Auto-classifying remaining images..." -ForegroundColor Cyan

# Get all remaining JPG files
$remainingFiles = Get-ChildItem "*.jpg" | Sort-Object LastWriteTime

Write-Host "Found $($remainingFiles.Count) remaining images" -ForegroundColor Yellow

# Create a simple classification based on file size and time patterns
# Large files (8MB+) are usually multi-product shots -> MIX
# Medium files (1-3MB) are usually single products
# Small files (<1MB) are usually details

$moved = 0
$skipped = 0

foreach ($file in $remainingFiles) {
    $size = [math]::Round($file.Length / 1MB, 2)
    $destination = ""
    
    # Classify by size
    if ($size -gt 8) {
        $destination = "MIX"  # Large files are usually multi-product
    } elseif ($size -lt 1) {
        $destination = "MIX"  # Small files are usually details
    } else {
        # Medium files - try to classify by time patterns
        $time = $file.LastWriteTime
        $hour = $time.Hour
        $minute = $time.Minute
        
        # Based on our analysis, certain time ranges had specific products
        if ($minute -ge 50 -and $minute -le 59) {
            $destination = "ko-pha-ngan-hydrate"  # Time range 18:50-18:59 had this product
        } elseif ($minute -ge 0 -and $minute -le 10) {
            $destination = "ko-chang-acurenew"    # Time range 19:00-19:10 had this product
        } else {
            $destination = "MIX"  # Default to MIX for unclear cases
        }
    }
    
    if ($destination) {
        $targetPath = "images\$destination\$($file.Name)"
        try {
            Move-Item $file.FullName $targetPath -ErrorAction Stop
            Write-Host "Moved $($file.Name) ($size MB) to $destination" -ForegroundColor Green
            $moved++
        } catch {
            Write-Host "Failed to move $($file.Name) : $($_.Exception.Message)" -ForegroundColor Red
            $skipped++
        }
    }
}

Write-Host ""
Write-Host "Auto-classification complete!" -ForegroundColor Cyan
Write-Host "Moved: $moved files" -ForegroundColor Green
Write-Host "Skipped: $skipped files" -ForegroundColor Yellow


