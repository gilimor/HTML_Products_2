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

$he = ReadJson $HeJson
$en = ReadJson $EnJson
$mh = ReadJson $MarketingHe
$me = ReadJson $MarketingEn

if (Test-Path $OutDir){ Remove-Item -Recurse -Force $OutDir }
New-Item -ItemType Directory -Force -Path "$OutDir/en/product" | Out-Null
New-Item -ItemType Directory -Force -Path "$OutDir/he/product" | Out-Null
Copy-Item assets "$OutDir/assets" -Recurse -Force | Out-Null

function Head($lang,$title,$desc,$prefix){
  $dir = if ($lang -eq 'he') { 'rtl' } else { 'ltr' }
  @"
<!doctype html>
<html lang="$lang" dir="$dir">
  <head>
    <meta charset="utf-8" />
    <meta name="viewport" content="width=device-width,initial-scale=1" />
    <meta name="theme-color" content="#ffffff" />
    <link rel="icon" href="${prefix}assets/favicon/icon-192.png" sizes="192x192" />
    <link rel="icon" href="${prefix}assets/favicon/icon-512.png" sizes="512x512" />
    <title>$title</title>
    <meta name="description" content="$desc" />
    <link rel="stylesheet" href="${prefix}assets/style.css" />
  </head>
  <body class="$lang">
"@
}

function Nav($lang,$prefix){
  if($lang -eq 'he'){
@"
    <header class="site-header" role="banner">
      <div class="brand"><a href="${prefix}index.html">Limor Shaked</a><span class="tagline">טיפוח עור חדשני — יופי נצחי</span></div>
      <nav class="site-nav" aria-label="ניווט ראשי">
        <a href="${prefix}index.html">קטלוג</a>
        <a href="${prefix}about.html">אודות</a>
        <a href="${prefix}professional.html">מקצועי</a>
        <a href="${prefix}faq.html">שאלות נפוצות</a>
        <a href="${prefix}marketing.html">שיווק</a>
        <a class="lang-switch" href="../en/index.html" hreflang="en">EN</a>
      </nav>
    </header>
"@
  } else {
@"
    <header class="site-header" role="banner">
      <div class="brand"><a href="${prefix}index.html">Limor Shaked</a><span class="tagline">Innovative Skincare — Timeless Beauty</span></div>
      <nav class="site-nav" aria-label="Primary">
        <a href="${prefix}index.html">Catalog</a>
        <a href="${prefix}about.html">About</a>
        <a href="${prefix}professional.html">Professional</a>
        <a href="${prefix}faq.html">FAQ</a>
        <a href="${prefix}marketing.html">Marketing</a>
        <a class="lang-switch" href="../he/index.html" hreflang="he">HE</a>
      </nav>
    </header>
"@
  }
}

function Footer(){
@"
    <footer class="site-footer" role="contentinfo">
      <small>© Limor Shaked — Innovative Skincare</small>
    </footer>
    <script src="../assets/app.js" defer></script>
  </body>
</html>
"@
}

function BuildIndex($lang, $items, $mkt, $outPath){
  $title = if($lang -eq 'he'){ 'קטלוג מוצרים — Limor Shaked' } else { 'Product Catalog — Limor Shaked' }
  $desc = if($lang -eq 'he'){ 'קטלוג מוצרים דו-לשוני — טיפוח עור חדשני.' } else { 'Bilingual product catalog — Innovative skincare.' }
  # dist/{he|en}/index.html -> assets are in dist/assets
  $prefix = '../'
  $html = Head $lang $title $desc $prefix
  $html += (Nav $lang $prefix)
  
  $heroTitle = if($lang -eq 'he'){ 'טיפוח עור חדשני לחיים האמיתיים' } else { 'Innovative Skincare for Real Life' }
  $heroDesc = if($lang -eq 'he'){ 'רוטינות מקצועיות עם טון קליני רגוע.' } else { 'Professional-minded routines with a calm, clinical tone.' }
  
  $html += @"
    <main id="main" tabindex="-1">
      <section class="hero">
        <h1>$heroTitle</h1>
        <p>$heroDesc</p>
      </section>
      <section aria-label="Products list"><div class="grid">
"@
  foreach($it in $items){
    $p = if($lang -eq 'he'){ $it.he } else { $it.en }
    if(-not $p){ continue }
    $id=$it.id
    $name=Nz $p.name; $sub=Nz $p.subtitle
    $img = Nz $p.images.front; $alt = if(Nz $p.images.alt){ $p.images.alt } else { $name }
    $html += @"
        <article class="card">
          <a class="card-link" href="product/$id.html" aria-label="$name">
            <img loading="lazy" width="360" height="480" src="$img" alt="$alt" />
            <h3>$name</h3><p class="subtitle">$sub</p>
          </a>
        </article>
"@
  }
  $html += @"
      </div></section>
    </main>
"@ + (Footer)
  Set-Content -Encoding UTF8 -Path $outPath -Value $html
}

