# Image Organization Helper for Limor Shaked Products
# This script helps organize product images into folders

Write-Host "=== Limor Shaked - Image Organization Helper ===" -ForegroundColor Cyan
Write-Host ""

# List all JPG files in the root directory
$jpgFiles = Get-ChildItem "*.jpg" | Sort-Object Name

Write-Host "Found $($jpgFiles.Count) JPG files to organize" -ForegroundColor Green
Write-Host ""

# Product list from MASTER_PROMPT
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
    "koh-phi-phi-clear"
)

Write-Host "Product folders available:" -ForegroundColor Yellow
$products | ForEach-Object { Write-Host "  - $_" }
Write-Host "  - MIX (for images with 2+ products)" -ForegroundColor Magenta
Write-Host ""

# Interactive mode for manual sorting
Write-Host "Starting interactive organization..." -ForegroundColor Green
Write-Host "For each image, you can:"
Write-Host "  1. Enter product name (e.g., 'bangkok-renew')"
Write-Host "  2. Enter 'MIX' for images with multiple products"
Write-Host "  3. Enter 'SKIP' to skip this image"
Write-Host "  4. Enter 'QUIT' to exit"
Write-Host ""

$organized = 0
foreach ($file in $jpgFiles) {
    Write-Host "Processing: $($file.Name)" -ForegroundColor White
    Write-Host "File size: $([math]::Round($file.Length / 1MB, 2)) MB"
    
    # Show some context
    $choice = Read-Host "Enter destination folder (product name, MIX, SKIP, or QUIT)"
    
    switch ($choice.ToLower()) {
        "quit" { 
            Write-Host "Exiting..." -ForegroundColor Red
            break
        }
        "skip" {
            Write-Host "Skipping $($file.Name)" -ForegroundColor Yellow
            continue
        }
        "mix" {
            $destination = "images\MIX\$($file.Name)"
            Move-Item $file.FullName $destination
            Write-Host "Moved to MIX folder" -ForegroundColor Magenta
            $organized++
        }
        default {
            if ($choice -in $products) {
                $destination = "images\$choice\$($file.Name)"
                Move-Item $file.FullName $destination
                Write-Host "Moved to $choice folder" -ForegroundColor Green
                $organized++
            } else {
                Write-Host "Invalid folder name. Skipping..." -ForegroundColor Red
            }
        }
    }
    Write-Host ""
}

Write-Host "Organization complete!" -ForegroundColor Cyan
Write-Host "Organized $organized files" -ForegroundColor Green


