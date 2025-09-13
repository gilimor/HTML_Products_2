param(
  [Parameter(Mandatory=$true)][string]$Image,
  [string]$Lang = 'heb+eng',
  [string]$Psm = '6',
  [string]$Oem = '1',
  [string]$OutDir = 'ocr'
)

$ErrorActionPreference = 'Stop'

if (!(Test-Path $Image)) { throw "Image not found: $Image" }

$tessExe = 'C:\\Program Files\\Tesseract-OCR\\tesseract.exe'
if (!(Test-Path $tessExe)) { throw "Tesseract not found at $tessExe" }

$tessData = Join-Path $PSScriptRoot 'tessdata'
if (!(Test-Path $tessData)) { New-Item -ItemType Directory -Force -Path $tessData | Out-Null }

$hebData = Join-Path $tessData 'heb.traineddata'
if (!(Test-Path $hebData)) {
  Write-Host 'Downloading heb.traineddata ...'
  Invoke-WebRequest -UseBasicParsing -Uri 'https://github.com/tesseract-ocr/tessdata_fast/raw/main/heb.traineddata' -OutFile $hebData
}

if (!(Test-Path $OutDir)) { New-Item -ItemType Directory -Force -Path $OutDir | Out-Null }

$baseName = [IO.Path]::GetFileNameWithoutExtension($Image)
$outBase = Join-Path $OutDir $baseName

& $tessExe `
  $Image `
  $outBase `
  -l $Lang `
  --psm $Psm `
  --oem $Oem `
  --tessdata-dir $tessData

Write-Host "OCR complete -> $outBase.txt"

