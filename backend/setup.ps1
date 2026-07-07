# Run this from inside the backend/ folder:
#   powershell -ExecutionPolicy Bypass -File setup.ps1
# Do NOT copy/paste these lines into the terminal — run this file itself.

Write-Host "Creating virtual environment..." -ForegroundColor Cyan
python -m venv venv

Write-Host "Installing dependencies (this can take a few minutes)..." -ForegroundColor Cyan
.\venv\Scripts\python.exe -m pip install --upgrade pip
.\venv\Scripts\python.exe -m pip install -r requirements.txt

if (-not (Test-Path ".env")) {
    Write-Host "Creating .env from .env.example..." -ForegroundColor Cyan
    Copy-Item ".env.example" ".env"
    Write-Host "IMPORTANT: open backend\.env now and fill in your real API keys + NEON_DATABASE_URL" -ForegroundColor Yellow
} else {
    Write-Host ".env already exists, leaving it alone." -ForegroundColor Cyan
}

Write-Host ""
Write-Host "Setup complete. Next steps:" -ForegroundColor Green
Write-Host "  1. Edit backend\.env with your real keys"
Write-Host "  2. Run schema.sql against Neon once (see DEPLOY.md)"
Write-Host "  3. Ingest documents:  .\venv\Scripts\python.exe ingest.py --folder .\data\laws"
Write-Host "  4. Start the server:  powershell -ExecutionPolicy Bypass -File run.ps1"
