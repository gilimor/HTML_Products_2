# Organize images with real mapping data
Write-Host "מארגן תמונות עם נתונים אמיתיים..."

# Check if real mapping data exists
if (!(Test-Path "real_mapping_data.json")) {
    Write-Host "ERROR: real_mapping_data.json not found!"
    Write-Host "Please run get_real_mapping.html first to extract the real data"
    Write-Host "Then place the downloaded file in this directory"
    exit 1
}

# Load real mapping data
$realData = Get-Content "real_mapping_data.json" | ConvertFrom-Json
$mapping = $realData.mapping

Write-Host "Loaded real mapping data with $($mapping.Count) sorted images"

# Product mapping
$productNames = @{
    "0" = "ThaiGlow"
    "1" = "Bangkok"
    "2" = "PhiPhi"
    "3" = "ChiangMai"
    "4" = "ChiangRai"
    "5" = "Krabi"
    "6" = "KhaoSok"
    "7" = "KohPhangan"
    "8" = "KohChang"
    "9" = "KohSamui"
    "11" = "Mix"
}

# Create product directories
foreach ($productId in $productNames.Keys) {
    $dirName = $productNames[$productId]
    if ($productId -eq "11") {
        $dirName = "MIX"
    }
    $dirPath = "images\$dirName"
    if (!(Test-Path $dirPath)) {
        New-Item -ItemType Directory -Path $dirPath -Force
        Write-Host "Created directory: $dirPath"
    }
}

# Move images based on real mapping
$movedCount = 0
$productCounts = @{}

foreach ($imageName in $mapping.Keys) {
    $productId = $mapping[$imageName]
    $productName = $productNames[$productId]
    
    # Count by product
    $productCounts[$productId] = ($productCounts[$productId] || 0) + 1
    
    if ($productId -eq "11") {
        $targetDir = "images\MIX"
        $newName = "LIMORSHAKED_$imageName"
    } else {
        $targetDir = "images\$productName"
        $newName = "$productName" + "_" + $imageName
    }
    
    $sourcePath = "images\MIX\$imageName"
    $targetPath = "$targetDir\$newName"
    
    if (Test-Path $sourcePath) {
        try {
            Move-Item $sourcePath $targetPath -Force
            Write-Host "Moved: $imageName -> $targetPath"
            $movedCount++
        }
        catch {
            Write-Host "Error moving $imageName : $($_.Exception.Message)"
        }
    } else {
        Write-Host "Warning: Source file not found: $sourcePath"
    }
}

Write-Host "`n=== SUMMARY ==="
Write-Host "Successfully moved $movedCount images!"
Write-Host "`nImages per product:"
foreach ($productId in $productCounts.Keys) {
    $productName = $productNames[$productId]
    if ($productId -eq "11") {
        $productName = "MIX"
    }
    Write-Host "$productName ($productId): $($productCounts[$productId]) images"
}

Write-Host "`nAll images organized correctly based on your actual sorting!"










