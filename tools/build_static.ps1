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
      <div class="brand"><a href="${prefix}index.html">Limor Shaked</a><span class="tagline">Innovative Skincare — Timeless Beauty</span></div>
      <nav class="site-nav" aria-label="Primary">
        <a href="${prefix}index.html">Catalog</a>
        <a href="${prefix}about.html">About</a>
        <a href="${prefix}professional.html">Professional</a>
        <a href="${prefix}faq.html">FAQ</a>
        <a href="${prefix}marketing.html">Marketing</a>
        <a class="lang-switch" href="${prefix}../en/index.html" hreflang="en">EN</a>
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
        <a class="lang-switch" href="${prefix}../he/index.html" hreflang="he">HE</a>
      </nav>
    </header>
"@
  }
}

function Footer(){ @"
    <footer class="site-footer" role="contentinfo"><small>© Limor Shaked — Innovative Skincare</small></footer>
  </body>
</html>
"@ }

function BuildIndex($lang, $items, $mkt, $outPath){
  $title = 'Product Catalog - Limor Shaked'
  $desc  = 'Bilingual catalog with real back-label texts.'
  # dist/{he|en}/index.html -> assets are in dist/assets
  $prefix = '../'
  $html = Head $lang $title $desc $prefix
  $html += (Nav $lang $prefix)
  $html += @"
    <main id="main" tabindex="-1">
      <section class="hero">
        <h1>Innovative Skincare for Real Life</h1>
        <p>Professional-minded routines with a calm, clinical tone.</p>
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
        <section><h2>Benefits</h2><ul>
"@
    $benef = @()
    if ($mkt.$id -and $mkt.$id.benefits){ $benef = $mkt.$id.benefits }
    elseif ($p.benefits){ $benef = $p.benefits }
    foreach($b in $benef){ $html += "<li>$b</li>" }
    if ($benef.Count -eq 0){ $html += '<li>—</li>' }
    $html += @"
        </ul></section>
        <section><h2>Directions</h2><p>$(Nz $p.directions)</p></section>
        <section><h2>Key Actives</h2><ul>
"@
    $ka = $p.key_actives
    if($ka){ foreach($a in $ka){ $html += "<li>$a</li>" } } else { $html += '<li>—</li>' }
    $html += @"
        </ul></section>
        <section><h2>INCI</h2><p class="mono">$([string]::Format("{0}", $(if($lang -eq 'he'){ Nz (($en | Where-Object { param(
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
      <div class="brand"><a href="${prefix}index.html">Limor Shaked</a><span class="tagline">Innovative Skincare — Timeless Beauty</span></div>
      <nav class="site-nav" aria-label="Primary">
        <a href="${prefix}index.html">Catalog</a>
        <a href="${prefix}about.html">About</a>
        <a href="${prefix}professional.html">Professional</a>
        <a href="${prefix}faq.html">FAQ</a>
        <a href="${prefix}marketing.html">Marketing</a>
        <a class="lang-switch" href="${prefix}../en/index.html" hreflang="en">EN</a>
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
        <a class="lang-switch" href="${prefix}../he/index.html" hreflang="he">HE</a>
      </nav>
    </header>
"@
  }
}

function Footer(){ @"
    <footer class="site-footer" role="contentinfo"><small>© Limor Shaked — Innovative Skincare</small></footer>
  </body>
</html>
"@ }

function BuildIndex($lang, $items, $mkt, $outPath){
  $title = 'Product Catalog - Limor Shaked'
  $desc  = 'Bilingual catalog with real back-label texts.'
  # dist/{he|en}/index.html -> assets are in dist/assets
  $prefix = '../'
  $html = Head $lang $title $desc $prefix
  $html += (Nav $lang $prefix)
  $html += @"
    <main id="main" tabindex="-1">
      <section class="hero">
        <h1>Innovative Skincare for Real Life</h1>
        <p>Professional-minded routines with a calm, clinical tone.</p>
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
        <section><h2>Benefits</h2><ul>
"@
    $benef = @()
    if ($mkt.$id -and $mkt.$id.benefits){ $benef = $mkt.$id.benefits }
    elseif ($p.benefits){ $benef = $p.benefits }
    foreach($b in $benef){ $html += "<li>$b</li>" }
    if ($benef.Count -eq 0){ $html += '<li>—</li>' }
    $html += @"
        </ul></section>
        <section><h2>Directions</h2><p>$(Nz $p.directions)</p></section>
        <section><h2>Key Actives</h2><ul>
"@
    $ka = $p.key_actives
    if($ka){ foreach($a in $ka){ $html += "<li>$a</li>" } } else { $html += '<li>—</li>' }
    $html += @"
        </ul></section>
        <section><h2>INCI</h2><p class="mono">$(Nz $p.inci)</p></section>
        <section><h2>Warnings</h2><p>$(Nz $p.warnings)</p></section>
        <footer class="product-footer"><span class="pill">$(Nz $p.volume)</span></footer>
      </article>
    </main>
"@ + (Footer)
    Set-Content -Encoding UTF8 -Path (Join-Path $dir "$id.html") -Value $html
  }
}

BuildIndex 'en' $en $me "dist/en/index.html"
BuildIndex 'he' $he $mh "dist/he/index.html"
BuildProduct 'en' $en $me "dist/en/product"
BuildProduct 'he' $he $mh "dist/he/product"
.id -eq $id }).en.inci) } else { Nz $p.inci } )))</p></section>
        <section><h2>Warnings</h2><p>$(Nz $p.warnings)</p></section>
        <footer class="product-footer"><span class="pill">$(Nz $p.volume)</span></footer>
      </article>
    </main>
"@ + (Footer)
    Set-Content -Encoding UTF8 -Path (Join-Path $dir "$id.html") -Value $html
  }
}

BuildIndex 'en' $en $me "dist/en/index.html"
BuildIndex 'he' $he $mh "dist/he/index.html"
BuildProduct 'en' $en $me "dist/en/product"
BuildProduct 'he' $he $mh "dist/he/product"

