# docscraper

[![Python](https://img.shields.io/badge/python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![uv](https://img.shields.io/badge/managed%20with-uv-5C4EE5)](https://docs.astral.sh/uv/)
[![License](https://img.shields.io/badge/license-PolyForm%20Noncommercial-blue)](LICENSE)
[![Docs](https://img.shields.io/badge/docs-GitHub%20Pages-1f6feb)](docs/index.md)

Convierte documentacion tecnica en **Markdown de alta fidelidad** y la exporta a
**Notion, Obsidian o AppFlowy**. Descubre, descarga, extrae, valida y organiza
documentacion oficial (Rust, Actix, React, Angular, Next.js, Micronaut, Robyn,
etc.) o cualquier lista de URLs, con una app de terminal, CLI, API y workers.

## Inicio rapido

Requisitos: **Python 3.12** y [uv](https://docs.astral.sh/uv/). Si no quieres
instalar nada, usa la ruta Docker.

```bash
cd backend
uv python install 3.12
uv sync

uv run docscraper init     # abre la app
```

Para usar `docscraper init` desde cualquier carpeta, instala el comando:

```bash
./scripts/install.sh       # desde backend/
```

O instalala con Homebrew (macOS y Linux), sin clonar el repositorio:

```bash
brew tap martin-araya/docscraper https://github.com/martin-araya/docscraper.git
brew trust --formula martin-araya/docscraper/docscraper   # Homebrew 7 o posterior
brew install docscraper
docscraper init
```

La primera apertura puede tardar varios segundos. Homebrew puede cambiar la
version de `openssl@3`. Actualizar: `brew update && brew upgrade docscraper`.

Tambien funciona escrito con dos "p": `docscrapper init`.

## Probar la app

1. Abre la app con `uv run docscraper init` desde `backend/`, o con
   `docscraper init` desde cualquier carpeta si la instalaste.
2. Pulsa `1` y `Enter`, y escribe `https://docs.astral.sh/uv/`.
3. Pulsa `Tab` dos veces y escribe `5` en **Max. paginas**.
4. Elige **Iniciar** con el raton o con `Tab` y `Enter`. Tarda unos segundos.
5. Pulsa `Esc` y `5` para ver la corrida, y `Esc` y `6` para leer las paginas.
6. Pulsa `Esc` y `q` para salir.

El resultado queda en `out/docs-astral/`, dentro de `backend/` o, si abriste la app
en otra carpeta, de `~/docscraper/`.

| Tecla | Modo | Para que |
|---|---|---|
| `1` | Rastrear | Descargar una documentacion completa |
| `2` | Web a .md | Escanear cualquier sitio web y dejarlo en un solo archivo |
| `3` | Lista URLs | Convertir solo las paginas que indiques |
| `4` | Pipeline | Ejecutar por etapas una tecnologia configurada |
| `5` | Corridas | Historial, progreso, errores y registro; cancelar |
| `6` | Corpus | Leer, validar y exportar el Markdown |
| `7` | Sistema | Rutas, API, workers y navegador |

Guia completa: [La app](docs/app.md). Manual con recetas:
[instructions.md](backend/instructions.md).

## Uso por comandos

Todo lo que hace la app se puede automatizar. Primer corpus desde una lista:

```bash
uv run docscraper run-links ../lista.txt -t demo -o ./out \
  --db-path ./out/.data/docscraper.sqlite

uv run docscraper validate demo --version adhoc \
  --db-path ./out/.data/docscraper.sqlite
```

Pasar cualquier sitio web a un solo archivo Markdown (`out/web/<sitio>.md`):

```bash
uv run docscraper web https://ejemplo.com
uv run docscraper web https://ejemplo.com/articulo --only-page -o articulo.md
```

Rastrear una documentacion completa:

```bash
uv run docscraper crawl-links https://react.dev/reference -o ./out/react \
  -t react --bundle --save-lists
```

Exportar:

```bash
uv run docscraper export react --version 1.0 --target notion-zip --out react.zip

# Obsidian (vault local) y AppFlowy (ZIP para Import > Markdown)
export DOCSCRAPER_OBSIDIAN_VAULT_PATH="$HOME/Obsidian/MiVault"
uv run docscraper export emdash --version adhoc --target obsidian
uv run docscraper export emdash --version adhoc --target appflowy --out emdash.appflowy.zip
```

API + worker:

```bash
uv run docscraper serve --host 127.0.0.1 --port 8080
uv run docscraper worker --concurrency 4
```

## Instalacion sin Python local (Docker)

```bash
cd backend
cp .env.example .env        # edita DOCSCRAPER_API_TOKEN
docker compose up -d --build
curl -fsS http://127.0.0.1:8080/health
```

## Estructura del repositorio

| Ruta | Contenido |
|---|---|
| `backend/` | Aplicacion completa: CLI, API, workers, pipeline, tests y docs tecnicas |
| `backend/README.md` | README completo de la aplicacion (instalacion, CLI, API, troubleshooting) |
| `docs/` | Sitio de documentacion para GitHub Pages (guias y FAQ) |
| `Formula/` | Formula de Homebrew |
| `lista.txt` | Lista de URLs de ejemplo usada por el helper de corpus |
| `build_resultado.py` | Helper para reorganizar un corpus en `resultado/<tema>/` |
| `resultado/` | Salida de ejemplo del helper |
| `configs/` | Configuracion auxiliar del helper |

De `backend/out/` solo se versionan las paginas `.md` de cada corpus. El HTML, los
registros, las bases de datos y `backend/.env` quedan fuera de git.

## Documentacion

Sitio publicado: <https://martin-araya.github.io/docscraper/>

- [La app](docs/app.md): modos, teclas y donde se guarda todo.
- [Guia de inicio](docs/getting-started.md): tres rutas de instalacion y checklist.
- [Uso](docs/usage.md): recetas de CLI, API, workers y exportacion.
- [Exportar](docs/export-targets.md): Notion, Obsidian y AppFlowy.
- [Configuracion](docs/configuration.md): variables, rutas, SSL, Notion.
- [Solucion de problemas](docs/troubleshooting.md): diagnostico y arreglos.
- [FAQ](docs/faq.md): dudas frecuentes.
- [README del backend](backend/README.md): referencia completa de la app.
- [CLI generado](backend/docs/cli.md): todos los comandos y opciones.
- [API](backend/docs/api.md) y [OpenAPI](backend/docs/openapi.json).

## Helper de corpus (`resultado/`)

`build_resultado.py` descarga las URLs de `lista.txt` y organiza el Markdown en
`resultado/<carpeta-tematica>/<archivo>.md`:

```bash
cd backend
./.venv/bin/python ../build_resultado.py \
  --stage /tmp/docscraper-lista/out --dest ../resultado
```

Es opcional; la app principal se usa desde `backend/`.

## Comprobar la instalacion (offline)

```bash
cd backend
uv run docscraper --version
uv run docscraper --help
uv run docscraper paths
uv run pytest tests/unit tests/api -q
```

## Desarrollo

```bash
cd backend
uv run pytest -q                        # completa; tarda varios minutos
uv run pytest tests/integration/tui -q  # solo la app
uv run ruff check src tests bench
uv run ruff format --check src tests bench
uv run mypy src
uv lock --check
```

## Documentacion como GitHub Pages

El sitio vive en `docs/` y se publica con MkDocs Material:

```bash
pip install mkdocs-material
mkdocs serve      # http://127.0.0.1:8000
mkdocs gh-deploy  # publica en la rama gh-pages
```

El workflow `.github/workflows/docs.yml` lo hace automaticamente en cada push a
`dev`. Activa GitHub Pages desde la rama `gh-pages` en Settings -> Pages.

## Licencia

Gratis para uso no comercial, con la licencia PolyForm Noncommercial 1.0.0: ver
[LICENSE](LICENSE). El uso comercial, incluido el interno de una empresa,
necesita una licencia de pago: ver [COMMERCIAL.md](COMMERCIAL.md) o escribe a
<martin@tehuti.cl>.