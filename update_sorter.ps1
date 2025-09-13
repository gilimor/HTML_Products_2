# Update sorter with current MIX images
$images = Get-ChildItem "images\MIX\*.jpg" | Sort-Object Name | ForEach-Object { $_.Name }

Write-Host "נמצאו $($images.Count) תמונות ב-MIX כרגע" -ForegroundColor Green

# Create JavaScript array  
$jsArray = ($images | ForEach-Object { "                '$_'" }) -join ",`n"

# Create updated sorter with real image list
$sorterContent = @"
<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>מיון תמונות מהיר - Limor Shaked</title>
    <style>
        body { font-family: system-ui, -apple-system, sans-serif; margin: 0; padding: 20px; background: #f8f9fa; direction: rtl; }
        .container { max-width: 1000px; margin: 0 auto; background: white; border-radius: 12px; padding: 20px; box-shadow: 0 4px 12px rgba(0,0,0,0.1); }
        .header { text-align: center; margin-bottom: 30px; border-bottom: 2px solid #e9ecef; padding-bottom: 20px; }
        .image-display { text-align: center; margin-bottom: 30px; }
        .image-display img { max-width: 100%; max-height: 400px; border: 3px solid #dee2e6; border-radius: 8px; box-shadow: 0 2px 8px rgba(0,0,0,0.1); }
        .controls { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr)); gap: 12px; margin-bottom: 30px; }
        .btn { padding: 12px 15px; border: none; border-radius: 8px; cursor: pointer; font-size: 14px; font-weight: 600; transition: all 0.2s; text-align: center; }
        .btn:hover { transform: translateY(-1px); box-shadow: 0 4px 8px rgba(0,0,0,0.15); }
        .btn-product { background: #28a745; color: white; }
        .btn-mix { background: #fd7e14; color: white; }
        .btn-nav { background: #007bff; color: white; }
        .btn-action { background: #6f42c1; color: white; }
        .progress-bar { width: 100%; height: 8px; background: #e9ecef; border-radius: 4px; overflow: hidden; margin-bottom: 20px; }
        .progress-fill { height: 100%; background: linear-gradient(90deg, #28a745, #20c997); transition: width 0.3s; }
        .stats { display: grid; grid-template-columns: repeat(4, 1fr); gap: 15px; margin-bottom: 20px; }
        .stat-card { background: #f8f9fa; padding: 15px; border-radius: 8px; text-align: center; border: 1px solid #e9ecef; }
        .stat-number { font-size: 24px; font-weight: bold; color: #495057; }
        .stat-label { font-size: 12px; color: #6c757d; margin-top: 5px; }
        .filename { font-family: monospace; background: #e9ecef; padding: 10px 15px; border-radius: 6px; margin-bottom: 15px; font-size: 13px; border: 1px solid #dee2e6; }
        .filename.mapped { background: #d4edda; border-color: #c3e6cb; color: #155724; }
        .navigation { display: flex; justify-content: space-between; align-items: center; margin-top: 30px; padding-top: 20px; border-top: 1px solid #e9ecef; }
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🖼️ מיון תמונות מהיר</h1>
            <p>💡 <strong>קיצורי מקלדת:</strong> 0-9 למוצרים | M למיקס | ← → לניווט</p>
        </div>

        <div class="progress-bar">
            <div class="progress-fill" id="progressFill"></div>
        </div>

        <div class="stats">
            <div class="stat-card"><div class="stat-number" id="currentIndex">0</div><div class="stat-label">תמונה נוכחית</div></div>
            <div class="stat-card"><div class="stat-number" id="totalImages">0</div><div class="stat-label">סה"כ תמונות</div></div>
            <div class="stat-card"><div class="stat-number" id="sortedCount">0</div><div class="stat-label">ממוינות</div></div>
            <div class="stat-card"><div class="stat-number" id="remainingCount">0</div><div class="stat-label">נותרו</div></div>
        </div>

        <div class="filename" id="filename">טוען...</div>

        <div class="image-display">
            <img id="currentImage" src="" alt="תמונה נוכחית" style="display: none;">
            <div id="loadingMessage">⏳ טוען תמונות...</div>
        </div>

        <div class="controls">
            <button class="btn btn-product" onclick="assignToProduct(1)">1️⃣ bangkok-renew</button>
            <button class="btn btn-product" onclick="assignToProduct(2)">2️⃣ pai-neck</button>
            <button class="btn btn-product" onclick="assignToProduct(3)">3️⃣ chang-mai-spf</button>
            <button class="btn btn-product" onclick="assignToProduct(4)">4️⃣ chang-rai-foam</button>
            <button class="btn btn-product" onclick="assignToProduct(5)">5️⃣ krabi-fade</button>
            <button class="btn btn-product" onclick="assignToProduct(6)">6️⃣ khao-sok-relax</button>
            <button class="btn btn-product" onclick="assignToProduct(7)">7️⃣ ko-pha-ngan-hydrate</button>
            <button class="btn btn-product" onclick="assignToProduct(8)">8️⃣ ko-chang-acurenew</button>
            <button class="btn btn-product" onclick="assignToProduct(9)">9️⃣ ko-samui-skin-tight</button>
            <button class="btn btn-product" onclick="assignToProduct(0)">0️⃣ thai-glow-serum</button>
            <button class="btn btn-product" onclick="assignToProduct(11)">🔸 koh-phi-phi-clear</button>
            <button class="btn btn-mix" onclick="assignToProduct(12)">🔀 MIX - מספר מוצרים</button>
        </div>

        <div class="navigation">
            <button class="btn btn-nav" onclick="previousImage()">◀ הקודמת</button>
            <button class="btn btn-nav" onclick="nextImage()">הבאה ▶</button>
        </div>

        <div style="text-align: center; margin-top: 20px;">
            <button class="btn btn-action" onclick="downloadMapping()">📥 הורד מיפוי CSV</button>
            <button class="btn btn-action" onclick="generateMoveScript()">⚡ צור סקריפט PowerShell</button>
        </div>
    </div>

    <script>
        const images = [
$jsArray
        ];
        let currentIndex = 0;
        let mapping = {};
        let sortedCount = 0;

        const productNames = {
            0: 'thai-glow-serum', 1: 'bangkok-renew', 2: 'pai-neck', 3: 'chang-mai-spf',
            4: 'chang-rai-foam', 5: 'krabi-fade', 6: 'khao-sok-relax', 7: 'ko-pha-ngan-hydrate',
            8: 'ko-chang-acurenew', 9: 'ko-samui-skin-tight', 11: 'koh-phi-phi-clear', 12: 'MIX'
        };

        function updateDisplay() {
            if (images.length === 0) return;
            const img = document.getElementById('currentImage');
            const filename = document.getElementById('filename');
            const currentImage = images[currentIndex];
            
            img.src = `images/MIX/`+currentImage;
            img.style.display = 'block';
            document.getElementById('loadingMessage').style.display = 'none';
            
            document.getElementById('currentIndex').textContent = currentIndex + 1;
            document.getElementById('totalImages').textContent = images.length;
            document.getElementById('remainingCount').textContent = images.length - sortedCount;
            
            const progress = ((currentIndex + 1) / images.length) * 100;
            document.getElementById('progressFill').style.width = progress + '%';
            
            if (mapping[currentImage]) {
                filename.className = 'filename mapped';
                filename.textContent = currentImage + ' ➡ ' + productNames[mapping[currentImage]];
            } else {
                filename.className = 'filename';
                filename.textContent = currentImage;
            }
        }

        function assignToProduct(productId) {
            const currentImage = images[currentIndex];
            if (!mapping[currentImage]) sortedCount++;
            mapping[currentImage] = productId;
            document.getElementById('sortedCount').textContent = sortedCount;
            nextImage();
        }

        function nextImage() {
            if (currentIndex < images.length - 1) {
                currentIndex++;
                updateDisplay();
            }
        }

        function previousImage() {
            if (currentIndex > 0) {
                currentIndex--;
                updateDisplay();
            }
        }

        function downloadMapping() {
            const mappingText = Object.entries(mapping)
                .map(([filename, productId]) => filename + ',' + productId + ',' + productNames[productId])
                .join('\n');
            const blob = new Blob(['filename,product_id,product_name\n' + mappingText], {type: 'text/csv'});
            const url = URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url; a.download = 'image_mapping.csv'; a.click();
            URL.revokeObjectURL(url);
        }

        function generateMoveScript() {
            let script = '# PowerShell script to move images\nWrite-Host "Moving images..." -ForegroundColor Cyan\n\n';
            Object.entries(mapping).forEach(([filename, productId]) => {
                script += 'Move-Item "images\\MIX\\' + filename + '" "images\\' + productNames[productId] + '\\" -Force\n';
            });
            script += '\nWrite-Host "Done!" -ForegroundColor Green\n';
            const blob = new Blob([script], {type: 'text/plain'});
            const url = URL.createObjectURL(blob);
            const a = document.createElement('a');
            a.href = url; a.download = 'move_images.ps1'; a.click();
            URL.revokeObjectURL(url);
        }

        // Keyboard shortcuts
        document.addEventListener('keydown', function(e) {
            if (e.key >= '0' && e.key <= '9') assignToProduct(parseInt(e.key));
            else if (e.key.toLowerCase() === 'm') assignToProduct(12);
            else if (e.key === 'ArrowRight') { e.preventDefault(); nextImage(); }
            else if (e.key === 'ArrowLeft') { e.preventDefault(); previousImage(); }
        });

        // Initialize
        updateDisplay();
    </script>
</body>
</html>
"@

Set-Content "sorter_fixed.html" $sorterContent -Encoding UTF8

Write-Host "✅ הכלי עודכן!" -ForegroundColor Green
Write-Host "פתח: http://localhost:8001/sorter_fixed.html" -ForegroundColor Cyan











