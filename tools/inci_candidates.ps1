param(
  [string]$CreamsTxt = 'ocr/LimorShaked-1-Creams.txt',
  [string]$SerumsTxt = 'ocr/LimorShaked-1-Serums.txt'
)
$ErrorActionPreference = 'Stop'

function Extract-Inci($path, $id){
  if (!(Test-Path $path)) { return $null }
  $raw = Get-Content -Raw -Encoding UTF8 $path
  # Normalize: remove bidi/format chars and unify spaces
  $norm = [regex]::Replace($raw,'\p{Cf}','') -replace '\s+',' '
  $start = [regex]::Match($norm,'(?is)INGREDIENTS\s*:\s*(.+?)\s*(RADIANCE|MOISTURIZER|ULTRA|KO SAMUI|LIMOR|\d+\s*ML\s*/)')
  if ($start.Success) {
    $val = $start.Groups[1].Value.Trim()
    # Strip any stray Hebrew chars inside
    $val = ($val -replace '[\u0590-\u05FF]','').Trim()
    # Collapse multiple spaces/commas
    $val = ($val -replace '\s*,\s*', ', ').Trim(' ,')
    return [pscustomobject]@{ id=$id; inci_candidate=$val; source=[IO.Path]::GetFileName($path) }
  }
  return $null
}

$rows = @()
$c = Extract-Inci $CreamsTxt 'ko-pha-ngan-hydrate'
if ($c) { $rows += $c }
$s = Extract-Inci $SerumsTxt 'ko-samui-skin-tight'
if ($s) { $rows += $s }

if (-not $rows.Count) { Write-Host 'No INCI candidates found.'; exit 0 }
$out = 'data/inci_candidates.csv'
$rows | Export-Csv -NoTypeInformation -Encoding UTF8 $out
Write-Host "Wrote -> $out"

