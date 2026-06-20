# FNCS-Agent environment setup for Windows
param(
    [string]$EnvName = "fnxs-agent"
)

Write-Host "=== FNCS-Agent Setup ===" -ForegroundColor Cyan

# Check conda
if (-not (Get-Command conda -ErrorAction SilentlyContinue)) {
    Write-Host "Miniconda not found. Install from https://docs.conda.io/en/latest/miniconda.html" -ForegroundColor Red
    exit 1
}

$ProjectRoot = Split-Path -Parent $PSScriptRoot
Set-Location $ProjectRoot

Write-Host "Creating conda environment: $EnvName"
conda create -n $EnvName python=3.11 -y

Write-Host "Activating environment..."
conda activate $EnvName

Write-Host "Installing PyTorch with CUDA 12.1..."
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121

Write-Host "Installing dependencies..."
pip install -r requirements.txt
pip install -e .

Write-Host ""
Write-Host "Setup complete!" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:"
Write-Host "  1. Set monitor to 1920x1080 @ 60Hz"
Write-Host "  2. Configure Fortnite settings (see config/default.yaml)"
Write-Host "  3. Load map 7340-6949-212 (ScrimBrain Race Example)"
Write-Host "  4. conda activate $EnvName"
Write-Host "  5. fnxs train --config config/skills/race.yaml"
Write-Host ""
Write-Host "Download ScrimBrain pretrained checkpoint:"
Write-Host "  https://drive.google.com/file/d/1xly-4-C2f_PWK2g_3Ks18AbdkUllRpyV/view"
Write-Host "  fnxs run --config config/skills/race.yaml --checkpoint path/to/checkpoint.zip"