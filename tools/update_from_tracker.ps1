param(
  [string]$Tracker = 'data/field_tracker.csv',
  [string]$HeJson = 'data/products_he.json',
  [string]$EnJson = 'data/products_en.json'
)
$ErrorActionPreference = 'Stop'

function Load-JsonArray($path){
  if (!(Test-Path $path)) { throw "Missing file: $path" }
  return @((Get-Content -Raw -Encoding UTF8 $path | ConvertFrom-Json))
}

function Save-JsonArray($obj, $path){
  $obj | ConvertTo-Json -Depth 10 | Set-Content -Encoding UTF8 $path
}

if (!(Test-Path $Tracker)) { throw "Missing tracker file: $Tracker" }
$rows = Import-Csv -Delimiter ',' -Encoding UTF8 $Tracker
$he = Load-JsonArray $HeJson
$en = Load-JsonArray $EnJson

foreach($row in $rows){
  $id = $row.id
  if (-not $id) { continue }
  $heItem = $he | Where-Object { $_.id -eq $id }
  $enItem = $en | Where-Object { $_.id -eq $id }
  if (-not $heItem) { continue }
  # Helper: assign if not TODO/empty
  function Apply-Val([object]$obj, [string]$prop, [string]$val){
    if ($null -ne $val -and $val.Trim() -ne '' -and -not ($val.Trim().ToUpper().StartsWith('TODO'))){
      $obj.$prop = $val
    }
  }
  Apply-Val $heItem.he 'directions' $row.directions
  Apply-Val $heItem.he 'warnings'   $row.warnings
  Apply-Val $heItem.he 'inci'       $row.inci
  if ($row.key_actives -and $row.key_actives.Trim() -ne '' -and -not ($row.key_actives.Trim().ToUpper().StartsWith('TODO'))){
    $heItem.he.key_actives = @()
    $heItem.he.key_actives += ($row.key_actives -split ';\s*')
  }
  Apply-Val $heItem.he 'volume'     $row.volume
  # For EN, update only volume (safe to mirror), other fields stay TODO unless explicitly provided in EN
  if ($enItem){
    Apply-Val $enItem.en 'volume' $row.volume
  }
}

Save-JsonArray $he $HeJson
Save-JsonArray $en $EnJson
Write-Host "Updated HE/EN JSONs from tracker where values provided."
