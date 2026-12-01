# Depuis PowerShell : .\lancer.ps1
$ErrorActionPreference = 'Stop'
Set-Location $PSScriptRoot
$projectPython = Join-Path $PSScriptRoot '.venv/Scripts/python.exe'
if (Test-Path -LiteralPath $projectPython) {
    & $projectPython -m streamlit run app.py --server.address=127.0.0.1
} else {
    python -m venv .venv
    if ($LASTEXITCODE -ne 0) { throw 'Création de l’environnement impossible.' }
    & $projectPython -m pip install -r requirements.txt
    if ($LASTEXITCODE -ne 0) { throw 'Installation des dépendances impossible.' }
    & $projectPython -m streamlit run app.py --server.address=127.0.0.1
}
