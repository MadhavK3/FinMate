$ErrorActionPreference = "Stop"

$RootDir = Split-Path -Parent $PSScriptRoot
$BackendDir = Join-Path $RootDir "backend"

Write-Host "Setting up FinMate backend..."

Push-Location $BackendDir
try {
    if (-not (Test-Path "venv")) {
        Write-Host "Creating Python virtual environment..."
        python -m venv venv
    }

    $VenvPython = Join-Path $BackendDir "venv\Scripts\python.exe"
    Write-Host "Installing backend dependencies..."
    & $VenvPython -m pip install --upgrade pip
    & $VenvPython -m pip install -r requirements.txt

    if (-not (Test-Path ".env") -and (Test-Path ".env.example")) {
        Copy-Item ".env.example" ".env"
        Write-Host "Created backend/.env from .env.example. Add your GEMINI_API_KEY before starting."
    }
}
finally {
    Pop-Location
}

Write-Host "Backend setup complete."
