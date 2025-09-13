param(
  [string]$HeJson = 'data/products_he.json',
  [string]$EnJson = 'data/products_en.json',
  [string]$Tracker = 'data/field_tracker.csv'
)
$ErrorActionPreference = 'Stop'

function Load-Json([string]$path){ (Get-Content -Raw -Encoding UTF8 $path) | ConvertFrom-Json }
function Save-Json($obj,[string]$path){ $obj | ConvertTo-Json -Depth 10 | Set-Content -Encoding UTF8 $path }
function Nz([string]$s){ if($null -eq $s){''} else {$s} }

function Normalize([string]$s){ [regex]::Replace($s,'\p{Cf}','') }

function Extract-INCI([string]$text){
  $t = Normalize $text
  # Locate the INGREDIENTS header (case-insensitive)
  $m = [regex]::Match($t,'(?is)INGREDIENTS\s*:\s*(.+?)\n\s*(Directions|Warnings|Caution|הוראות\s*שימוש|אזהרות|pant\.|Hagasha|Limor Shaked|\d+\s*ML\s*/|$)')
  if(-not $m.Success){ return '' }
  $seg = $m.Groups[1].Value
  # Remove Hebrew letters and obvious non-INCI tails (emails, phones, labels)
  $seg = ($seg -replace '[\u0590-\u05FF]',' ')
  $seg = ($seg -replace '(?i)[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+',' ')
  $seg = ($seg -replace '(?i)\b0\d{1,2}-?\d{6,8}\b',' ')
  $seg = ($seg -replace '(?i)\b(pant\.|Limor\s+Shaked|Hagasha)\b',' ')
  # Normalize separators and whitespace; preserve order
  $seg = ($seg -replace '\s*;\s*', ', ')
  $seg = ($seg -replace '\s*,\s*', ', ')
  $seg = ($seg -replace '\s+',' ')
  $seg = $seg.Trim(' ,.;:')
  # Clean duplicate commas
  while($seg -match ',\s*,'){ $seg = ($seg -replace ',\s*,', ', ') }
  return $seg
}

$map = @{
  'LimorShaked-1-Creams.txt'='ko-pha-ngan-hydrate';
  'LimorShaked-1-Serums.txt'='ko-samui-skin-tight';
  'LimorShaked-2-Creams.txt'='pai-neck';
  'LimorShaked-2-Serums.txt'='thai-glow-serum';
  'LimorShaked-3-Creams.txt'='krabi-fade';
  'LimorShaked-3-Serums.txt'='ko-chang-acurenew';
  'LimorShaked-4-Creams.txt'='chang-mai-spf';
  'LimorShaked-5-Creams.txt'='chang-mai-spf';
  'LimorShaked-6-Creams.txt'='koh-phi-phi-clear';
  'LimorShaked-7-Creams.txt'='bangkok-renew';
  'LimorShaked-Cleansers-1.txt'='chang-rai-foam';
  'LimorShaked-Cleansers-2.txt'='koh-phi-phi-clear';
}

$he = Load-Json $HeJson
$en = Load-Json $EnJson
$tracker = if (Test-Path $Tracker) { Import-Csv -Encoding UTF8 $Tracker } else { @() }

$applied = @()
$pending = @()
foreach($k in $map.Keys){
  $path = Join-Path 'ocr' $k
  if (!(Test-Path $path)) { continue }
  $raw = Get-Content -Raw -Encoding UTF8 $path
  $inci = Extract-INCI $raw
  $id = $map[$k]
  if ([string]::IsNullOrWhiteSpace($inci)){
    $pending += [pscustomobject]@{ id=$id; source=$k; reason='no-ingredients-found' }
    continue
  }
  # Heuristics for confidence: at least 6 commas, no obvious labels inside
  $commas = ([regex]::Matches($inci, ',')).Count
  $hasNoise = ($inci -match '(?i)Hagasha|Limor Shaked|pant\.|ML\s*/|FL\.?\s*OZ')
  if ($commas -ge 6 -and -not $hasNoise){
    ($he | Where-Object { $_.id -eq $id }).he.inci = $inci
    ($en | Where-Object { $_.id -eq $id }).en.inci = $inci
    if ($tracker.Count -gt 0){
      $trow = $tracker | Where-Object { $_.id -eq $id }
      if ($trow){ $trow.inci = $inci; if ($trow.status -eq 'TODO') { $trow.status = 'PARTIAL' }; $trow.notes = ($trow.notes + '; INCI auto-extracted from PDF').Trim('; ') }
    }
    $applied += [pscustomobject]@{ id=$id; source=$k; length=$inci.Length }
  } else {
    $pending += [pscustomobject]@{ id=$id; source=$k; reason="low-confidence(commas=$commas, hasNoise=$hasNoise)"; preview=$inci.Substring(0,[Math]::Min(220,$inci.Length)) }
  }
}

if ($applied.Count -gt 0){
  Save-Json $he $HeJson
  Save-Json $en $EnJson
  if ($tracker.Count -gt 0){ $tracker | Export-Csv -NoTypeInformation -Encoding UTF8 $Tracker }
  $applied | ConvertTo-Json -Compress | Set-Content -Encoding UTF8 data/inci_applied_log.json
  Write-Host ('Applied INCI for: ' + ($applied | ForEach-Object { $_.id } | Sort-Object -Unique -Join ', '))
}
if ($pending.Count -gt 0){ $pending | Export-Csv -NoTypeInformation -Encoding UTF8 data/inci_pending_review.csv; Write-Host ('Pending review for ' + $pending.Count + ' item(s).') }

