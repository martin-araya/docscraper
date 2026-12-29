#!/usr/bin/env bash
# ==============================================================================
# docscraper - Cross-Platform Installer for macOS and Linux
# ==============================================================================
# Installs docscraper globally as a regular CLI tool using Astral's uv tool.
# No root (sudo) required. Safe, isolated virtual environment in ~/.local/share/uv/tools.
# ==============================================================================

set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

echo "🚀 Iniciando instalación de docscraper..."

# 1. Check for uv
if ! command -v uv >/dev/null 2>&1; then
    echo "📦 uv no está instalado. Instalando uv (gestor ultrarrápido de Python)..."
    curl -LsSf https://astral.sh/uv/install.sh | sh
    export PATH="$HOME/.local/bin:$HOME/.cargo/bin:$PATH"
fi

if ! command -v uv >/dev/null 2>&1; then
    echo "❌ Error: No se pudo encontrar 'uv' tras la instalación."
    echo "Por favor reinicia tu terminal o añade ~/.local/bin a tu PATH."
    exit 1
fi

echo "✅ uv detectado: $(uv --version)"

# 2. Install docscraper via uv tool
echo "📥 Instalando docscraper como herramienta global..."
# Same Python and dependency versions the project is tested with.
CONSTRAINTS="$(mktemp)"
trap 'rm -f "${CONSTRAINTS:?}"' EXIT
uv export --quiet --project "$SCRIPT_DIR" --frozen --no-dev --no-emit-project --no-hashes \
    --output-file "$CONSTRAINTS"
uv tool install --force --python 3.12 --constraints "$CONSTRAINTS" "$SCRIPT_DIR"

# 3. Ensure ~/.local/bin is in PATH
LOCAL_BIN="$HOME/.local/bin"
if [[ ":$PATH:" != *":$LOCAL_BIN:"* ]]; then
    echo ""
    echo "⚠️  Nota: '$LOCAL_BIN' no parece estar en tu variable PATH actual."
    echo "Para poder ejecutar 'docscraper' desde cualquier lugar, añade esta línea a tu archivo de configuración del shell:"
    
    if [[ "${SHELL:-}" == *"zsh"* ]]; then
        echo "   echo 'export PATH=\"\$HOME/.local/bin:\$PATH\"' >> ~/.zshrc && source ~/.zshrc"
    else
        echo "   echo 'export PATH=\"\$HOME/.local/bin:\$PATH\"' >> ~/.bashrc && source ~/.bashrc"
    fi
fi

# 4. Verify installation
echo ""
echo "🎉 ¡Instalación completada con éxito!"
if command -v docscraper >/dev/null 2>&1; then
    echo "Versión instalada: $(docscraper --version)"
    echo ""
    echo "Para comenzar a usarlo, simplemente ejecuta en cualquier terminal:"
    echo "   docscraper init"
    echo "   docscraper --help"
else
    echo "Ejecutable ubicado en: $LOCAL_BIN/docscraper"
    echo "Ejecuta: $LOCAL_BIN/docscraper --version"
fi
