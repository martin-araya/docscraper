# ==============================================================================
# docscraper - Cross-Platform Installer for Windows (PowerShell)
# ==============================================================================
# Installs docscraper globally as a regular CLI tool using Astral's uv tool.
# Safe, isolated virtual environment in %USERPROFILE%\.local\share\uv\tools.
# ==============================================================================

$ErrorActionPreference = "Stop"

$ScriptDir = Split-Path -Parent $PSScriptRoot
if (-not $ScriptDir) {
    $ScriptDir = (Get-Location).Path
}

Write-Host "🚀 Iniciando instalación de docscraper en Windows..." -ForegroundColor Cyan

# 1. Check for uv
$uvCmd = Get-Command "uv" -ErrorAction SilentlyContinue
if (-not $uvCmd) {
    Write-Host "📦 uv no está instalado. Descargando e instalando uv..." -ForegroundColor Yellow
    irm https://astral.sh/uv/install.ps1 | iex
    $env:Path = "$env:USERPROFILE\.local\bin;$env:USERPROFILE\.cargo\bin;$env:Path"
}

$uvCmd = Get-Command "uv" -ErrorAction SilentlyContinue
if (-not $uvCmd) {
    Write-Host "❌ Error: No se encontró 'uv' en el PATH tras la instalación." -ForegroundColor Red
    Write-Host "Por favor reinicia tu consola de PowerShell y vuelve a ejecutar este script." -ForegroundColor Yellow
    exit 1
}

Write-Host "✅ uv detectado correctamente." -ForegroundColor Green

# 2. Install docscraper via uv tool
Write-Host "📥 Instalando docscraper como herramienta global..." -ForegroundColor Cyan
& uv tool install --force "$ScriptDir"

# 3. Check PATH
$localBin = "$env:USERPROFILE\.local\bin"
if ($env:Path -notlike "*$localBin*") {
    Write-Host ""
    Write-Host "⚠️  Nota: '$localBin' no está en tu PATH de PowerShell actual." -ForegroundColor Yellow
    Write-Host "Se recomienda reiniciar PowerShell o ejecutar:" -ForegroundColor Yellow
    Write-Host "   `$env:Path += ';$localBin'" -ForegroundColor Gray
}

Write-Host ""
Write-Host "🎉 ¡Instalación de docscraper completada con éxito!" -ForegroundColor Green
Write-Host "Para comenzar, ejecuta:" -ForegroundColor Cyan
Write-Host "   docscraper init" -ForegroundColor White
Write-Host "   docscraper --help" -ForegroundColor White
