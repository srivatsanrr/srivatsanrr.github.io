# Run from PowerShell in the extracted folder: .\preview.ps1
$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot
if (Get-Command py -ErrorAction SilentlyContinue) {
  py -3 build.py
  if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
  Write-Host "Open http://localhost:8000 in your browser. Ctrl+C stops the server."
  py -3 -m http.server 8000 --directory dist
} elseif (Get-Command python -ErrorAction SilentlyContinue) {
  python build.py
  if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
  Write-Host "Open http://localhost:8000 in your browser. Ctrl+C stops the server."
  python -m http.server 8000 --directory dist
} else { throw "Install Python 3 from python.org, then try again." }
