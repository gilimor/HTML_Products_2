# Fix image organization - move all images back to MIX and reorganize properly
Write-Host "מחזיר את כל התמונות ל-MIX..."

# Move all images back to MIX
$allImages = @()
foreach ($dir in Get-ChildItem "images" -Directory) {
    if ($dir.Name -ne "MIX") {
        Write-Host "Moving images from $($dir.Name) back to MIX..."
        $images = Get-ChildItem $dir.FullName
        foreach ($image in $images) {
            # Remove product prefix from filename
            $originalName = $image.Name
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
            }
            catch {
                Write-Host "Error moving $($image.Name): $($_.Exception.Message)"
            }
        }
    }
}

Write-Host "כל התמונות הוחזרו ל-MIX!"
Write-Host "עכשיו צריך להשתמש בנתונים האמיתיים מהמיון שלך..."

# Count remaining images in MIX
$mixCount = (Get-ChildItem "images\MIX").Count
Write-Host "תמונות ב-MIX: $mixCount"










