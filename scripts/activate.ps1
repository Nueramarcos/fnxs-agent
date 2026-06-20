# Activate FNCS-Agent development environment
$CondaRoot = "$env:USERPROFILE\miniconda3"
$EnvPath = "$CondaRoot\envs\fnxs-agent"
$GitPath = "$env:USERPROFILE\tools\MinGit\cmd"
$GhPath = "$env:USERPROFILE\tools\gh\bin"

if (Test-Path "$CondaRoot\Scripts\conda.exe") {
    (& "$CondaRoot\Scripts\conda.exe" "shell.powershell" "hook") | Out-String | Invoke-Expression
    conda activate fnxs-agent
}

$env:PATH = "$EnvPath;$EnvPath\Scripts;$GitPath;$GhPath;" + $env:PATH
Set-Location "$env:USERPROFILE\fnxs-agent"

Write-Host "FNCS-Agent environment ready" -ForegroundColor Green
Write-Host "  Python: $(python --version 2>&1)"
Write-Host "  Git:    $(git --version 2>&1)"
Write-Host "  GH:     $(gh --version 2>&1 | Select-Object -First 1)"
Write-Host ""
Write-Host "Commands:"
Write-Host "  fnxs info --config config/skills/race.yaml"
Write-Host "  fnxs train --config config/skills/race.yaml"
Write-Host "  gh auth login    # sign into GitHub"