function BuildProduct($lang, $items, $mkt, $dir){
  foreach($it in $items){
    $p = if($lang -eq 'he'){ $it.he } else { $it.en }
    if(-not $p){ continue }
    $id=$it.id
    # dist/{he|en}/product/*.html -> assets are in dist/assets
    $prefix = '../../'
    $title = if($p.seo -and $p.seo.title){ $p.seo.title } else { 'Product — ' + (Nz $p.name) }
    $desc  = if($p.seo -and $p.seo.description){ $p.seo.description } else { Nz $p.tagline }
    $html = Head $lang $title $desc $prefix
    $html += (Nav $lang $prefix)
    
    $benefitsTitle = if($lang -eq 'he'){ 'יתרונות' } else { 'Benefits' }
    $directionsTitle = if($lang -eq 'he'){ 'הוראות שימוש' } else { 'Directions' }
    $activesTitle = if($lang -eq 'he'){ 'רכיבים פעילים עיקריים' } else { 'Key Actives' }
    $warningsTitle = if($lang -eq 'he'){ 'אזהרות' } else { 'Warnings' }
    
    $html += @"
    <main id="main" tabindex="-1">
      <article class="product">
        <header>
          <h1>$(Nz $p.name)</h1>
          <p class="subtitle">$(Nz $p.subtitle)</p>
          <p class="tagline-line">$(Nz $p.tagline)</p>
        </header>
        <figure class="product-hero">
          <img src="$(Nz $p.images.front)" alt="$(if(Nz $p.images.alt){$p.images.alt}else{Nz $p.name})"/>
        </figure>
        <section><h2>$benefitsTitle</h2><ul>
"@
    $benef = @()
    if ($mkt.$id -and $mkt.$id.benefits){ $benef = $mkt.$id.benefits }
    elseif ($p.benefits){ $benef = $p.benefits }
    foreach($b in $benef){ $html += "<li>$b</li>" }
    if ($benef.Count -eq 0){ $html += '<li>—</li>' }
    $html += @"
        </ul></section>
        <section><h2>$directionsTitle</h2><p>$(Nz $p.directions)</p></section>
        <section><h2>$activesTitle</h2><ul>
"@
    $ka = $p.key_actives
    if($ka){ foreach($a in $ka){ $html += "<li>$a</li>" } } else { $html += '<li>—</li>' }
    $html += @"
        </ul></section>
        <section><h2>INCI</h2><p class="mono">$(Nz $p.inci)</p></section>
        <section><h2>$warningsTitle</h2><p>$(Nz $p.warnings)</p></section>
        <footer class="product-footer"><span class="pill">$(Nz $p.volume)</span></footer>
      </article>
    </main>
"@ + (Footer)
    Set-Content -Encoding UTF8 -Path (Join-Path $dir "$id.html") -Value $html
  }
}

Write-Host "🏗️ Building static site..."
Write-Host "📁 Creating output directory: $OutDir"

BuildIndex 'en' $en $me "$OutDir/en/index.html"
BuildIndex 'he' $he $mh "$OutDir/he/index.html"
BuildProduct 'en' $en $me "$OutDir/en/product"
BuildProduct 'he' $he $mh "$OutDir/he/product"

Write-Host "✅ Build completed successfully!"
Write-Host "📊 Generated:"
Write-Host "   - 2 index pages (he/en)"
Write-Host "   - $((Get-ChildItem "$OutDir/*/product/*.html" -ErrorAction SilentlyContinue).Count) product pages"
Write-Host "📂 Output: $OutDir/"










