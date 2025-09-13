param(
  [string]$HeJson = 'data/products_he.json',
  [string]$EnJson = 'data/products_en.json',
  [string]$MarketingHe = 'data/marketing_he.json',
  [string]$MarketingEn = 'data/marketing_en.json',
  [string]$OutDir = 'dist'
)
$ErrorActionPreference='Stop'

function ReadJson($p){ Get-Content -Raw -Encoding UTF8 $p | ConvertFrom-Json }
function Nz([string]$s){ if([string]::IsNullOrWhiteSpace($s)){ '' } else { $s } }

Write-Host "Building static site..."

$he = ReadJson $HeJson
$en = ReadJson $EnJson

# Create output directories
if (Test-Path $OutDir){ Remove-Item -Recurse -Force $OutDir }
New-Item -ItemType Directory -Force -Path "$OutDir/en/product" | Out-Null
New-Item -ItemType Directory -Force -Path "$OutDir/he/product" | Out-Null

# Copy assets
Copy-Item assets "$OutDir/assets" -Recurse -Force | Out-Null
Write-Host "Assets copied to $OutDir/assets"

# Copy existing HTML files as-is for now (they're already good)
Copy-Item "he/*.html" "$OutDir/he/" -Force | Out-Null
Copy-Item "en/*.html" "$OutDir/en/" -Force | Out-Null
Write-Host "HTML files copied"

# For now, use the dynamic site structure (index.html loads JSON)
# This is simpler and works well

# Copy JSON data files
Copy-Item "data" "$OutDir/data" -Recurse -Force | Out-Null
Write-Host "Data files copied"

# Copy manifest and other root files
Copy-Item "manifest.webmanifest" "$OutDir/" -Force -ErrorAction SilentlyContinue
Copy-Item "robots.txt" "$OutDir/" -Force -ErrorAction SilentlyContinue
Copy-Item "sitemap.xml" "$OutDir/" -Force -ErrorAction SilentlyContinue

Write-Host "Static build completed successfully!"
Write-Host "Output directory: $OutDir"
Write-Host "Site is ready for deployment."
Write-Host ""
Write-Host "To test locally:"
Write-Host "cd $OutDir"
Write-Host "python -m http.server 8080"










