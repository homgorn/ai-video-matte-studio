# studio.ps1 — Windows wrapper for studio.py (scaffold)
# SAFETY: no deletion. Uses @args so PowerShell does not steal -o as -OutVariable.
$ErrorActionPreference = 'Stop'
$env:HF_HUB_DISABLE_XET = '1'
$env:HF_HUB_DISABLE_SYMLINKS_WARNING = '1'
$env:PYTHONUNBUFFERED = '1'
$root = $PSScriptRoot
if (-not $root) { $root = (Get-Location).Path }
$py = Join-Path $root '.venv\Scripts\python.exe'
if (-not (Test-Path $py)) { $py = 'py -3.12' }
& $py (Join-Path $root 'studio.py') @args
exit $LASTEXITCODE
