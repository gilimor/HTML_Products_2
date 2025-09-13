# Fix duplicate version selectors and CSS in all product pages
$productFiles = Get-ChildItem "dist\he\v2\product\*.html"

foreach ($file in $productFiles) {
    Write-Host "Fixing duplicates in $($file.Name)..."
    
    # Read the file content
    $content = Get-Content $file.FullName -Encoding UTF8 -Raw
    
    # Remove duplicate version selector CSS (keep only the first one)
    $content = $content -replace '(\s*<style>\s*\.version-selector[^<]*</style>\s*){2,}', '$1'
    
    # Remove duplicate version selector HTML (keep only the first one)
    $content = $content -replace '(\s*<!-- Version Selector -->\s*<div class="version-selector">[^<]*</div>\s*){2,}', '$1'
    
    # Remove duplicate JavaScript (keep only the first one)
    $content = $content -replace '(\s*<script>\s*function switchVersion[^<]*</script>\s*){2,}', '$1'
    
    # Write the cleaned content back to file
    Set-Content -Path $file.FullName -Value $content -Encoding UTF8 -NoNewline
}

Write-Host "All duplicates fixed successfully!"










