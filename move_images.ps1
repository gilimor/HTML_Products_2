# Move images to folders
Write-Host "Moving images..." -ForegroundColor Cyan

# Move specific images based on our analysis
$moves = @(
    @{file="2025-08-09 18.33.39.jpg"; folder="MIX"},
    @{file="2025-08-09 18.36.50.jpg"; folder="MIX"},
    @{file="2025-08-09 18.37.03.jpg"; folder="pai-neck"},
    @{file="2025-08-09 18.38.09.jpg"; folder="pai-neck"},
    @{file="2025-08-09 18.39.14.jpg"; folder="pai-neck"},
    @{file="2025-08-09 18.40.32.jpg"; folder="MIX"},
    @{file="2025-08-09 18.40.45.jpg"; folder="MIX"},
    @{file="2025-08-09 18.50.51.jpg"; folder="ko-pha-ngan-hydrate"},
    @{file="2025-08-09 18.55.11.jpg"; folder="MIX"},
    @{file="2025-08-09 18.57.19.jpg"; folder="MIX"},
    @{file="2025-08-09 19.00.25.jpg"; folder="ko-chang-acurenew"},
    @{file="2025-08-09 19.04.39.jpg"; folder="MIX"},
    @{file="2025-08-09 19.08.02.jpg"; folder="MIX"}
)

$moved = 0
$skipped = 0

foreach ($move in $moves) {
    $file = $move.file
    $folder = $move.folder
    
    if (Test-Path $file) {
        $targetPath = "images\$folder\$file"
        try {
            Move-Item $file $targetPath -ErrorAction Stop
            Write-Host "Moved $file to $folder" -ForegroundColor Green
            $moved++
        } catch {
            Write-Host "Failed to move $file : $($_.Exception.Message)" -ForegroundColor Red
            $skipped++
        }
    } else {
        Write-Host "File not found: $file" -ForegroundColor Yellow
        $skipped++
    }
}

Write-Host ""
Write-Host "Move complete!" -ForegroundColor Cyan
Write-Host "Moved: $moved files" -ForegroundColor Green
Write-Host "Skipped: $skipped files" -ForegroundColor Yellow


