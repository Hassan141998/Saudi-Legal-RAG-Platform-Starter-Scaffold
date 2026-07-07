# Run this from inside the frontend/ folder:
#   powershell -ExecutionPolicy Bypass -File setup.ps1

Write-Host "Installing frontend dependencies..." -ForegroundColor Cyan
npm install

if (-not (Test-Path ".env.local")) {
    Write-Host "Creating .env.local from .env.example..." -ForegroundColor Cyan
    Copy-Item ".env.example" ".env.local"
    Write-Host "IMPORTANT: open frontend\.env.local and set NEXT_PUBLIC_API_URL / NEXT_PUBLIC_API_KEY" -ForegroundColor Yellow
} else {
    Write-Host ".env.local already exists, leaving it alone." -ForegroundColor Cyan
}

Write-Host ""
Write-Host "Setup complete. Start the dev server with:" -ForegroundColor Green
Write-Host "  powershell -ExecutionPolicy Bypass -File run.ps1"
