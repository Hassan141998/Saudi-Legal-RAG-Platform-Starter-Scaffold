# Run this from inside the frontend/ folder:
#   powershell -ExecutionPolicy Bypass -File run.ps1

if (-not (Test-Path "node_modules")) {
    Write-Host "No node_modules found. Run setup.ps1 first: powershell -ExecutionPolicy Bypass -File setup.ps1" -ForegroundColor Red
    exit 1
}

npm run dev
