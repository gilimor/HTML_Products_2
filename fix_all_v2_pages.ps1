# Fix CSS paths in all Version 2 pages
$v2Pages = @(
    "dist\he\v2\index.html",
    "dist\he\v2\product\bangkok-renew.html",
    "dist\he\v2\product\chang-mai-spf.html", 
    "dist\he\v2\product\chang-rai-foam.html",
    "dist\he\v2\product\khao-sok-relax.html",
    "dist\he\v2\product\ko-chang-acurenew.html",
    "dist\he\v2\product\ko-pha-ngan-hydrate.html",
    "dist\he\v2\product\ko-samui-skin-tight.html",
    "dist\he\v2\product\koh-phi-phi-clear.html",
    "dist\he\v2\product\krabi-fade.html",
    "dist\he\v2\product\pai-neck.html",
    "dist\he\v2\product\thai-glow-serum.html"
)

foreach ($page in $v2Pages) {
    if (Test-Path $page) {
        Write-Host "Fixing $page..."
        
        # Read the file
        $content = Get-Content $page -Encoding UTF8 -Raw
        
        # Fix CSS path from ../assets/ to ../../assets/
        $content = $content -replace 'href="../assets/style.css"', 'href="../../assets/style.css"'
        $content = $content -replace 'href="../assets/about-pages.css"', 'href="../../assets/about-pages.css"'
        
        # Fix image paths from ../../images/ to ../../../images/
        $content = $content -replace 'src="../../images/', 'src="../../../images/'
        
        # Write back
        Set-Content -Path $page -Value $content -Encoding UTF8 -NoNewline
    }
}

Write-Host "All Version 2 pages fixed!"










