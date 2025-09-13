param(
  [string]$HeJson = 'data/products_he.json',
  [string]$EnJson = 'data/products_en.json',
  [string]$OutDir = 'dist'
)
$ErrorActionPreference='Stop'

function ReadJson($p){ 
  $content = Get-Content -Raw -Encoding UTF8 $p
  return $content | ConvertFrom-Json 
}

function ReadJsonHebrew($p){ 
  # Use byte-level reading for better UTF-8 handling
  $bytes = [System.IO.File]::ReadAllBytes($p)
  $content = [System.Text.Encoding]::UTF8.GetString($bytes)
  $content = $content -replace '[\uFEFF]', ''
  return $content | ConvertFrom-Json 
}

function Nz([string]$s){ if([string]::IsNullOrWhiteSpace($s)){ '' } else { $s } }

function BuildLuxuryGrid($items, $lang) {
  $grid = ""
  foreach($item in $items){
    $p = if($lang -eq 'he'){ $item.he } else { $item.en }
    if(-not $p){ continue }
    
    $id = $item.id
    $name = Nz $p.name
    $subtitle = Nz $p.subtitle
    $tagline = Nz $p.tagline
    $img = Nz $p.images.front
    $alt = if($p.images.alt){ $p.images.alt } else { "$name - Front" }
    
    # Fix image path for Hebrew template
    if($img -and $img.StartsWith('images/')){
      $img = "../$img"
    }
    
    $grid += @"
          <article class="product-card">
            <a href="product/$id.html" class="product-link">
              <div class="product-image-wrapper">
                <img src="$img" alt="$alt" class="product-image" loading="lazy" />
              </div>
              <div class="product-info">
                <h3 class="product-name">$name</h3>
                <p class="product-subtitle">$subtitle</p>
                <p class="product-tagline">$tagline</p>
              </div>
            </a>
          </article>
"@
  }
  return $grid
}

Write-Host "Building luxury cosmetics site..."

$he = ReadJson $HeJson
$en = ReadJson $EnJson

# Clean and recreate dist
if (Test-Path $OutDir){ Remove-Item -Recurse -Force $OutDir }
New-Item -ItemType Directory -Force -Path "$OutDir/en/product" | Out-Null
New-Item -ItemType Directory -Force -Path "$OutDir/he/product" | Out-Null

# Copy assets with luxury CSS
Copy-Item assets "$OutDir/assets" -Recurse -Force | Out-Null
# Replace style.css with style_luxury.css
Copy-Item "assets/style_luxury.css" "$OutDir/assets/style.css" -Force | Out-Null
Write-Host "Luxury assets copied"

# Copy images
Copy-Item images "$OutDir/images" -Recurse -Force | Out-Null
Write-Host "Images copied"

# Copy data files
Copy-Item data "$OutDir/data" -Recurse -Force | Out-Null

# Copy manifests
Copy-Item "manifest.webmanifest" "$OutDir/" -Force -ErrorAction SilentlyContinue
Copy-Item "robots.txt" "$OutDir/" -Force -ErrorAction SilentlyContinue
Copy-Item "sitemap.xml" "$OutDir/" -Force -ErrorAction SilentlyContinue

function Head($lang,$title,$desc,$prefix){
  $dir = if ($lang -eq 'he') { 'rtl' } else { 'ltr' }
  
  @"
<!doctype html>
<html lang="$lang" dir="$dir">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width,initial-scale=1" />
  <meta name="theme-color" content="#ffffff" />
  <title>$title</title>
  <meta name="description" content="$desc" />
  <link rel="stylesheet" href="${prefix}assets/style.css" />
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Assistant:wght@200;300;400;500;600&display=swap" rel="stylesheet">
</head>
<body class="$lang">
"@
}

function LuxuryNav($lang,$prefix){
  if($lang -eq 'he'){
@"
  <header class="header">
    <div class="header-content">
      <a href="${prefix}index.html" class="logo">לימור שקד</a>
      <nav class="nav">
        <a href="${prefix}index.html" class="nav-link">קטלוג</a>
        <a href="${prefix}about-limor.html" class="nav-link">מי זאת לימור</a>
        <a href="${prefix}brand-story.html" class="nav-link">סיפור המותג</a>
        <a href="${prefix}science.html" class="nav-link">המדע שלנו</a>
        <a href="${prefix}marketing-plan.html" class="nav-link">תוכנית שיווק</a>
        <a href="$prefix../en/index.html" class="lang-switch">EN</a>
      </nav>
    </div>
  </header>
"@
  } else {
@"
  <header class="header">
    <div class="header-content">
      <a href="${prefix}index.html" class="logo">Limor Shaked</a>
      <nav class="nav">
        <a href="${prefix}index.html" class="nav-link">Catalog</a>
        <a href="${prefix}about-limor.html" class="nav-link">About Limor</a>
        <a href="${prefix}brand-story.html" class="nav-link">Brand Story</a>
        <a href="${prefix}science.html" class="nav-link">Our Science</a>
        <a href="${prefix}marketing-plan.html" class="nav-link">Marketing Plan</a>
        <a href="$prefix../he/index.html" class="lang-switch">HE</a>
      </nav>
    </div>
  </header>
"@
  }
}

