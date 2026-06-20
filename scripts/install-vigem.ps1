# Install ViGEmBus driver (required for virtual gamepad camera control)
# Run this script as Administrator once before training.

$msi = "$env:TEMP\vgamepad_install\vgamepad-0.1.0\vgamepad\win\vigem\install\x64\ViGEmBusSetup_x64.msi"

if (-not (Test-Path $msi)) {
    Write-Host "Downloading vgamepad source for ViGEm MSI..." -ForegroundColor Yellow
    $tmpdir = "$env:TEMP\vgamepad_install"
    New-Item -ItemType Directory -Force -Path $tmpdir | Out-Null
    Invoke-WebRequest -Uri "https://pypi.org/packages/source/v/vgamepad/vgamepad-0.1.0.tar.gz" -OutFile "$tmpdir\vgamepad.tar.gz"
    tar -xzf "$tmpdir\vgamepad.tar.gz" -C $tmpdir
    $msi = "$tmpdir\vgamepad-0.1.0\vgamepad\win\vigem\install\x64\ViGEmBusSetup_x64.msi"
}

Write-Host "Installing ViGEmBus driver from: $msi" -ForegroundColor Cyan
Start-Process msiexec -ArgumentList "/i `"$msi`" /quiet /norestart" -Wait
Write-Host "ViGEmBus installed. Reboot if gamepad input does not work." -ForegroundColor Green