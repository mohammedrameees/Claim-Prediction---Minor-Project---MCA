# IIS Automatic Setup Script for Insurance Claim Prediction
# RUN THIS IN POWERSHELL AS ADMINISTRATOR

$projectName = "InsuranceClaimApp"
$port = 8081
$projectPath = "C:\insurance-claim-prediction"
$pythonExe = "$projectPath\venv\Scripts\python.exe"
$wfastcgiPy = "$projectPath\venv\Lib\site-packages\wfastcgi.py"

Write-Host "--- Starting IIS Setup for $projectName ---" -ForegroundColor Cyan

# 1. Enable CGI Feature if not enabled
Write-Host "[1/4] Checking for CGI feature..."
dism /online /enable-feature /featurename:IIS-CGI /all /norestart

# 2. Register FastCGI Handler
Write-Host "[2/4] Registering FastCGI handler..."
& $pythonExe -m wfastcgi.enable | Out-Null
Write-Host "FastCGI registered (or already exists)."

# 3. Create IIS Website
Write-Host "[3/4] Creating IIS Website on port $port..."
Import-Module IISAdministration
$existingSite = Get-IISSite -Name $projectName -ErrorAction SilentlyContinue
if ($existingSite) {
    Write-Host "Site '$projectName' already exists. Updating path..."
    $existingSite.Bindings[0].BindingInformation = "*:$($port):"
    Set-IISSite -Name $projectName -PhysicalPath $projectPath
} else {
    New-IISSite -Name $projectName -BindingInformation "*:$($port):" -PhysicalPath $projectPath
}

# 4. Set Permissions
Write-Host "[4/4] Setting folder permissions for IIS_IUSRS..."
icacls $projectPath /grant "IIS_IUSRS:(OI)(CI)RX" /T /Q | Out-Null

Write-Host "`n--- Setup Complete! ---" -ForegroundColor Green
Write-Host "You can now access your app at: http://localhost:$port" -ForegroundColor Yellow
