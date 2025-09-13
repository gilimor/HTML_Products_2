# Ultra fast auto-sorting
$folders = @{
    "1" = "bangkok-renew"
    "2" = "pai-neck" 
    "3" = "chang-mai-spf"
    "4" = "chang-rai-foam"
    "5" = "krabi-fade"
    "6" = "khao-sok-relax"
    "7" = "ko-pha-ngan-hydrate"
    "8" = "ko-chang-acurenew"
    "9" = "ko-samui-skin-tight"
    "10" = "thai-glow-serum"
    "11" = "koh-phi-phi-clear"
}

$moved = 0
$images = Get-ChildItem "images\MIX\*.jpg" | Select-Object -First 50

foreach ($image in $images) {
    $name = $image.Name
    
    # Quick pattern matching
    if ($name -match "krabi|fade" -or $name -match "pink.*strip") {
        try { Move-Item $image.FullName "images\krabi-fade\" -Force; $moved++; Write-Host "✓ KRABI: $name" } catch {}
    }
    elseif ($name -match "pai|neck" -or $name -match "purple.*strip") {
        try { Move-Item $image.FullName "images\pai-neck\" -Force; $moved++; Write-Host "✓ PAI: $name" } catch {}
    }
    elseif ($name -match "chang.*mai|spf" -or $name -match "dark.*purple") {
        try { Move-Item $image.FullName "images\chang-mai-spf\" -Force; $moved++; Write-Host "✓ CHANG MAI: $name" } catch {}
    }
    elseif ($name -match "chang.*rai|foam" -or $name -match "blue.*strip") {
        try { Move-Item $image.FullName "images\chang-rai-foam\" -Force; $moved++; Write-Host "✓ CHANG RAI: $name" } catch {}
    }
    elseif ($name -match "bangkok|renew" -or $name -match "green.*dark") {
        try { Move-Item $image.FullName "images\bangkok-renew\" -Force; $moved++; Write-Host "✓ BANGKOK: $name" } catch {}
    }
    elseif ($name -match "ko.*pha.*ngan|hydrate" -or $name -match "pink.*pastel") {
        try { Move-Item $image.FullName "images\ko-pha-ngan-hydrate\" -Force; $moved++; Write-Host "✓ KO PHA NGAN: $name" } catch {}
    }
    elseif ($name -match "ko.*chang|acurenew" -or $name -match "green.*mint") {
        try { Move-Item $image.FullName "images\ko-chang-acurenew\" -Force; $moved++; Write-Host "✓ KO CHANG: $name" } catch {}
    }
    elseif ($name -match "ko.*samui|skin.*tight") {
        try { Move-Item $image.FullName "images\ko-samui-skin-tight\" -Force; $moved++; Write-Host "✓ KO SAMUI: $name" } catch {}
    }
    elseif ($name -match "thai.*glow|serum") {
        try { Move-Item $image.FullName "images\thai-glow-serum\" -Force; $moved++; Write-Host "✓ THAI GLOW: $name" } catch {}
    }
    elseif ($name -match "koh.*phi.*phi|clear" -or $name -match "purple.*light") {
        try { Move-Item $image.FullName "images\koh-phi-phi-clear\" -Force; $moved++; Write-Host "✓ KOH PHI PHI: $name" } catch {}
    }
    elseif ($name -match "khao.*sok|relax") {
        try { Move-Item $image.FullName "images\khao-sok-relax\" -Force; $moved++; Write-Host "✓ KHAO SOK: $name" } catch {}
    }
}

Write-Host "Auto-moved: $moved images" -ForegroundColor Green


