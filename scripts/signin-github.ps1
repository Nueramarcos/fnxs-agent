# Sign into GitHub and create the remote repo for FNCS-Agent
param(
    [string]$RepoName = "fnxs-agent",
    [ValidateSet("public", "private")]
    [string]$Visibility = "public"
)

$GhPath = "$env:USERPROFILE\tools\gh\bin\gh.exe"
$GitPath = "$env:USERPROFILE\tools\MinGit\cmd\git.exe"

if (-not (Test-Path $GhPath)) {
    Write-Host "GitHub CLI not found at $GhPath" -ForegroundColor Red
    exit 1
}

Write-Host "=== GitHub Sign-In ===" -ForegroundColor Cyan
Write-Host "A browser window will open. Complete the login there." -ForegroundColor Yellow
& $GhPath auth login --hostname github.com --git-protocol https --web

Write-Host ""
& $GhPath auth status

Set-Location "$env:USERPROFILE\fnxs-agent"

Write-Host ""
Write-Host "Creating GitHub repo: $RepoName ($Visibility)..." -ForegroundColor Cyan
& $GhPath repo create $RepoName --$Visibility --source=. --remote=origin --push --description "Open-source screen-capture RL for Fortnite FNCS skill training"

Write-Host ""
Write-Host "Done! Repo URL:" -ForegroundColor Green
& $GhPath repo view --web 2>$null
& $GhPath repo view --json url -q .url