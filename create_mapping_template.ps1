# Create mapping template for manual image organization
Write-Host "Creating mapping template..." -ForegroundColor Cyan

# Get all JPG files
$jpgFiles = Get-ChildItem "*.jpg" | Sort-Object LastWriteTime

# Create template content
$template = @"
# Image Mapping Template
# Format: filename.jpg | destination_folder
# 
# Available destinations:
# - bangkok-renew (Night Cream)
# - pai-neck (Neck & Décolleté)  
# - chang-mai-spf (SPF50+ Cream)
# - chang-rai-foam (Foam Cleanser)
# - krabi-fade (Melanofade Cream)
# - khao-sok-relax (Day Cool Cream)
# - ko-pha-ngan-hydrate (Moisturizer)
# - ko-chang-acurenew (AcuRenew Serum)
# - ko-samui-skin-tight (Lift Serum)
# - thai-glow-serum (Revicode C Serum)
# - koh-phi-phi-clear (Gel Cleanser)
# - MIX (Multiple products in one image)
#
# Instructions:
# 1. Open each image file to see the product(s)
# 2. Replace 'DESTINATION' with the correct folder name
# 3. Save this file as 'image_mapping.txt'
# 4. Run: .\batch_organize.ps1

"@

# Add each file
foreach ($file in $jpgFiles) {
    $size = [math]::Round($file.Length / 1MB, 2)
    $template += "`n$($file.Name) | DESTINATION  # Size: $size MB, Time: $($file.LastWriteTime.ToString('HH:mm'))"
}

# Save template
Set-Content -Encoding UTF8 -Path "image_mapping_template.txt" -Value $template

Write-Host "Template created: image_mapping_template.txt" -ForegroundColor Green
Write-Host "Total images: $($jpgFiles.Count)" -ForegroundColor Yellow
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Cyan
Write-Host "1. Open image_mapping_template.txt"
Write-Host "2. For each line, replace 'DESTINATION' with the correct product folder"
Write-Host "3. Save as 'image_mapping.txt'"
Write-Host "4. Run: .\batch_organize.ps1"


