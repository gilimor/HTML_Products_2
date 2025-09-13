# Batch Image Organization Tool
param(
    [string]$MappingFile = "image_mapping.txt"
)

Write-Host "=== Batch Image Organization ===" -ForegroundColor Cyan
Write-Host ""

# Products available
$products = @(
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

Write-Host "Available folders:" -ForegroundColor Yellow
$products | ForEach-Object { Write-Host "  - $_" }
Write-Host ""

# Check if mapping file exists
if (Test-Path $MappingFile) {
    Write-Host "Reading mapping from $MappingFile..." -ForegroundColor Green
    
    $organized = 0
    $skipped = 0
    
    Get-Content $MappingFile | ForEach-Object {
        $line = $_.Trim()
        if ($line -and $line -notlike "#*") {
            $parts = $line -split '\|', 2
            if ($parts.Count -eq 2) {
                $fileName = $parts[0].Trim()
                $destination = $parts[1].Trim()
                
                if (Test-Path $fileName) {
                    if ($destination -in $products) {
                        $targetPath = "images\$destination\$fileName"
                        try {
                            Move-Item $fileName $targetPath -ErrorAction Stop
                            Write-Host "✓ $fileName → $destination" -ForegroundColor Green
                            $organized++
                        } catch {
                            Write-Host "✗ Failed to move $fileName : $($_.Exception.Message)" -ForegroundColor Red
                            $skipped++
                        }
                    } else {
                        Write-Host "✗ Invalid destination '$destination' for $fileName" -ForegroundColor Red
                        $skipped++
                    }
                } else {
                    Write-Host "✗ File not found: $fileName" -ForegroundColor Yellow
                    $skipped++
                }
            }
        }
    }
    
    Write-Host ""
    Write-Host "Organization complete!" -ForegroundColor Cyan
    Write-Host "Organized: $organized files" -ForegroundColor Green
    Write-Host "Skipped: $skipped files" -ForegroundColor Yellow
    
} else {
    Write-Host "Mapping file '$MappingFile' not found." -ForegroundColor Red
    Write-Host ""
    Write-Host "Please create a mapping file with the format:" -ForegroundColor Yellow
    Write-Host "filename.jpg | destination_folder" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Example:" -ForegroundColor Gray
    Write-Host "2025-08-09 18.33.39.jpg | bangkok-renew"
    Write-Host "2025-08-09 18.36.50.jpg | MIX"
    Write-Host "2025-08-09 18.37.03.jpg | pai-neck"
    Write-Host ""
}


