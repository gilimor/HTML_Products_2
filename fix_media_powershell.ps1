# תיקון מדיה עם PowerShell - DEBUG LIVE
Write-Host "🚀 תיקון מדיה עם PowerShell - DEBUG LIVE" -ForegroundColor Green
Write-Host "=" * 60 -ForegroundColor Yellow

# בדיקת מסד נתונים
$dbPath = "dist\blog\posts.db"
Write-Host "🔍 בודק מסד נתונים: $dbPath" -ForegroundColor Cyan

if (-not (Test-Path $dbPath)) {
    Write-Host "❌ מסד נתונים לא נמצא: $dbPath" -ForegroundColor Red
    exit
}

Write-Host "✅ מסד נתונים נמצא" -ForegroundColor Green

# חיבור למסד נתונים
try {
    $connectionString = "Data Source=$dbPath"
    $connection = New-Object System.Data.SQLite.SQLiteConnection($connectionString)
    $connection.Open()
    Write-Host "✅ חיבור למסד נתונים הצליח" -ForegroundColor Green
    
    # ספירה כללית
    Write-Host "📊 סופר פוסטים..." -ForegroundColor Cyan
    $command = $connection.CreateCommand()
    $command.CommandText = "SELECT COUNT(*) FROM posts"
    $totalPosts = $command.ExecuteScalar()
    Write-Host "📊 סה`"כ פוסטים במסד נתונים: $totalPosts" -ForegroundColor White
    
    # פוסטים עם מדיה
    Write-Host "🔍 מחפש פוסטים עם מדיה..." -ForegroundColor Cyan
    $command.CommandText = @"
        SELECT post_id, media_files 
        FROM posts 
        WHERE media_files IS NOT NULL 
        AND media_files != '[]'
        AND media_files != 'null'
        ORDER BY post_id
"@
    
    $reader = $command.ExecuteReader()
    $postsWithMedia = @()
    
    while ($reader.Read()) {
        $postsWithMedia += @{
            post_id = $reader["post_id"]
            media_files = $reader["media_files"]
        }
    }
    
    $reader.Close()
    Write-Host "📷 פוסטים עם מדיה: $($postsWithMedia.Count)" -ForegroundColor White
    
    if ($postsWithMedia.Count -eq 0) {
        Write-Host "❌ לא נמצאו פוסטים עם מדיה" -ForegroundColor Red
        $connection.Close()
        exit
    }
    
    # תיקון כל הפוסטים
    $fixedCount = 0
    $skippedCount = 0
    $errorCount = 0
    
    $startTime = Get-Date
    
    for ($i = 0; $i -lt $postsWithMedia.Count; $i++) {
        $post = $postsWithMedia[$i]
        $postId = $post.post_id
        $mediaFilesJson = $post.media_files
        
        Write-Host "`n--- פוסט $($i+1)/$($postsWithMedia.Count): $postId ---" -ForegroundColor Yellow
        
        try {
            # פענוח JSON
            Write-Host "🔍 מפענח JSON..." -ForegroundColor Cyan
            $mediaFiles = $mediaFilesJson | ConvertFrom-Json
            Write-Host "📁 קבצי מדיה: $($mediaFiles -join ', ')" -ForegroundColor White
            
            if ($mediaFiles.Count -eq 0) {
                Write-Host "⏭️ אין קבצי מדיה - דולג" -ForegroundColor Yellow
                $skippedCount++
                continue
            }
            
            # בדיקת קיום תיקיית מדיה
            $mediaDir = "dist\blog\media\$postId"
            Write-Host "🔍 בודק תיקיית מדיה: $mediaDir" -ForegroundColor Cyan
            
            if (-not (Test-Path $mediaDir)) {
                Write-Host "❌ תיקיית מדיה לא נמצאה - דולג" -ForegroundColor Red
                $skippedCount++
                continue
            }
            
            Write-Host "✅ תיקיית מדיה קיימת" -ForegroundColor Green
            
            # בדיקת קיום קובץ HTML
            $htmlFile = "dist\blog\posts\fb_$postId.html"
            Write-Host "🔍 בודק קובץ HTML: $htmlFile" -ForegroundColor Cyan
            
            if (-not (Test-Path $htmlFile)) {
                Write-Host "❌ קובץ HTML לא נמצא - דולג" -ForegroundColor Red
                $skippedCount++
                continue
            }
            
            Write-Host "✅ קובץ HTML קיים" -ForegroundColor Green
            
            # קריאת קובץ HTML
            Write-Host "📖 קורא קובץ HTML..." -ForegroundColor Cyan
            $content = Get-Content $htmlFile -Raw -Encoding UTF8
            Write-Host "📏 גודל קובץ: $($content.Length) תווים" -ForegroundColor White
            
            # בדיקה אם כבר תוקן
            if ($content -match '<div class="media-item">') {
                Write-Host "✅ כבר תוקן - דולג" -ForegroundColor Green
                $skippedCount++
                continue
            }
            
            # בדיקה אם יש div.media ריק
            if ($content -notmatch '<div class="media"></div>') {
                Write-Host "❌ לא נמצא div.media ריק - דולג" -ForegroundColor Red
                $skippedCount++
                continue
            }
            
            Write-Host "✅ נמצא div.media ריק - מתקן..." -ForegroundColor Green
            
            # בניית HTML של מדיה
            Write-Host "🔨 בונה HTML של מדיה..." -ForegroundColor Cyan
            $mediaHtml = New-MediaHtml -PostId $postId -MediaFiles $mediaFiles
            Write-Host "📏 גודל HTML חדש: $($mediaHtml.Length) תווים" -ForegroundColor White
            
            # החלפת התוכן
            Write-Host "🔄 מחליף תוכן..." -ForegroundColor Cyan
            $newContent = $content -replace '<div class="media"></div>', $mediaHtml
            
            # שמירת הקובץ
            Write-Host "💾 שומר קובץ..." -ForegroundColor Cyan
            $newContent | Out-File $htmlFile -Encoding UTF8 -NoNewline
            
            Write-Host "✅ תוקן בהצלחה - $($mediaFiles.Count) קבצי מדיה" -ForegroundColor Green
            $fixedCount++
            
            # הדפסת התקדמות כל 10 פוסטים
            if (($i + 1) % 10 -eq 0) {
                $elapsed = (Get-Date) - $startTime
                Write-Host "`n📊 התקדמות: $($i+1)/$($postsWithMedia.Count) ($([math]::Round(($i+1)/$postsWithMedia.Count*100, 1))%) - $($elapsed.TotalSeconds.ToString('F1')) שניות" -ForegroundColor Magenta
                Write-Host "✅ תוקנו: $fixedCount, ⏭️ דולגו: $skippedCount, ❌ שגיאות: $errorCount" -ForegroundColor White
            }
            
        } catch {
            $errorCount++
            Write-Host "❌ שגיאה בפוסט $postId : $($_.Exception.Message)" -ForegroundColor Red
            
            # אם יש יותר מ-5 שגיאות, עצור
            if ($errorCount -gt 5) {
                Write-Host "🛑 יותר מדי שגיאות - עוצר" -ForegroundColor Red
                break
            }
        }
    }
    
    $connection.Close()
    Write-Host "✅ חיבור למסד נתונים נסגר" -ForegroundColor Green
    
    # סיכום
    $totalTime = (Get-Date) - $startTime
    Write-Host "`n" + "=" * 60 -ForegroundColor Yellow
    Write-Host "✅ תיקון הושלם!" -ForegroundColor Green
    Write-Host "=" * 60 -ForegroundColor Yellow
    Write-Host "📊 סה`"כ פוסטים: $($postsWithMedia.Count)" -ForegroundColor White
    Write-Host "✅ תוקנו: $fixedCount" -ForegroundColor Green
    Write-Host "⏭️ דולגו: $skippedCount" -ForegroundColor Yellow
    Write-Host "❌ שגיאות: $errorCount" -ForegroundColor Red
    Write-Host "⏱️ זמן כולל: $($totalTime.TotalSeconds.ToString('F1')) שניות" -ForegroundColor White
    
    if ($totalTime.TotalSeconds -gt 0) {
        $speed = [math]::Round($postsWithMedia.Count / $totalTime.TotalSeconds, 1)
        Write-Host "🚀 מהירות ממוצעת: $speed פוסטים/שנייה" -ForegroundColor Cyan
    }
    
    if ($fixedCount -gt 0) {
        Write-Host "🎉 $fixedCount פוסטים תוקנו בהצלחה!" -ForegroundColor Green
    }
    
} catch {
    Write-Host "❌ שגיאה כללית: $($_.Exception.Message)" -ForegroundColor Red
    Write-Host $_.ScriptStackTrace -ForegroundColor Red
}

