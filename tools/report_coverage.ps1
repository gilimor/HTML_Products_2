param(
  [string]$HeJson = 'data/products_he.json',
  [string]$EnJson = 'data/products_en.json'
)
$ErrorActionPreference = 'Stop'

function Read-JsonArray([string]$path){
  if (!(Test-Path $path)) { throw "Missing file: $path" }
  $raw = Get-Content -Raw -Encoding UTF8 $path
  $data = $raw | ConvertFrom-Json
  return @($data)
}

function Is-Filled([object]$val){
  if ($null -eq $val) { return $false }
  $s = [string]$val
  if ([string]::IsNullOrWhiteSpace($s)) { return $false }
  if ($s -match '^(?i)\s*TODO\b') { return $false }
  return $true
}

$he = Read-JsonArray $HeJson
$en = Read-JsonArray $EnJson

$fields = @('directions','key_actives','inci','warnings','volume')
$rows = @()

foreach($item in $he){
  $id = $item.id
  $heObj = $item.he
  $filled = 0
  $total = $fields.Count
  $missing = @()
  foreach($f in $fields){
    if ($f -eq 'key_actives'){
      $ok = ($heObj.key_actives -is [System.Collections.IEnumerable]) -and ($heObj.key_actives.Count -gt 0) -and (-not ($heObj.key_actives[0] -match '^\s*TODO'))
    } else {
      $ok = Is-Filled $heObj.$f
    }
    if ($ok){ $filled++ } else { $missing += $f }
  }
  $pct = [math]::Round(($filled*100.0)/$total,0)
  $rows += [pscustomobject]@{
    id = $id
    he_filled = $filled
    he_total = $total
    he_percent = "$pct%"
    he_missing = ($missing -join ';')
  }
}

$outCsv = 'data/coverage_report.csv'
$rows | Export-Csv -NoTypeInformation -Encoding UTF8 $outCsv
Write-Host "Wrote -> $outCsv"

