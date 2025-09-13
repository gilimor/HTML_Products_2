# Smart Image Organization Helper
# Provides better interface for organizing product images

param(
    [int]$BatchSize = 5
)

Write-Host "=== Smart Image Organization Tool ===" -ForegroundColor Cyan
Write-Host ""

# Check if images directory exists
if (!(Test-Path "images")) {
    Write-Host "ERROR: images directory not found!" -ForegroundColor Red
    exit 1
}

# Get all JPG files
$jpgFiles = Get-ChildItem "*.jpg" | Sort-Object LastWriteTime

if ($jpgFiles.Count -eq 0) {
    Write-Host "No JPG files found in current directory." -ForegroundColor Yellow
    exit 0
}

Write-Host "Found $($jpgFiles.Count) JPG files to organize" -ForegroundColor Green

# Product mapping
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

function Show-Menu {
    Write-Host ""
    Write-Host "=== Product Selection ===" -ForegroundColor Yellow
    Write-Host "1.  Bangkok Renew (Night Cream)"
    Write-Host "2.  Pai (Neck & Décolleté)"
    Write-Host "3.  Chang Mai (SPF50+ Cream)"
    Write-Host "4.  Chang Rai (Foam Cleanser)"
    Write-Host "5.  Krabi Fade (Melanofade Cream)"
    Write-Host "6.  Khao Sok Relax (Day Cool Cream)"
    Write-Host "7.  Ko Pha Ngan Hydrate (Moisturizer)"
    Write-Host "8.  Ko Chang (AcuRenew Serum)"
    Write-Host "9.  Ko Samui Skin Tight (Lift Serum)"
    Write-Host "10. Thai Glow (Revicode C Serum)"
    Write-Host "11. Koh Phi Phi Clear (Gel Cleanser)"
    Write-Host "M.  MIX (Multiple products)" -ForegroundColor Magenta
    Write-Host "S.  SKIP this image" -ForegroundColor Yellow
    Write-Host "Q.  QUIT" -ForegroundColor Red
    Write-Host ""
}

function Move-ImageToFolder {
    param($File, $ProductKey)
    
    if ($ProductKey -eq "S") {
        Write-Host "Skipping $($File.Name)" -ForegroundColor Yellow
        return $false
    }
    
    if ($ProductKey -eq "Q") {
        return "QUIT"
    }
    
    $folderName = $products[$ProductKey]
    if (-not $folderName) {
        Write-Host "Invalid selection!" -ForegroundColor Red
        return $false
    }
    
    $destination = "images\$folderName\$($File.Name)"
    
    try {
        Move-Item $File.FullName $destination -ErrorAction Stop
        Write-Host "✓ Moved to $folderName folder" -ForegroundColor Green
        return $true
    } catch {
        Write-Host "ERROR: Failed to move file - $($_.Exception.Message)" -ForegroundColor Red
        return $false
    }
}

# Process files in batches
$organized = 0
$currentIndex = 0

while ($currentIndex -lt $jpgFiles.Count) {
    $batch = $jpgFiles[$currentIndex..([Math]::Min($currentIndex + $BatchSize - 1, $jpgFiles.Count - 1))]
    
    foreach ($file in $batch) {
        Clear-Host
        Write-Host "=== Image $($currentIndex + 1) of $($jpgFiles.Count) ===" -ForegroundColor Cyan
        Write-Host ""
        Write-Host "File: $($file.Name)" -ForegroundColor White
        Write-Host "Size: $([math]::Round($file.Length / 1MB, 2)) MB"
        Write-Host "Date: $($file.LastWriteTime)"
        Write-Host ""
        Write-Host "To view this image, open: $($file.FullName)" -ForegroundColor Yellow
        
        Show-Menu
        
        do {
            $choice = Read-Host "Select destination (1-11, M, S, Q)"
            $result = Move-ImageToFolder -File $file -ProductKey $choice.ToUpper()
            
            if ($result -eq "QUIT") {
                Write-Host "Exiting..." -ForegroundColor Red
                Write-Host "Organized $organized files" -ForegroundColor Green
                exit 0
            } elseif ($result) {
                $organized++
                break
            }
        } while ($true)
        
        $currentIndex++
    }
}

Write-Host ""
Write-Host "=== Organization Complete! ===" -ForegroundColor Cyan
Write-Host "Successfully organized $organized files" -ForegroundColor Green


