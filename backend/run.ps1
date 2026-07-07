# Run this from inside the backend/ folder:
#   powershell -ExecutionPolicy Bypass -File run.ps1
# Starts the API on http://127.0.0.1:8000 and keeps running until you press Ctrl+C.

if (-not (Test-Path "venv\Scripts\python.exe")) {
    Write-Host "No venv found. Run setup.ps1 first: powershell -ExecutionPolicy Bypass -File setup.ps1" -ForegroundColor Red
    exit 1
}

.\venv\Scripts\python.exe -m uvicorn main:app --reload --port 8000
