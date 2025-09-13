# Fix all images - return everything to MIX and start over with REAL data
Write-Host "מחזיר את כל התמונות ל-MIX כדי להתחיל מחדש עם הנתונים האמיתיים..."

# Move ALL images back to MIX folder
$allImages = @()
foreach ($dir in Get-ChildItem "images" -Directory) {
    if ($dir.Name -ne "MIX") {
        Write-Host "Moving images from $($dir.Name) back to MIX..."
        $images = Get-ChildItem $dir.FullName
        foreach ($image in $images) {
            # Remove product prefix from filename to get original name
            $originalName = $image.Name
            
            # Remove product prefixes
            if ($originalName -match "^[A-Za-z]+_") {
                $originalName = $originalName -replace "^[A-Za-z]+_", ""
            }
            if ($originalName -match "^LIMORSHAKED_") {
                $originalName = $originalName -replace "^LIMORSHAKED_", ""
            }
            
            $targetPath = "images\MIX\$originalName"
            try {
                Move-Item $image.FullName $targetPath -Force
                Write-Host "Moved: $($image.Name) -> $originalName"
                $allImages += $originalName
            }
            catch {
                Write-Host "Error moving $($image.Name): $($_.Exception.Message)"
            }
        }
    }
}

Write-Host "`n=== ALL IMAGES RETURNED TO MIX ==="
Write-Host "Total images in MIX: $((Get-ChildItem images\MIX).Count)"
Write-Host "`nNow we need to use the REAL sorting data from your actual work!"
Write-Host "Please provide the real mapping data from your sorting session."










