param(
  [string]$CreamsPdf = 'LimorShaked-1-Creams.pdf',
  [string]$SerumsPdf = 'LimorShaked-1-Serums.pdf'
)
$ErrorActionPreference='Stop'

function Ensure-PdfText($pdfPath){
  $txtOut = Join-Path 'ocr' ((Split-Path $pdfPath ) + '.txt')
  if (Test-Path $txtOut) { return $txtOut }
  $pdftotext = Resolve-Path .\tools\poppler\poppler-25.07.0\Library\bin\pdftotext.exe
  & $pdftotext -layout -enc UTF-8 $pdfPath $txtOut | Out-Null
  return $txtOut
}

function Get-TextBlocks($text){
  # Split by candidate product headings (EN uppercase words found in PDFs)
  $markers = @(
    @{ id='ko-pha-ngan-hydrate';  pat='KO\s+PHA\s+NGAN|Ko\s+Pha\s+Ngan' },
    @{ id='khao-sok-relax';       pat='KHAO\s+SOK|Khao\s+Sok' },
    @{ id='bangkok-renew';        pat='BANGKOK\s+RENEW|Bangkok\s+Renew' },
    @{ id='chang-mai-spf';        pat='CHANG\s+MAI|Chang\s+Mai' },
    @{ id='chang-rai-foam';       pat='CHANG\s+RAI|Chang\s+Rai' },
    @{ id='krabi-fade';           pat='KRABI\s+FADE|Krabi\s+Fade' },
    @{ id='ko-samui-skin-tight';  pat='KO\s+SAMUI\s+SKIN\s+TIGHT|Ko\s+Samui\s+Skin\s+Tight' },
    @{ id='ko-chang-acurenew';    pat='KO\s+CHANG|Ko\s+Chang' },
    @{ id='thai-glow-serum';      pat='THAI\s+GLOW|Thai\s+Glow' },
    @{ id='koh-phi-phi-clear';    pat='KOH\s+PHI\s+PHI|Koh\s+Phi\s+Phi' },
    @{ id='pai-neck';             pat='\bPAI\b|\bPai\b' }
  )
  $lines = $text -split "\r?\n"
  $indexes = @()
  for ($i=0; $i -lt $lines.Length; $i++){
    foreach($m in $markers){ if ($lines[$i] -match $m.pat) { $indexes += [pscustomobject]@{ idx=$i; id=$m.id } } }
  }
  $indexes = $indexes | Sort-Object idx
  $blocks = @()
  for ($j=0; $j -lt $indexes.Count; $j++){
    $start = $indexes[$j].idx
    $end = if ($j -lt $indexes.Count-1) { $indexes[$j+1].idx - 1 } else { $lines.Length - 1 }
    $id = $indexes[$j].id
    $blocks += [pscustomobject]@{ id=$id; text=($lines[$start..$end] -join "`n") }
  }
  return $blocks
}

function Extract-Fields($id, $block){
  $obj = [ordered]@{ id=$id; directions=''; key_actives=''; inci=''; warnings=''; volume='' }
  $t = $block
  # Directions (Heb: ×”×•×¨××•×ª ×©×™×ž×•×© / Eng: Directions)
  if ($t -match '×”×•×¨××•×ª\s*×©×™×ž×•×©[: ]?(.*)'){ $obj.directions = ($Matches[1].Trim()) }
  elseif ($t -match '(?i)Directions[: ]?(.*)'){ $obj.directions = ($Matches[1].Trim()) }
  # Warnings (Heb: ××–×”×¨×•×ª / Eng: Warnings/Caution)
  if ($t -match '××–×”×¨×•×ª[: ]?(.*)'){ $obj.warnings = ($Matches[1].Trim()) }
  elseif ($t -match '(?i)Warnings?[: ]?(.*)'){ $obj.warnings = ($Matches[1].Trim()) }
  elseif ($t -match '(?i)Caution[: ]?(.*)'){ $obj.warnings = ($Matches[1].Trim()) }
  # INCI / Ingredients (as printed) – capture multiline until a blank or non-ingredienty line
  $lines = $t -split "\r?\n"
  for ($i=0; $i -lt $lines.Length; $i++){
    if ($lines[$i] -match '(?i)^(INGREDIENTS?|INCI)\s*:\s*(.*)$'){
      $inciParts = @()
      $first = $Matches[2]
      if ($first){ $inciParts += $first.Trim() }
      for ($j=$i+1; $j -lt $lines.Length; $j++){
        $ln = $lines[$j].Trim()
        if ($ln -eq '') { break }
        if ($ln -match '^[A-Za-z0-9 ,;:\-/\(\)]+$'){ $inciParts += $ln } else { break }
      }
      $obj.inci = ($inciParts -join ' ')
      break
    }
  }
  # Volume (ml / g / fl.oz) – English detection only to avoid charset issues
  if ($t -match '(?i)\b(\d{2,4})\s*(ml|mL|ML|g|fl\.?\s*oz\.? )\b'){ $obj.volume = ($Matches[0].Trim()) }
  # Key actives: pick obvious callouts near headers (simple heuristic; only if printed)
  $activeLines = @()
  ($t -split "\r?\n") | ForEach-Object {
    $line = $_.Trim()
    if ($line -match 'Ceramide|Peptide|Retinol|Niacinamide|Hyalur|Vitamin|C\s*Hydra|AcuRenew|Melanofade|Tint|SPF|Matrix' -and $line.Length -lt 120){ $activeLines += $line }
  }
  if ($activeLines.Count){ $obj.key_actives = ($activeLines | Select-Object -Unique) -join '; ' }
  return [pscustomobject]$obj
}

New-Item -ItemType Directory -Force -Path ocr | Out-Null
$creamTxt = Ensure-PdfText $CreamsPdf
$serumTxt = Ensure-PdfText $SerumsPdf
$allText = (Get-Content -Raw $creamTxt) + "`n" + (Get-Content -Raw $serumTxt)
$blocks = Get-TextBlocks -text $allText

$rows = @()
foreach($b in $blocks){
  $rows += Extract-Fields -id $b.id -block $b.text
}

$outCsv = 'data/pdf_extracted_fields.csv'
$rows | Sort-Object id -Unique | Export-Csv -NoTypeInformation -Encoding UTF8 $outCsv
Write-Host "Wrote -> $outCsv"
