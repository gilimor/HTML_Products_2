# Update all Version 2 product pages with version selector and positive content
$productFiles = Get-ChildItem "dist\he\v2\product\*.html"

foreach ($file in $productFiles) {
    Write-Host "Updating $($file.Name)..."
    
    # Read the file content
    $content = Get-Content $file.FullName -Encoding UTF8 -Raw
    
    # Add version selector CSS and JavaScript to head
    $versionSelectorCSS = @'
  <style>
    .version-selector {
      position: fixed !important; 
      top: 10px !important; 
      left: 10px !important; 
      z-index: 9999 !important;
      background: white !important; 
      padding: 0.5rem !important; 
      border-radius: 8px !important; 
      box-shadow: 0 2px 8px rgba(0,0,0,0.3) !important;
      border: 2px solid #007bff !important;
    }
    .version-selector select {
      border: 1px solid #ddd !important; 
      padding: 0.5rem !important; 
      border-radius: 4px !important;
      background: white !important;
    }
    .version-selector label {
      font-weight: bold !important;
      color: #333 !important;
    }
  </style>
'@

    # Add version selector HTML to body
    $versionSelectorHTML = @'
  <!-- Version Selector -->
  <div class="version-selector">
    <label for="version-select">גרסה:</label>
    <select id="version-select" onchange="switchVersion(this.value)">
      <option value="v2" selected>גרסה 2 - פתרונות חיוביים (הנוכחית)</option>
      <option value="v1">גרסה 1 - מדעי ומקצועי</option>
    </select>
  </div>

'@

    # Add JavaScript to end of body
    $versionJS = @'

  <script>
    function switchVersion(version) {
      if (version === 'v1') {
        window.location.href = '../' + location.pathname.split('/').pop();
      } else if (version === 'v2') {
        window.location.href = location.pathname.split('/').pop();
      }
    }
  </script>
'@

    # Insert version selector CSS after existing stylesheets
    if ($content -match '(<link rel="preconnect" href="https://fonts\.gstatic\.com"[^>]*>)') {
        $content = $content -replace '(<link rel="preconnect" href="https://fonts\.gstatic\.com"[^>]*>)', "`$1`n$versionSelectorCSS"
    }
    
    # Insert version selector HTML after body tag
    $content = $content -replace '(<body[^>]*>)', "`$1`n$versionSelectorHTML"
    
    # Insert JavaScript before closing body tag
    $content = $content -replace '(</body>)', "$versionJS`n`$1"
    
    # Write the updated content back to file
    Set-Content -Path $file.FullName -Value $content -Encoding UTF8 -NoNewline
}

Write-Host "All product pages updated successfully!"