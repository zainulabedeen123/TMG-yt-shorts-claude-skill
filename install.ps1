# Installs (or updates) every TMG Shorts style skill into Claude Code on Windows.
#   powershell -ExecutionPolicy Bypass -File install.ps1
# Optional: -Target "<folder>" to install somewhere other than %USERPROFILE%\.claude\skills
param([string]$Target = (Join-Path $env:USERPROFILE ".claude\skills"))
$ErrorActionPreference = "Stop"
$src = Join-Path $PSScriptRoot "skills"
New-Item -ItemType Directory -Force -Path $Target | Out-Null
Get-ChildItem -Directory $src | ForEach-Object {
    $dest = Join-Path $Target $_.Name
    if (Test-Path $dest) { Remove-Item -Recurse -Force $dest }
    Copy-Item -Recurse $_.FullName $dest
    Write-Host ("installed  " + $_.Name + "  ->  " + $dest)
}
Write-Host ""
Write-Host "Done. Restart Claude Code, then ask it: 'check my setup for the red italic style'."