function New-MediaHtml {
    param(
        [string]$PostId,
        [array]$MediaFiles
    )
    
    Write-Host "🔨 בונה HTML עבור $($MediaFiles.Count) קבצי מדיה" -ForegroundColor Cyan
    
    $mediaHtml = '<div class="media">' + "`n"
    $mediaHtml += '    <div class="media-item">' + "`n"
    
    # קביעת סוג המדיה
    $hasVideo = $MediaFiles | Where-Object { $_ -match '\.(mp4|avi|mov|wmv)$' }
    $hasImage = $MediaFiles | Where-Object { $_ -match '\.(jpg|jpeg|png|gif|bmp)$' }
    
    Write-Host "🎬 יש סרטונים: $($hasVideo.Count -gt 0)" -ForegroundColor White
    Write-Host "🖼️ יש תמונות: $($hasImage.Count -gt 0)" -ForegroundColor White
    
    if ($hasVideo.Count -gt 0 -and $hasImage.Count -gt 0) {
        $mediaHtml += '        <h3>📷📹 מדיה:</h3>' + "`n"
    } elseif ($hasVideo.Count -gt 0) {
        $mediaHtml += '        <h3>📹 סרטון:</h3>' + "`n"
    } else {
        $mediaHtml += '        <h3>📷 תמונה:</h3>' + "`n"
    }
    
    # הוספת קבצי המדיה
    for ($i = 0; $i -lt $MediaFiles.Count; $i++) {
        $mediaFile = $MediaFiles[$i]
        Write-Host "📁 מעבד קובץ $($i+1)/$($MediaFiles.Count): $mediaFile" -ForegroundColor White
        
        if ($mediaFile -match '\.(mp4|avi|mov|wmv)$') {
            # סרטון
            $margin = if ($i -lt $MediaFiles.Count - 1) { ' margin-bottom: 10px;' } else { '' }
            $mediaHtml += "        <video controls style=`"max-width: 100%; height: auto; border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.1);$margin`">" + "`n"
            $mediaHtml += "            <source src=`"../media/$PostId/$mediaFile`" type=`"video/mp4`">" + "`n"
            $mediaHtml += '            הדפדפן שלך לא תומך בווידאו.' + "`n"
            $mediaHtml += '        </video>' + "`n"
        } else {
            # תמונה
            $margin = if ($i -lt $MediaFiles.Count - 1) { ' margin-bottom: 10px;' } else { '' }
            $mediaHtml += "        <img src=`"../media/$PostId/$mediaFile`" alt=`"טיפול קוסמטי`" style=`"max-width: 100%; height: auto; border-radius: 10px; box-shadow: 0 5px 15px rgba(0,0,0,0.1);$margin`" onclick=`"openImageModal(this.src)`">" + "`n"
        }
    }
    
    $mediaHtml += '    </div>' + "`n"
    $mediaHtml += '</div>'
    
    return $mediaHtml
}