function LuxuryFooter($lang){ 
  $year = Get-Date -Format "yyyy"
  if($lang -eq 'he'){
    $heTexts = ReadJsonHebrew 'he/texts.json'
    $footerText = "&copy; $year " + $heTexts.footerText
  } else {
    $footerText = "&copy; $year Limor Shaked - Advanced Skincare"
  }
@"
  <footer class="footer">
    <div class="footer-content">
      <p>$footerText</p>
    </div>
  </footer>
</body>
</html>
"@
}

function BuildLuxuryIndex($lang, $items, $outPath){
  if($lang -eq 'he'){
    # Use pre-built template to avoid encoding issues
    $template = Get-Content -Raw -Encoding UTF8 "templates/he_index.html"
    $grid = BuildLuxuryGrid $items $lang
    $html = $template -replace "PRODUCTS_PLACEHOLDER", $grid
    Set-Content -Path $outPath -Value $html -Encoding UTF8
    return
  } else {
    $title = 'Limor Shaked - Advanced Skincare Collection'
    $desc = 'Luxury skincare collection inspired by Thailand. 11 advanced products for anti-aging and beauty science.'
    $heroTitle = 'Advanced Beauty Science'
    $heroSub = 'Luxury Collection Inspired by Thailand'
    $heroDesc = 'Discover the secrets of advanced skincare with 11 unique products combining innovative science and natural ingredients'
    $trustTitle = '30 Years of Excellence in Cosmetic Science'
    $research = 'Advanced Research'
    $researchDesc = 'Cutting-edge formulations backed by clinical studies and scientific innovation'
    $experts = 'Developed with Experts'
    $expertsDesc = 'Created in collaboration with leading dermatologists and beauty scientists'
    $natural = 'Natural + Science'
    $naturalDesc = 'Perfect balance between natural ingredients and advanced technology'
  }
  
  $prefix = '../'
  $html = Head $lang $title $desc $prefix
  $html += LuxuryNav $lang $prefix
  
  $html += @"
  <main class="main">
    <section class="hero-section">
      <div class="hero-content">
        <h1 class="hero-title">$heroTitle</h1>
        <p class="hero-subtitle">$heroSub</p>
        <p class="hero-description">$heroDesc</p>
      </div>
    </section>
    
    <section class="trust-section">
      <div class="container">
        <div class="trust-content">
          <h2 class="trust-title">$trustTitle</h2>
          <div class="trust-grid">
            <div class="trust-item">
              <div class="trust-icon">🔬</div>
              <h3>$research</h3>
              <p>$researchDesc</p>
            </div>
            <div class="trust-item">
              <div class="trust-icon">👨‍⚕️</div>
              <h3>$experts</h3>
              <p>$expertsDesc</p>
            </div>
            <div class="trust-item">
              <div class="trust-icon">🌿</div>
              <h3>$natural</h3>
              <p>$naturalDesc</p>
            </div>
          </div>
        </div>
      </div>
    </section>
    
    <section class="products-section">
      <div class="container">
        <div class="products-grid">
"@

  foreach($item in $items){
    $p = if($lang -eq 'he'){ $item.he } else { $item.en }
    if(-not $p){ continue }
    
    $id = $item.id
    $name = Nz $p.name
    $subtitle = Nz $p.subtitle
    $tagline = Nz $p.tagline
    $img = Nz $p.images.front
    $alt = if($p.images.alt){ $p.images.alt } else { "$name - Front" }
    
    # Fix image path
    if($img -and $img.StartsWith('images/')){
      $img = "../$img"
    }
    
    $html += @"
          <article class="product-card">
            <a href="product/$id.html" class="product-link">
              <div class="product-image-wrapper">
                <img src="$img" alt="$alt" class="product-image" loading="lazy" />
              </div>
              <div class="product-info">
                <h3 class="product-name">$name</h3>
                <p class="product-subtitle">$subtitle</p>
                <p class="product-tagline">$tagline</p>
              </div>
            </a>
          </article>
"@
  }
  
  $html += @"
        </div>
      </div>
    </section>
  </main>
"@
  $html += LuxuryFooter $lang
  
  # Write with UTF8 encoding
  Set-Content -Encoding UTF8 -Path $outPath -Value $html
}

