$ErrorActionPreference = "Stop"

Write-Host "=== AI Service Environment Setup ===" -ForegroundColor Cyan

if (-not (Test-Path ".venv")) {
    Write-Host "Creating virtual environment..." -ForegroundColor Yellow
    python -m venv .venv
}

Write-Host "Activating virtual environment..." -ForegroundColor Yellow
& .\.venv\Scripts\Activate.ps1

Write-Host "Upgrading pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip

Write-Host "Installing PyTorch CPU build..." -ForegroundColor Yellow
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu

Write-Host "Installing required libraries..." -ForegroundColor Yellow
pip install `
    transformers==4.46.3 `
    sentencepiece `
    pillow `
    safetensors `
    accelerate

Write-Host "=== Verifying imports ===" -ForegroundColor Cyan
python -c "from transformers import AutoTokenizer, AutoModelForSequenceClassification; import torch; import PIL; print('Imports OK')"

Write-Host "=== Setup completed successfully ===" -ForegroundColor Green
Write-Host "To activate later, run: .\.venv\Scripts\Activate.ps1" -ForegroundColor Green