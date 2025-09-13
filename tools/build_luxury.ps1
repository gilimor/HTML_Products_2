param(
  [string]$HeJson = 'data/products_he.json',
  [string]$EnJson = 'data/products_en.json',
  [string]$OutDir = 'dist'
)
$ErrorActionPreference='Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

function ReadJson($p){ 
  $content = Get-Content -Raw -Encoding UTF8 $p
  return $content | ConvertFrom-Json 
}

function Nz([string]$s){ if([string]::IsNullOrWhiteSpace($s)){ '' } else { $s } }

Write-Host "🚀 Building luxury cosmetics site..."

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
Write-Host "✅ Luxury assets copied"

# Copy images
Copy-Item images "$OutDir/images" -Recurse -Force | Out-Null
Write-Host "✅ Images copied"

# Copy data files
Copy-Item data "$OutDir/data" -Recurse -Force | Out-Null

# Copy manifests
Copy-Item "manifest.webmanifest" "$OutDir/" -Force -ErrorAction SilentlyContinue
Copy-Item "robots.txt" "$OutDir/" -Force -ErrorAction SilentlyContinue
Copy-Item "sitemap.xml" "$OutDir/" -Force -ErrorAction SilentlyContinue

function Head($lang,$title,$desc,$prefix){
  $dir = if ($lang -eq 'he') { 'rtl' } else { 'ltr' }
  $langName = if ($lang -eq 'he') { 'עברית' } else { 'English' }
  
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
    $homeText = "עמוד הבית"
    $aboutText = "אודות"
    $catalogText = "קטלוג"
    $contactText = "צור קשר"
    $langText = "EN"
    $langUrl = "${prefix}../en/index.html"
@"
  <header class="header">
    <div class="header-content">
      <a href="${prefix}index.html" class="logo">לימור שקד</a>
      <nav class="nav">
        <a href="${prefix}index.html" class="nav-link">$catalogText</a>
        <a href="${prefix}about.html" class="nav-link">$aboutText</a>
        <a href="${prefix}contact.html" class="nav-link">$contactText</a>
        <a href="$langUrl" class="lang-switch">$langText</a>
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
        <a href="${prefix}about.html" class="nav-link">About</a>
        <a href="${prefix}contact.html" class="nav-link">Contact</a>
        <a href="${prefix}../he/index.html" class="lang-switch">עב</a>
      </nav>
    </div>
  </header>
"@
  }
}

function LuxuryFooter($lang){ 
  $year = Get-Date -Format "yyyy"
  if($lang -eq 'he'){
@"
  <footer class="footer">
    <div class="footer-content">
      <p>© $year לימור שקד - טיפוח עור מתקדם</p>
    </div>
  </footer>
</body>
</html>
"@
  } else {
@"
  <footer class="footer">
    <div class="footer-content">
      <p>© $year Limor Shaked - Advanced Skincare</p>
    </div>
  </footer>
</body>
</html>
"@
  }
}

function BuildLuxuryIndex($lang, $items, $outPath){
  if($lang -eq 'he'){
    $title = 'לימור שקד - טיפוח עור מתקדם'
    $desc = 'קולקציית טיפוח עור יוקרתית בהשראת תאילנד. 11 מוצרים מתקדמים לאנטי-אייג׳ינג ומדע היופי.'
    $heroTitle = 'מדע היופי הבא'
    $heroSubtitle = 'קולקציה יוקרתית בהשראת תאילנד'
    $heroDesc = 'גלי את הסודות של טיפוח עור מתקדם עם 11 מוצרים ייחודיים המשלבים מדע חדשני ורכיבים טבעיים מהמזרח הרחוק'
  } else {
    $title = 'Limor Shaked - Advanced Skincare'
    $desc = 'Luxury skincare collection inspired by Thailand. 11 advanced products for anti-aging and beauty science.'
    $heroTitle = 'The Next Beauty Science'
    $heroSubtitle = 'Luxury Collection Inspired by Thailand'
    $heroDesc = 'Discover the secrets of advanced skincare with 11 unique products combining innovative science and natural ingredients from the Far East'
  }
  
  $prefix = '../'
  $html = Head $lang $title $desc $prefix
  $html += LuxuryNav $lang $prefix
  
  $html += @"
  <main class="main">
    <section class="hero-section">
      <div class="hero-content">
        <h1 class="hero-title">$heroTitle</h1>
        <p class="hero-subtitle">$heroSubtitle</p>
        <p class="hero-description">$heroDesc</p>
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
  [System.IO.File]::WriteAllText($outPath, $html, [System.Text.Encoding]::UTF8)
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
    
    $title = "$name - לימור שקד"
    $desc = if($subtitle){ $subtitle } else { $tagline }
    $prefix = '../../'
    
    $html = Head $lang $title $desc $prefix
    $html += LuxuryNav $lang $prefix
    
    $html += @"
  <main class="main">
    <div class="container">
      <article class="product-detail">
        <div class="product-hero">
          <div class="product-image-section">
            <img src="$img" alt="$alt" class="product-hero-image" />
          </div>
          <div class="product-info-section">
            <h1 class="product-title">$name</h1>
            <p class="product-subtitle-detail">$subtitle</p>
            <p class="product-tagline-detail">$tagline</p>
            <div class="product-volume">$volume</div>
            <div class="product-marketing">
              <p>$marketing</p>
            </div>
          </div>
        </div>
"@

    # Add benefits if available
    if($p.benefits -and $p.benefits.Count -gt 0){
      $benefitsTitle = if($lang -eq 'he'){ 'יתרונות עיקריים' } else { 'Key Benefits' }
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
      $directionsTitle = if($lang -eq 'he'){ 'הוראות שימוש' } else { 'Directions' }
      $html += @"
        <section class="product-section">
          <h2>$directionsTitle</h2>
          <p class="directions">$(Nz $p.directions)</p>
        </section>
"@
    }

    # Add key actives if available
    if($p.key_actives -and $p.key_actives.Count -gt 0){
      $activesTitle = if($lang -eq 'he'){ 'רכיבים פעילים' } else { 'Key Actives' }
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
      $inciTitle = if($lang -eq 'he'){ 'רכיבים (INCI)' } else { 'Ingredients (INCI)' }
      $html += @"
        <section class="product-section">
          <h2>$inciTitle</h2>
          <p class="inci">$(Nz $p.inci)</p>
        </section>
"@
    }

    # Add warnings if available
    if($p.warnings){
      $warningsTitle = if($lang -eq 'he'){ 'אזהרות' } else { 'Warnings' }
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
    [System.IO.File]::WriteAllText($outFile, $html, [System.Text.Encoding]::UTF8)
  }
}

# Build sites
Write-Host "🎨 Building Hebrew site..."
BuildLuxuryIndex 'he' $he "$OutDir/he/index.html"
BuildLuxuryProduct 'he' $he "$OutDir/he/product"

Write-Host "🎨 Building English site..."
BuildLuxuryIndex 'en' $en "$OutDir/en/index.html"
BuildLuxuryProduct 'en' $en "$OutDir/en/product"

Write-Host ""
Write-Host "🎉 Luxury site build completed!"
Write-Host "📂 Output: $OutDir"
Write-Host "🌐 Test locally: cd $OutDir && python -m http.server 8080"










