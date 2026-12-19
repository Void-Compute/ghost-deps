$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root
python tools/ghost_deps.py check
python tools/ghost_deps.py check --manifest manifest/candidate.toml
python tools/ghost_deps.py verify-lock
python -m unittest discover -s tests -v
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
Write-Host "ghost-deps CI gate passed."
