param(
  [string]$ImagesRoot = '.',
  [string]$OutDir = 'ocr',
  [switch]$SkipOCR,
  [int]$MaxOCR = 25
)

$ErrorActionPreference = 'Stop'

function Has-Hebrew($s){ return [bool]($s -match "[\u0590-\u05FF]") }

$products = @(
  @{ id='bangkok-renew'; tokens=@('Bangkok Renew','Bangkok','Renew','Night Cream','Texture Refining') },
  @{ id='pai-neck'; tokens=@('Pai','Neck','Décolleté','Decollete','Neck & Décolleté') },
  @{ id='chang-mai-spf'; tokens=@('Chang Mai','SPF50','SPF 50','Tinted Shield') },
  @{ id='chang-rai-foam'; tokens=@('Chang Rai','Foam','Cleanser','Refreshing','Balancing') },
  @{ id='krabi-fade'; tokens=@('Krabi','Melanofade','Fade','Corrective') },
  @{ id='khao-sok-relax'; tokens=@('Khao Sok','Relax','Day Cool','Day Cream') },
  @{ id='ko-pha-ngan-hydrate'; tokens=@('Ko Pha Ngan','Hydrate','Radiance','Moisturizer') },
  @{ id='ko-chang-acurenew'; tokens=@('Ko Chang','AcuRenew','Acid Matrix','Serum') },
  @{ id='ko-samui-skin-tight'; tokens=@('Ko Samui','Skin Tight','Ultra Lift','Serum') },
  @{ id='thai-glow-serum'; tokens=@('Thai Glow','Revicode','C Hydra','Serum') },
  @{ id='koh-phi-phi-clear'; tokens=@('Koh Phi Phi','Clear','Gel Cleanser','Renewal') }
)

$backKeys = @('INGREDIENT','INGREDIENTS','INCI','WARNINGS','WARNING','CAUTION','DIRECTIONS','USAGE','HOW TO USE','VOLUME','ML','NET WT','LOT','EXP')

# Ensure OCR exists for each image
$imgs = Get-ChildItem -Path $ImagesRoot -Recurse -File -Include *.jpg,*.jpeg,*.png,*.tif,*.tiff,*.webp | Sort-Object FullName
if (!$imgs.Count) { Write-Host 'No images found.'; exit 0 }

New-Item -ItemType Directory -Force -Path $OutDir | Out-Null

$processed = 0
foreach($img in $imgs){
  $txt = Join-Path $OutDir ( [IO.Path]::GetFileNameWithoutExtension($img.Name) + '.txt' )
  if ($SkipOCR) { continue }
  if (Test-Path $txt) { continue }
  if ($processed -ge $MaxOCR) { Write-Host "Reached MaxOCR=$MaxOCR. Skipping remaining."; break }
  powershell -NoProfile -ExecutionPolicy Bypass -File (Join-Path $PSScriptRoot 'run_ocr.ps1') -Image $img.FullName -Lang 'heb+eng' -Psm 6 -Oem 1 -OutDir $OutDir | Out-Null
  $processed++
}

# Analyze OCR outputs
$rows = @()
foreach($img in $imgs){
  $txtPath = Join-Path $OutDir ( [IO.Path]::GetFileNameWithoutExtension($img.Name) + '.txt' )
  $text = (Get-Content -Raw -ErrorAction SilentlyContinue $txtPath)
  if (-not $text) { $text = '' }
  $tLower = $text.ToLowerInvariant()
  $hasHeb = Has-Hebrew $text
  $backHits = 0
  foreach($k in $backKeys){ if ($tLower -like "*$( $k.ToLowerInvariant() )*") { $backHits++ } }
  $matches = @()
  foreach($p in $products){
    $score = 0
    foreach($tok in $p.tokens){ if ($text -like "*$tok*" -or $tLower -like "*$( $tok.ToLowerInvariant() )*") { $score += 1 } }
    if ($score -gt 0){ $matches += [pscustomobject]@{ id=$p.id; score=$score } }
  }
  $sortedMatches = $matches | Sort-Object -Property score -Descending
  $matchIdsStr = ($sortedMatches | Select-Object -ExpandProperty id -First 3) -join ';'
  $top = $sortedMatches | Select-Object -First 1
  $topScoreVal = if ($top) { $top.score } else { 0 }
  $rows += [pscustomobject]@{
    file = $img.FullName
    name = $img.Name
    created = $img.CreationTime
    length = $img.Length
    hasHebrew = $hasHeb
    backScore = $backHits
    matchIds = $matchIdsStr
    topScore = $topScoreVal
  }
}

$reportPath = Join-Path $OutDir 'report.csv'
$rows | Export-Csv -NoTypeInformation -Encoding UTF8 $reportPath
Write-Host "Wrote OCR report -> $reportPath"

# Suggest mapping: for each product, choose front/back
$byId = @{}
foreach($p in $products){ $byId[$p.id] = @{} }

foreach($r in $rows){
  if ($r.matchIds){
    $ids = $r.matchIds -split ';'
    foreach($id in $ids){
      if (-not $byId.ContainsKey($id)) { continue }
      $list = $byId[$id].list
      if (-not $list){ $list = New-Object System.Collections.ArrayList; $byId[$id].list = $list }
      [void]$list.Add($r)
    }
  }
}

$suggest = @()
foreach($p in $products){
  $id = $p.id
  $list = $byId[$id].list
  if (!$list){
    $suggest += [pscustomobject]@{ id=$id; front=''; back=''; confidence='LOW'; notes='TODO: לא זוהו תמונות עם שם המוצר' }
    continue
  }
  $sorted = $list | Sort-Object -Property @{Expression='topScore';Descending=$true}, @{Expression='backScore';Descending=$false}
  $front = $sorted | Select-Object -First 1
  # Back: prefer same timestamp window (within 3 minutes) and high backScore
  $windowStart = $front.created.AddMinutes(-3)
  $windowEnd = $front.created.AddMinutes(3)
  $candidates = $list | Where-Object { $_.name -ne $front.name -and $_.created -ge $windowStart -and $_.created -le $windowEnd }
  if (!$candidates){ $candidates = $list | Where-Object { $_.name -ne $front.name } }
  $back = $candidates | Sort-Object -Property @{Expression='backScore';Descending=$true}, @{Expression='topScore';Descending=$true} | Select-Object -First 1
  $conf = if ($front -and $back -and $back.backScore -ge 1) { 'MEDIUM' } elseif ($front) { 'LOW' } else { 'LOW' }
  $suggest += [pscustomobject]@{
    id = $id
    front = if ($front) { $front.name } else { '' }
    back = if ($back) { $back.name } else { '' }
    confidence = $conf
    notes = if ($back -and $back.backScore -eq 0) { 'Back weak: missing INCI/labels keywords' } else { '' }
  }
}

$outCsv = 'data/image_mapping_suggestions.csv'
$suggest | Export-Csv -NoTypeInformation -Encoding UTF8 $outCsv
Write-Host "Wrote mapping suggestions -> $outCsv"
