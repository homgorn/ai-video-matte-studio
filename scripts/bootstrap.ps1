# Bootstrap Local AI Studio (Windows PowerShell)
# SAFETY: creates folders, clones MatAnyone2 into vendor/, writes .pth, downloads face_landmarker.task.
# NEVER deletes files. Review downloaded repo before executing its code.
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
if (-not $root) { $root = (Get-Location).Path }
$parent = Split-Path -Parent $root

New-Item -ItemType Directory -Force -Path (Join-Path $parent 'vendor'), (Join-Path $parent 'assets'), (Join-Path $parent 'stages'), (Join-Path $parent 'outputs') | Out-Null

$vendor = Join-Path $parent 'vendor\MatAnyone2'
if (-not (Test-Path $vendor)) {
    Write-Host "Cloning MatAnyone2 into $vendor (review code before running)..."
    git clone --depth 1 https://github.com/pq-yang/MatAnyone2.git $vendor
} else {
    Write-Host "vendor/MatAnyone2 already exists; skipping clone."
}

$pth = Join-Path $parent '.venv\Lib\site-packages\matanyone2.pth'
if (Test-Path (Split-Path -Parent $pth)) {
    Set-Content -Path $pth -Value $vendor -Encoding ascii
    Write-Host "Wrote $pth"
} else {
    Write-Warning ".venv not found. Run 'py -3.12 -m venv .venv' first; then re-run bootstrap."
}

$landmark = Join-Path $parent 'assets\face_landmarker.task'
if (-not (Test-Path $landmark)) {
    Write-Host 'Downloading face_landmarker.task (~3.7 MB)...'
    Invoke-WebRequest -Uri 'https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/1/face_landmarker.task' -OutFile $landmark
} else {
    Write-Host 'face_landmarker.task already present; skipping.'
}

Write-Host 'Bootstrap done. Apply the 6 mandatory patches from docs/PLAYBOOK.md before first run.'
