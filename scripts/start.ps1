$ErrorActionPreference = "Stop"

$RootDir = Split-Path -Parent $PSScriptRoot
$BackendDir = Join-Path $RootDir "backend"
$VenvPython = Join-Path $BackendDir "venv\Scripts\python.exe"

if (-not (Test-Path $VenvPython)) {
    Write-Error "Backend virtual environment not found. Run ./scripts/setup.ps1 first."
}

if (Get-Command adb -ErrorAction SilentlyContinue) {
    $devices = adb devices | Select-String -Pattern "\tdevice$"
    if ($devices) {
        Write-Host "Forwarding port 8000 via adb reverse..."
        adb reverse tcp:8000 tcp:8000 | Out-Null
    }
}

Push-Location $RootDir
try {
    Write-Host "Starting FastAPI backend on http://localhost:8000 ..."
    & $VenvPython -m backend.main
}
finally {
    Pop-Location
}
