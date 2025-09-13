param(
  [string]$In = 'data/inci_candidates_all.csv',
  [string]$Out = 'data/inci_candidates_clean.csv',
  [switch]$UpdateTracker
)
$ErrorActionPreference = 'Stop'

if (!(Test-Path $In)) { throw "Missing INCI candidates file: $In" }
$rows = Import-Csv -Encoding UTF8 $In

function Clean-Inci([string]$s){
  if (-not $s) { return '' }
  $t = $s
  # Remove emails, phones, repeated quotes, and obvious non-INCI tails
  $t = $t -replace '(?i)[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+',''
  $t = $t -replace '(?i)\b\d{2,4}\s*ML\b.*',''
  $t = $t -replace '(?i)\bFL\.?\s*OZ\b.*',''
  $t = $t -replace '(?i)\bSPF\b.*',''
  $t = $t -replace '""','"'
  # Split on commas, filter tokens to plausible INCI parts
  $parts = @()
  foreach($raw in ($t -split ',')){
    $p = $raw.Trim()
    if ($p -eq '') { continue }
    if ($p -match '@') { continue }
    if ($p -match 'Hagasha|050-') { continue }
    if ($p -match 'pant\.|Revicode|Broad|Defense|Finish|Reactive|UVA|UVB') { continue }
    if ($p -match '[:;]$') { $p = $p.TrimEnd(':',';') }
    # Allow common INCI characters
    if ($p -match "^[A-Za-z0-9 \./%()'\-]+$"){
      $parts += $p
    }
  }
  # Collapse duplicates while preserving order
  $seen = @{}
  $out = @()
  foreach($p in $parts){ if (-not $seen.ContainsKey($p)) { $seen[$p] = $true; $out += $p } }
  return ($out -join ', ')
}

$clean = foreach($r in $rows){
  $c = Clean-Inci $r.inci_candidate
  [pscustomobject]@{ id=$r.id; source=$r.source; inci_clean=$c }
}

$clean | Export-Csv -NoTypeInformation -Encoding UTF8 $Out
Write-Host "Wrote -> $Out"

if ($UpdateTracker){
  if (!(Test-Path 'data/field_tracker.csv')){ throw 'Missing data/field_tracker.csv' }
  $tracker = Import-Csv -Encoding UTF8 'data/field_tracker.csv'
  foreach($c in $clean){
    if ($c.inci_clean){
      $row = $tracker | Where-Object { $_.id -eq $c.id }
      if ($row){ $row.inci = 'TODO VERIFY: ' + $c.inci_clean; if ($row.status -eq 'TODO'){ $row.status = 'PARTIAL' } ; $row.notes = ($row.notes + '; INCI candidate from PDFs').Trim('; ') }
    }
  }
  $tracker | Export-Csv -NoTypeInformation -Encoding UTF8 'data/field_tracker.csv'
  Write-Host 'Tracker updated with INCI candidates.'
}
