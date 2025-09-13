param(
  [string]$HeJson = 'data/products_he.json',
  [string]$EnJson = 'data/products_en.json',
  [string]$Tracker = 'data/field_tracker.csv',
  [string]$PdfAll = 'data/pdf_extracted_all.csv'
)
$ErrorActionPreference = 'Stop'

function Load-JsonArray([string]$path){
  if (!(Test-Path $path)) { throw "Missing file: $path" }
  return @((Get-Content -Raw -Encoding UTF8 $path | ConvertFrom-Json))
}
function Save-JsonArray($obj, [string]$path){
  $obj | ConvertTo-Json -Depth 20 | Set-Content -Encoding UTF8 $path
}
function Usable([string]$s){ if([string]::IsNullOrWhiteSpace($s)){return $false}; $t=$s.Trim(); if($t -match '^(?i)\s*TODO'){return $false}; return $true }
function CleanInci([string]$s){
  if(-not $s){return $s}
  $t=$s
  $t=[regex]::Replace($t,'\p{Cf}','')
  $t=$t -replace '""\s*""',' '
  $t=$t -replace '(?i)[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+',' '
  $t=$t -replace '(?i)\b0\d{1,2}-?\d{6,8}\b',' '
  $t=$t -replace '(?i)\b(ML\s*/\s*|FL\.?\s*OZ|SPF\s*\d+|Hagasha\.|Limor\s+Shaked|pant\.)\b',' '
  $t=$t -replace '\s*;\s*', ', '
  $t=$t -replace '\s*,\s*', ', '
  $t=$t -replace '\s+',' '
  $t=$t.Trim(' ,.;:')
  while($t -match ',\s*,'){ $t=$t -replace ',\s*,',', ' }
  return $t
}

$he = Load-JsonArray $HeJson
$en = Load-JsonArray $EnJson

$trackerById = @{}
if (Test-Path $Tracker){
  (Import-Csv -Encoding UTF8 $Tracker) | ForEach-Object { $trackerById[$_.id] = $_ }
}

$pdfById = @{}
if (Test-Path $PdfAll){
  (Import-Csv -Encoding UTF8 $PdfAll) | ForEach-Object { $pdfById[$_.id] = $_ }
}

foreach($item in $he){
  $id = $item.id
  $h = $item.he
  if (-not $h) { continue }
  $t = $trackerById[$id]
  $p = $pdfById[$id]

  # Directions / Warnings / Volume from tracker first, then pdf
  if (-not (Usable($h.directions))) {
    if ($t -and (Usable($t.directions))) { $h.directions = $t.directions }
    elseif ($p -and (Usable($p.directions))) { $h.directions = $p.directions }
  }
  if (-not (Usable($h.warnings))) {
    if ($t -and (Usable($t.warnings))) { $h.warnings = $t.warnings }
    elseif ($p -and (Usable($p.warnings))) { $h.warnings = $p.warnings }
  }
  if (-not (Usable($h.volume))) {
    if ($t -and (Usable($t.volume))) { $h.volume = $t.volume }
    elseif ($p -and (Usable($p.volume))) { $h.volume = $p.volume }
  }

  # Key actives: prefer tracker; else copy EN key_actives (Latin) if printed
  $needsKA = (-not $h.key_actives) -or ($h.key_actives.Count -eq 0) -or ($h.key_actives[0] -match '^(?i)\s*TODO')
  if ($needsKA) {
    if ($t -and $t.key_actives -and -not ($t.key_actives -match '^(?i)\s*TODO')){
      $h.key_actives = @(); $h.key_actives += ($t.key_actives -split ';\s*')
    } else {
      $enItem = $en | Where-Object { $_.id -eq $id }
      if ($enItem -and $enItem.en.key_actives -and $enItem.en.key_actives.Count -gt 0){
        $h.key_actives = @(); $h.key_actives += $enItem.en.key_actives
      }
    }
  }

  # INCI: prefer tracker; else cleaned from pdf
  if (-not (Usable($h.inci))) {
    if ($t -and (Usable($t.inci))) { $h.inci = CleanInci $t.inci }
    elseif ($p -and (Usable($p.inci))) { $h.inci = CleanInci $p.inci }
  }
}

# Mirror safe fields to EN when missing: volume + INCI if empty
foreach($e in $en){
  $id = $e.id
  $h = ($he | Where-Object { $_.id -eq $id }).he
  if ($h){
    if (Usable($h.volume) -and -not (Usable($e.en.volume))) { $e.en.volume = $h.volume }
    if (Usable($h.inci) -and -not (Usable($e.en.inci))) { $e.en.inci = $h.inci }
  }
}

Save-JsonArray $he $HeJson
Save-JsonArray $en $EnJson
Write-Host 'Products updated from tracker/pdf sources.'

