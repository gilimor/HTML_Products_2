param(
  [string]$HeJson = 'data/products_he.json',
  [string]$EnJson = 'data/products_en.json',
  [string]$Candidates = 'data/inci_candidates_clean.csv',
  [string]$Tracker = 'data/field_tracker.csv'
)
$ErrorActionPreference = 'Stop'

function Load-Json([string]$path){ (Get-Content -Raw -Encoding UTF8 $path) | ConvertFrom-Json }
function Save-Json($obj,[string]$path){ $obj | ConvertTo-Json -Depth 10 | Set-Content -Encoding UTF8 $path }

if (!(Test-Path $Candidates)) { throw "Missing candidates file: $Candidates" }
$rows = Import-Csv -Encoding UTF8 $Candidates | Where-Object { $_.inci_clean -and $_.inci_clean.Trim() -ne '' }

$he = Load-Json $HeJson
$en = Load-Json $EnJson
$tracker = if (Test-Path $Tracker) { Import-Csv -Encoding UTF8 $Tracker } else { @() }

$applied = @()
foreach($r in $rows){
  $id = $r.id
  $inci = $r.inci_clean.Trim()
  if (-not $id -or -not $inci) { continue }
  ($he | Where-Object { $_.id -eq $id }).he.inci = $inci
  ($en | Where-Object { $_.id -eq $id }).en.inci = $inci
  if ($tracker.Count -gt 0){
    $trow = $tracker | Where-Object { $_.id -eq $id }
    if ($trow){ $trow.inci = $inci; if ($trow.status -eq 'TODO') { $trow.status = 'PARTIAL' }; $trow.notes = ($trow.notes + '; INCI from candidates (approved)').Trim('; ') }
  }
  $applied += $id
}

Save-Json $he $HeJson
Save-Json $en $EnJson
if ($tracker.Count -gt 0){ $tracker | Export-Csv -NoTypeInformation -Encoding UTF8 $Tracker }
Write-Host ('Applied INCI for: ' + (($applied | Sort-Object -Unique) -join ', '))

