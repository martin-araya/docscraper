# Empezar

Esta guia deja la aplicacion funcionando por **tres rutas independientes**. Si
una falla, usa la siguiente. No necesitas las tres.

## Requisitos

| Componente | Version | Necesario |
|---|---|---|
| Python | 3.12+ | Ruta A/B |
| uv | reciente | Ruta A/B (puede instalar Python) |
| Docker | 24+ | Ruta C |
| Rust | opcional | Solo conversor `html2md` |
| Chromium | opcional | Solo paginas con JavaScript |

## Ruta A - uv local (recomendada)

```bash
# 1. Instala uv si no lo tienes
curl -LsSf https://astral.sh/uv/install.sh | sh

# 2. Desde la raiz del repo
cd backend
uv python install 3.12
uv sync

# 3. Verifica
uv run docscraper --version
```

Esperado:

```text
docscraper 0.1.0
```

Abre [la app](app.md) con `uv run docscraper init`.

## Ruta B - comando global

Desde `backend/`.

macOS / Linux:

```bash
./scripts/install.sh
docscraper --version
docscraper init        # abre la app desde cualquier carpeta
```

Windows (PowerShell):

```powershell
.\scripts\install.ps1
docscraper --version
```

Manual:

```bash
uv tool install /ruta/a/docscraper/backend
docscraper --version
```

Actualizar o desinstalar:

```bash
uv tool install --force /ruta/a/docscraper/backend
uv tool uninstall docscraper
```

### Con Homebrew (macOS y Linux)

```bash
brew tap martin-araya/docscraper https://github.com/martin-araya/docscraper.git
brew trust --formula martin-araya/docscraper/docscraper   # Homebrew 7 o posterior
brew install docscraper
docscraper init
```

Actualizar o desinstalar:

```bash
brew update && brew upgrade docscraper
brew uninstall docscraper
```

Instala la ultima version publicada; `brew install --HEAD docscraper` instala lo
ultimo de la rama `dev`. Homebrew instala tambien
`python@3.12`, `uv` y sus dependencias, y puede cambiar la version de `openssl@3`.
La primera apertura puede tardar varios segundos.

## Ruta C - Docker (sin Python local)

```bash
cd backend
cp .env.example .env
# Edita DOCSCRAPER_API_TOKEN (y Notion si lo usas)
docker compose up -d --build
docker compose ps
curl -fsS http://127.0.0.1:8080/health
```

Esperado: HTTP 200. La API queda en `http://127.0.0.1:8080`; el worker comparte
`./out` y `./.data` con la API.

Escalar workers:

```bash
docker compose up -d --scale worker=4
```

Parar:

```bash
docker compose down
```

## Verificacion en 60 segundos

Sin red, con la ruta A o B:

```bash
cd backend
uv run docscraper --version      # 0.1.0
uv run docscraper --help         # exit 0
uv run docscraper paths          # imprime rutas resueltas
uv run pytest tests/unit tests/api -q
```

Con Docker:

```bash
curl -fsS http://127.0.0.1:8080/health
curl -fsS http://127.0.0.1:8080/ready
docker compose logs --tail=50 worker
```

Si los cuatro comandos offline pasan, el nucleo esta sano.

## Primer corpus

Crea una lista:

```bash
cd backend
cat > urls.txt <<'EOF'
https://react.dev/reference/react
https://react.dev/learn
EOF
```

Procesala:

```bash
uv run docscraper run-links urls.txt -t demo -o ./out \
  --db-path ./out/.data/docscraper.sqlite
```

Salida:

```text
out/
├── demo/adhoc/<ruta-url>/index.md
├── runs/<run_id>/log.txt
└── .data/docscraper.sqlite
```

Validar:

```bash
uv run docscraper validate demo --version adhoc \
  --db-path ./out/.data/docscraper.sqlite
```

Exportar:

```bash
uv run docscraper export demo --version adhoc --target notion-zip \
  --out ./demo.zip
```

## Rastrear una documentacion completa

```bash
uv run docscraper crawl-links https://react.dev/reference -o ./out/react \
  -t react --bundle --save-lists
```

Salida: `plan.md`, `crawl.log`, `crawl.ndjson`, `summary.md`, `summary.json`,
`combined.md`, `discovered/` y los `.md` organizados por layout.

## Donde quedo todo

```bash
uv run docscraper paths
uv run docscraper list --limit 5
uv run docscraper status <run_id>
uv run docscraper logs <run_id>
```

Regla clave: `-o/--output-dir` cambia **solo** la salida. La DB se cambia con
`--db-path` o `DOCSCRAPER_DB_PATH`. Si no ves los `.md`, ejecuta `paths` y
compara.

## Si algo falla

1. Repite `uv run docscraper --version` y `uv run docscraper paths`.
2. Si `uv sync` falla, usa Docker (Ruta C).
3. Si Docker falla, usa `uv tool install` (Ruta B).
4. Consulta [Solucion de problemas](troubleshooting.md).

## Siguiente paso

- [La app](app.md): modos, teclas y prueba guiada.
- [Uso](usage.md): recetas de CLI, API, workers y Notion.
- [Configuracion](configuration.md): variables y rutas.
- [FAQ](faq.md): dudas frecuentes.