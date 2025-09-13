# Fast image sorting - move all to MIX first for manual sorting
Write-Host "מיון מהיר - מעביר הכל ל-MIX למיון ידני" -ForegroundColor Cyan

$images = Get-ChildItem "DSC_*.JPG"
$moved = 0

foreach ($image in $images) {
    try {
        Move-Item $image.FullName "images\MIX\" -ErrorAction Stop
        $moved++
    } catch {
        # Skip if already exists
    }
}

Write-Host "הועברו $moved תמונות ל-MIX" -ForegroundColor Green
Write-Host "עכשיו כל התמונות ב-MIX - תוכל למיין ידנית" -ForegroundColor Yellow


