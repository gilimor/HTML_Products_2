param(
  [string]$CreamsTxt = 'ocr/LimorShaked-1-Creams.txt',
  [string]$SerumsTxt = 'ocr/LimorShaked-1-Serums.txt'
)
$ErrorActionPreference = 'Stop'

if (!(Test-Path $CreamsTxt) -and !(Test-Path $SerumsTxt)) { throw 'No extracted PDF text files found under ocr/' }

$products = @(
  @{ id='bangkok-renew'; tokens=@('BANGKOK RENEW','Bangkok Renew','Bangkok') },
  @{ id='khao-sok-relax'; tokens=@('KHAO SOK','Khao Sok') },
  @{ id='krabi-fade'; tokens=@('KRABI FADE','Krabi Fade','Krabi') },
  @{ id='chang-mai-spf'; tokens=@('CHANG MAI','Chang Mai','SPF') },
  @{ id='koh-phi-phi-clear'; tokens=@('KOH PHI PHI','Koh Phi Phi','PHI PHI') },
  @{ id='pai-neck'; tokens=@(' PAI ',' Pai ') },
  @{ id='ko-pha-ngan-hydrate'; tokens=@('KO PHA NGAN','Ko Pha Ngan','PHA NGAN') },
  @{ id='ko-samui-skin-tight'; tokens=@('KO SAMUI SKIN TIGHT','Ko Samui Skin Tight','KO SAMUI') },
  @{ id='ko-chang-acurenew'; tokens=@('KO CHANG','Ko Chang','ACURENEW') },
  @{ id='thai-glow-serum'; tokens=@('THAI GLOW','Thai Glow','GLOW') }
)

function Parse-File($path){
  if (!(Test-Path $path)) { return @() }
  $raw = Get-Content -Raw -Encoding UTF8 $path
  # Normalize: strip Unicode format controls (bidi marks), unify colons
  $raw = [regex]::Replace($raw,'\p{Cf}','')
  $raw = $raw -replace '[：﹕·ⵈ꞉︰։፡⁚⁝՟․]',':'
  $lines = $raw -split "\r?\n"
  $blocks = @()
  for ($i=0; $i -lt $lines.Length; $i++){
    if ($lines[$i] -match 'הוראות\s*שימוש'){
      # Capture up to 30 lines or until next header marker
      $buf = @()
      for ($j=$i; $j -lt [Math]::Min($i+30, $lines.Length); $j++){
        $ln = $lines[$j]
        $buf += $ln
        if ($j -gt $i -and ($ln -match '^(הוראות\s*שימוש|אזהרות|INGREDIENTS\s*:|INCI\s*:)' -or $ln.Trim() -eq '')){ }
      }
      $text = ($buf -join "\n")
      # Match product id by English tokens in the same neighborhood
      $idMatch = ''
      foreach($p in $products){
        foreach($tok in $p.tokens){ if ($text -match [Regex]::Escape($tok)) { $idMatch = $p.id; break } }
        if ($idMatch){ break }
      }
      if (-not $idMatch) { continue }
      # Extract directions: take header line remainder + next few lines until blank/next header
      $dir = ''
      $dirBuf = @()
      for ($k=$i; $k -lt [Math]::Min($i+20, $lines.Length); $k++){
        $l = $lines[$k]
        if ($k -eq $i){ if ($l -match '^.*?:\s*(.*)$'){ $rem=$Matches[1]; if ($rem){ $dirBuf += $rem.Trim() } }; continue }
        if ($l -match '^(הוראות\s*שימוש|אזהרות|INGREDIENTS\s*:|INCI\s*:)' -or $l.Trim() -eq ''){ break }
        $dirBuf += $l.Trim()
      }
      $dir = ($dirBuf -join ' ')
      # Extract warnings near this block
      $warn = ''
      for ($k=$i; $k -lt [Math]::Min($i+60, $lines.Length); $k++){
        $l = $lines[$k]
        if ($l -match '^\s*אזהרות\s*[:]\s*(.*)$'){ $warn = ($Matches[1] + ' ' + ($lines[$k+1..[Math]::Min($k+4,$lines.Length-1)] -join ' ')); break }
      }
      # Extract volume from nearby lines
      $vol = ''
      for ($k=[Math]::Max($i-10,0); $k -lt [Math]::Min($i+80,$lines.Length); $k++){
        if ($lines[$k] -match '(?i)\b(\d{2,4})\s*ML\s*/\s*([0-9\.]+)\s*FL\.OZ\b'){ $vol = $Matches[0]; break }
      }
      $blocks += [pscustomobject]@{ id=$idMatch; directions=$dir; warnings=$warn; volume=$vol; src=$path; line=$i+1 }
      # Skip ahead to avoid duplicate captures on the same product section
      $i += 10
    }
  }
  return $blocks
}

$rows = @()
$rows += Parse-File $CreamsTxt
$rows += Parse-File $SerumsTxt

if ($rows.Count -eq 0){ Write-Host 'No blocks found.'; exit 0 }

$out = 'data/pdf_blocks.csv'
$rows | Sort-Object id, line | Export-Csv -NoTypeInformation -Encoding UTF8 $out
Write-Host "Wrote -> $out"
