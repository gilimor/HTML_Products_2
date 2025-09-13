param(
  [string]$Out = 'data/inci_candidates_all.csv'
)
$ErrorActionPreference = 'Stop'

function Normalize([string]$s){
  $t = [regex]::Replace($s,'\p{Cf}','')
  return $t
}

function Extract-Inci([string]$text){
  $t = Normalize $text
  $m = [regex]::Match($t,'(?is)INGREDIENTS\s*:\s*(.+?)(?:\n\s*$|\n\s*(Directions|Warnings|Caution|NECK|CREAM|ULTRA|KO SAMUI|RADIANCE|MOISTURIZER))')
  if(-not $m.Success){ return '' }
  $seg = $m.Groups[1].Value
  # Strip Hebrew letters and non-ingredient artifacts
  $seg = ($seg -replace '[\u0590-\u05FF]','')
  # Collapse whitespace, normalize commas
  $seg = ($seg -replace '\s*,\s*', ', ')
  $seg = ($seg -replace '\s+', ' ').Trim(' ,')
  return $seg
}

$map = @{
 'LimorShaked-1-Creams.txt'='ko-pha-ngan-hydrate';
 'LimorShaked-1-Serums.txt'='ko-samui-skin-tight';
 'LimorShaked-2-Creams.txt'='pai-neck';
 'LimorShaked-3-Creams.txt'='krabi-fade';
 'LimorShaked-3-Serums.txt'='ko-chang-acurenew';
 'LimorShaked-4-Creams.txt'='chang-mai-spf';
 'LimorShaked-5-Creams.txt'='chang-mai-spf';
 'LimorShaked-6-Creams.txt'='koh-phi-phi-clear';
 'LimorShaked-7-Creams.txt'='bangkok-renew';
 'LimorShaked-Cleansers-1.txt'='chang-rai-foam';
 'LimorShaked-Cleansers-2.txt'='koh-phi-phi-clear';
}

$rows = @()
foreach($kv in $map.GetEnumerator()){
  $path = Join-Path 'ocr' $kv.Key
  if (!(Test-Path $path)) { continue }
  $raw = Get-Content -Raw -Encoding UTF8 $path
  $inci = Extract-Inci $raw
  if ($inci){
    $rows += [pscustomobject]@{ id=$kv.Value; source=$kv.Key; inci_candidate=$inci }
  }
}

if ($rows.Count){ $rows | Export-Csv -NoTypeInformation -Encoding UTF8 $Out; Write-Host "Wrote -> $Out" } else { Write-Host 'No INCI candidates found.' }

