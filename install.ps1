# Installs Rio's agents for every Claude Code session on this Windows computer.
$ErrorActionPreference = "Stop"
$Here = Split-Path -Parent $MyInvocation.MyCommand.Path
$Dest = Join-Path $env:USERPROFILE ".claude\agents"
New-Item -ItemType Directory -Force -Path $Dest | Out-Null
Copy-Item -Path (Join-Path $Here ".claude\agents\*.md") -Destination $Dest -Force
Write-Host "Installed these agents into ${Dest}:"
Get-ChildItem (Join-Path $Here ".claude\agents\*.md") | ForEach-Object { Write-Host "  - $($_.BaseName)" }
Write-Host ""
Write-Host "Start your assistant with:   claude --agent ambaan"
Write-Host "Or talk to one area directly inside any session, e.g. 'ask Mukundan Unni to ...'"
