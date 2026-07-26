# Rapport hebdomadaire : régénère le tableau de bord et l'ouvre dans le navigateur.
# Planifié chaque dimanche 18:00 (tâche "Projet0-Rapport-Hebdo").
# Suppression de la tâche : schtasks /delete /tn "Projet0-Rapport-Hebdo" /f
$ErrorActionPreference = "Stop"
$dashboard = Join-Path $PSScriptRoot "..\dashboard"
Set-Location $dashboard
python dashboard.py | Out-File (Join-Path $dashboard "dernier_rapport_console.txt") -Encoding utf8
if (Test-Path (Join-Path $dashboard "rapport.html")) {
    Start-Process (Join-Path $dashboard "rapport.html")
}
