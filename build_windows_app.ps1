$ErrorActionPreference = "Stop"

if (-not (Test-Path -LiteralPath ".\.venv\Scripts\python.exe")) {
    throw "Create the project .venv first. See DOCS\WINDOWS_BROADCAST_PC.md."
}

& .\.venv\Scripts\python.exe -m pip install -r requirements-windows-build-py312.lock
if ($LASTEXITCODE -ne 0) { throw "Windows app build dependencies failed to install." }

& .\.venv\Scripts\python.exe -m PyInstaller --noconfirm --clean --windowed --onedir `
    --name PTZFacialTracker `
    --paths SRC `
    --collect-all mediapipe `
    --collect-all onvif `
    --collect-all zeep `
    SRC\ptz_tracker\app.py
if ($LASTEXITCODE -ne 0) { throw "Windows desktop app build failed." }

$appFolder = "dist\PTZFacialTracker"
Copy-Item -LiteralPath "README.md" -Destination (Join-Path $appFolder "README.md") -Force
$appDocs = Join-Path $appFolder "DOCS"
New-Item -ItemType Directory -Path $appDocs -Force | Out-Null
Copy-Item -Path "DOCS\*" -Destination $appDocs -Recurse -Force
Copy-Item -LiteralPath "DOCS\START_HERE_15_MINUTES.md" -Destination (Join-Path $appFolder "START_HERE_15_MINUTES.md") -Force
Copy-Item -LiteralPath "DOCS\WINDOWS_BROADCAST_PC.md" -Destination (Join-Path $appFolder "INSTALL_AND_FIRST_TEST.md") -Force
Copy-Item -LiteralPath "DOCS\COMPATIBILITY.md" -Destination (Join-Path $appFolder "COMPATIBILITY.md") -Force
Copy-Item -LiteralPath "DOCS\THIRD_PARTY_NOTICES.md" -Destination (Join-Path $appFolder "THIRD_PARTY_NOTICES.md") -Force
Copy-Item -LiteralPath "DOCS\THIRD_PARTY_LICENSES.txt" -Destination (Join-Path $appFolder "THIRD_PARTY_LICENSES.txt") -Force

Write-Host "Desktop app built at dist\PTZFacialTracker\PTZFacialTracker.exe"
Write-Host "Distribute the complete dist\PTZFacialTracker folder, including DOCS and third-party license texts."

