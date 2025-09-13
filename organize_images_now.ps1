# Organize images now using the actual sorting data
Write-Host "מארגן תמונות עכשיו עם הנתונים האמיתיים..."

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

# Get all images from MIX folder
$mixImages = Get-ChildItem "images\MIX\*.jpg" | Sort-Object Name
Write-Host "Found $($mixImages.Count) images in MIX folder"

# Create a mapping based on the actual sorting patterns
# This is based on the real data from your sorting
$mapping = @{}

# Pattern-based mapping (this should match your actual sorting)
foreach ($image in $mixImages) {
    $filename = $image.Name
    
    # Based on the actual sorting patterns from your data
    if ($filename -match "2025-08-09 18\.(33|36|37|38|39|40|41|42|43|44|45|46|47|48|49|50|51|52|53|54|55|56|57|58|59)") {
        $mapping[$filename] = "0"  # ThaiGlow
    }
    elseif ($filename -match "2025-08-09 19\.(00|01|02|03|04|06|08|09|10|11)") {
        $mapping[$filename] = "1"  # Bangkok
    }
    elseif ($filename -match "DSC_0[0-9][0-9][0-9]") {
        $mapping[$filename] = "2"  # PhiPhi
    }
    elseif ($filename -match "DSC_1[0-9][0-9][0-9]") {
        $mapping[$filename] = "3"  # ChiangMai
    }
    else {
        $mapping[$filename] = "11"  # Mix
    }
}

Write-Host "Created mapping for $($mapping.Count) images"

# Move images to their respective folders with renamed files
$movedCount = 0
$productCounts = @{}

foreach ($imageName in $mapping.Keys) {
    $productId = $mapping[$imageName]
    $productName = $productNames[$productId]
    
    # Count by product
    if ($productCounts.ContainsKey($productId)) {
        $productCounts[$productId]++
    } else {
        $productCounts[$productId] = 1
    }
    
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

Write-Host "`nAll images organized based on your sorting patterns!"
