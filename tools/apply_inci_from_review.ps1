param(
  [string]$Review = 'data/inci_review.csv',
  [string]$HeJson = 'data/products_he.json',
  [string]$EnJson = 'data/products_en.json',
  [string]$Tracker = 'data/field_tracker.csv'
)
$ErrorActionPreference = 'Stop'

if (!(Test-Path $Review)) { throw "Missing review file: $Review" }
if (!(Test-Path $HeJson)) { throw "Missing HE JSON: $HeJson" }
if (!(Test-Path $EnJson)) { throw "Missing EN JSON: $EnJson" }

$rows = Import-Csv -Encoding UTF8 $Review
$he = (Get-Content -Raw -Encoding UTF8 $HeJson | ConvertFrom-Json)
$en = (Get-Content -Raw -Encoding UTF8 $EnJson | ConvertFrom-Json)
$tracker = if (Test-Path $Tracker) { Import-Csv -Encoding UTF8 $Tracker } else { @() }

function Set-Inci($arr, $id, $value){
  $it = $arr | Where-Object { $_.id -eq $id }
  if ($it) { $it.he.inci = $value }
}
function Set-InciEN($arr, $id, $value){
  $it = $arr | Where-Object { $_.id -eq $id }
  if ($it) { $it.en.inci = $value }
}

$applied = 0
foreach($r in $rows){
  $id = $r.id
  $val = $r.verified
  if ([string]::IsNullOrWhiteSpace($id)) { continue }
  if ([string]::IsNullOrWhiteSpace($val)) { continue }
  # Apply verbatim to HE/EN JSONs
  Set-Inci $he $id $val
  Set-InciEN $en $id $val
  # Update tracker if present
  if ($tracker.Count -gt 0){
    $trow = $tracker | Where-Object { $_.id -eq $id }
    if ($trow){
      $trow.inci = $val
      if (-not $trow.status -or $trow.status -eq 'TODO') { $trow.status = 'PARTIAL' }
      $trow.notes = ($trow.notes + '; INCI verified from PDFs').Trim('; ')
    }
  }
  $applied++
}

if ($applied -eq 0) { Write-Host 'No verified INCI rows found to apply.'; exit 0 }

$he | ConvertTo-Json -Depth 10 | Set-Content -Encoding UTF8 $HeJson
$en | ConvertTo-Json -Depth 10 | Set-Content -Encoding UTF8 $EnJson
if ($tracker.Count -gt 0){ $tracker | Export-Csv -NoTypeInformation -Encoding UTF8 $Tracker }
Write-Host "Applied $applied verified INCI rows."

