# ================================================
# OpenElectricalPlanner - Projektstruktur erstellen
# ================================================

$ProjectName = "OpenElectricalPlanner"
$Root = Join-Path (Get-Location) $ProjectName

Write-Host ""
Write-Host "=============================================" -ForegroundColor Cyan
Write-Host " Erstelle Projekt: $ProjectName"
Write-Host "=============================================" -ForegroundColor Cyan
Write-Host ""

# Projektordner erstellen
New-Item -ItemType Directory -Path $Root -Force | Out-Null

# Alle Ordner
$folders = @(
    "docs",
    "docs\architecture",
    "docs\adr",
    "docs\domain",
    "docs\rules",
    "docs\api",

    "src",
    "src\openep",

    "src\openep\foundation",
    "src\openep\foundation\entities",
    "src\openep\foundation\value_objects",
    "src\openep\foundation\events",
    "src\openep\foundation\relationships",
    "src\openep\foundation\validation",
    "src\openep\foundation\units",

    "src\openep\building",
    "src\openep\building\entities",
    "src\openep\building\services",
    "src\openep\building\value_objects",

    "src\openep\electrical",
    "src\openep\electrical\entities",
    "src\openep\electrical\services",
    "src\openep\electrical\value_objects",

    "src\openep\rules",
    "src\openep\rules\standards",
    "src\openep\rules\constraints",
    "src\openep\rules\services",

    "src\openep\planning",
    "src\openep\routing",
    "src\openep\optimization",

    "src\openep\importers",
    "src\openep\importers\pdf",
    "src\openep\importers\dxf",
    "src\openep\importers\ifc",

    "src\openep\exporters",
    "src\openep\exporters\pdf",
    "src\openep\exporters\dxf",
    "src\openep\exporters\excel",
    "src\openep\exporters\gaeb",

    "src\openep\application",
    "src\openep\infrastructure",

    "tests",
    "tests\foundation",
    "tests\building",
    "tests\electrical",
    "tests\planning",
    "tests\routing",

    "plugins",
    "examples",
    "scripts"
)

foreach ($folder in $folders) {
    New-Item -ItemType Directory -Path (Join-Path $Root $folder) -Force | Out-Null
}

# Python-Pakete (__init__.py)
Get-ChildItem "$Root\src" -Recurse -Directory | ForEach-Object {
    New-Item -ItemType File -Path (Join-Path $_.FullName "__init__.py") -Force | Out-Null
}

# README
@"
# OpenElectricalPlanner

## Vision

Eine professionelle Software zur automatisierten Elektroplanung.

### Module

- Foundation
- Building
- Electrical
- Rules
- Planning
- Routing
- Importer
- Exporter
"@ | Set-Content "$Root\README.md"

# .gitignore
@"
__pycache__/
*.pyc
.venv/
.vscode/
.idea/
dist/
build/
.env
"@ | Set-Content "$Root\.gitignore"

# LICENSE
"MIT License" | Set-Content "$Root\LICENSE"

# pyproject.toml
@"
[project]
name = "openelectricalplanner"
version = "0.1.0"
description = "Automatic Electrical Planning"
requires-python = ">=3.13"
"@ | Set-Content "$Root\pyproject.toml"

Write-Host ""
Write-Host "Projektstruktur erfolgreich erstellt." -ForegroundColor Green
Write-Host ""
Write-Host "Projektpfad:"
Write-Host $Root -ForegroundColor Yellow
Write-Host ""