function BuildLuxuryProduct($lang, $items, $dir){
  foreach($item in $items){
    $p = if($lang -eq 'he'){ $item.he } else { $item.en }
    if(-not $p){ continue }
    
    $id = $item.id
    $name = Nz $p.name
    $subtitle = Nz $p.subtitle
    $tagline = Nz $p.tagline
    $marketing = Nz $p.marketing_long
    $volume = Nz $p.volume
    $img = Nz $p.images.front
    $alt = if($p.images.alt){ $p.images.alt } else { "$name - Front" }
    
    # Fix image path for product pages
    if($img -and $img.StartsWith('images/')){
      $img = "../../$img"
    }
    
    $title = "$name - Limor Shaked"
    $desc = if($subtitle){ $subtitle } else { $tagline }
    $prefix = '../../'
    
    $html = Head $lang $title $desc $prefix
    $html += LuxuryNav $lang $prefix
    
    $html += @"
  <main class="main">
    <div class="container">
      <article class="product-detail">
        <div class="product-hero">
          <div class="product-gallery-section">
            <div class="main-image-container">
              <img src="$img" alt="$alt" class="product-main-image" />
            </div>
            <div class="gallery-thumbnails">
              <div class="thumbnail active">
                <img src="$img" alt="$alt - Main" />
              </div>
            </div>
          </div>
          <div class="product-info-section">
            <div class="product-breadcrumb">
              <a href="../index.html">Products</a> / <span>$name</span>
            </div>
            <h1 class="product-title">$name</h1>
            <p class="product-subtitle-detail">$subtitle</p>
            <p class="product-tagline-detail">$tagline</p>
            <div class="product-volume">$volume</div>
            <div class="product-price">
              <span class="price-label">Premium Skincare</span>
            </div>
            <div class="product-cta">
              <button class="cta-button primary">Find in Stores</button>
              <button class="cta-button secondary">Ask Expert</button>
            </div>
            <div class="product-marketing">
              <p>$marketing</p>
            </div>
          </div>
        </div>
"@

    # Add benefits if available
    if($p.benefits -and $p.benefits.Count -gt 0){
      $benefitsTitle = if($lang -eq 'he'){ 'Key Benefits' } else { 'Key Benefits' }
      $html += @"
        <section class="product-section">
          <h2>$benefitsTitle</h2>
          <ul class="benefits-list">
"@
      foreach($benefit in $p.benefits){
        $html += "            <li>$(Nz $benefit)</li>`n"
      }
      $html += @"
          </ul>
        </section>
"@
    }

    # Add directions if available
    if($p.directions){
      $directionsTitle = if($lang -eq 'he'){ 'Directions' } else { 'Directions' }
      $html += @"
        <section class="product-section">
          <h2>$directionsTitle</h2>
          <p class="directions">$(Nz $p.directions)</p>
        </section>
"@
    }

    # Add key actives if available
    if($p.key_actives -and $p.key_actives.Count -gt 0){
      $activesTitle = if($lang -eq 'he'){ 'Key Actives' } else { 'Key Actives' }
      $html += @"
        <section class="product-section">
          <h2>$activesTitle</h2>
          <ul class="actives-list">
"@
      foreach($active in $p.key_actives){
        $html += "            <li>$(Nz $active)</li>`n"
      }
      $html += @"
          </ul>
        </section>
"@
    }

    # Add INCI if available
    if($p.inci){
      $inciTitle = if($lang -eq 'he'){ 'Ingredients (INCI)' } else { 'Ingredients (INCI)' }
      $html += @"
        <section class="product-section">
          <h2>$inciTitle</h2>
          <p class="inci">$(Nz $p.inci)</p>
        </section>
"@
    }

    # Add warnings if available
    if($p.warnings){
      $warningsTitle = if($lang -eq 'he'){ 'Warnings' } else { 'Warnings' }
      $html += @"
        <section class="product-section">
          <h2>$warningsTitle</h2>
          <p class="warnings">$(Nz $p.warnings)</p>
        </section>
"@
    }

    $html += @"
      </article>
    </div>
  </main>
"@
    $html += LuxuryFooter $lang
    
    $outFile = Join-Path $dir "$id.html"
    Set-Content -Encoding UTF8 -Path $outFile -Value $html
  }
}

# Build sites
Write-Host "Building Hebrew site..."
BuildLuxuryIndex 'he' $he "$OutDir/he/index.html"
BuildLuxuryProduct 'he' $he "$OutDir/he/product"

Write-Host "Building English site..."
BuildLuxuryIndex 'en' $en "$OutDir/en/index.html"
BuildLuxuryProduct 'en' $en "$OutDir/en/product"

Write-Host ""
Write-Host "Luxury site build completed!"
Write-Host "Output: $OutDir"
Write-Host "Test locally: cd $OutDir ; python -m http.server 8080"
