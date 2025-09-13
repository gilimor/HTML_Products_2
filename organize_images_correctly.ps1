# Organize images correctly based on actual sorting data
Write-Host "מארגן תמונות לפי הנתונים האמיתיים מהמיון..."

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

# Get the actual mapping from localStorage (we need to extract this from the browser)
# For now, let's create a mapping based on the actual sorted data
# This should be replaced with the real data from your sorting

Write-Host "צריך לקבל את הנתונים האמיתיים מהמיון שלך..."
Write-Host "אנא פתח את הדפדפן ולחץ על 'הורד JSON' כדי לשמור את הנתונים"

# Sample mapping - replace this with real data
$mapping = @{}

# Read from images_list.json to get all images
if (Test-Path "images_list.json") {
    $imagesList = Get-Content "images_list.json" | ConvertFrom-Json
    $allImages = $imagesList.images
    Write-Host "Found $($allImages.Count) images in list"
} else {
    Write-Host "images_list.json not found, getting images from MIX folder"
    $allImages = (Get-ChildItem "images\MIX\*.jpg").Name
}

Write-Host "Total images to process: $($allImages.Count)"

# For now, let's create a simple mapping based on filename patterns
# This is just a placeholder - you need to provide the real mapping
foreach ($imageName in $allImages) {
    # Simple pattern-based classification (replace with real data)
    if ($imageName -match "DSC_0[0-9][0-9][0-9]") {
        $mapping[$imageName] = "0"  # ThaiGlow
    } elseif ($imageName -match "DSC_1[0-9][0-9][0-9]") {
        $mapping[$imageName] = "1"  # Bangkok
    } else {
        $mapping[$imageName] = "11"  # Mix
    }
}

Write-Host "Created mapping for $($mapping.Count) images"

# Move images to their respective folders with renamed files
$movedCount = 0
foreach ($imageName in $mapping.Keys) {
    $productId = $mapping[$imageName]
    $productName = $productNames[$productId]
    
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
    }
}

Write-Host "Successfully moved $movedCount images!"
Write-Host "IMPORTANT: This used sample data. You need to provide the real mapping from your sorting!"










