# List all JPG images with details
Get-ChildItem "*.jpg" | Sort-Object LastWriteTime | ForEach-Object {
    Write-Output "$($_.Name) | $([math]::Round($_.Length / 1MB, 2)) MB | $($_.LastWriteTime.ToString('yyyy-MM-dd HH:mm'))"
}


