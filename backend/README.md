# docscraper

[![Python](https://img.shields.io/badge/python-3.12-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![uv](https://img.shields.io/badge/managed%20with-uv-5C4EE5)](https://docs.astral.sh/uv/)
[![License](https://img.shields.io/badge/license-PolyForm%20Noncommercial-blue)](../LICENSE)
[![Status](https://img.shields.io/badge/status-active-brightgreen)](#estado-del-proyecto)

**Documentación técnica -> Markdown de alta fidelidad -> Notion, Obsidian o
AppFlowy**, con una app de terminal, CLI, API y workers. Descubre, descarga, extrae y convierte documentación oficial (Rust,
Actix, React, Angular, Next.js, Micronaut, Robyn, etc.) o listas arbitrarias de
URLs en un corpus Markdown limpio, estructurado y listo para publicar.

- App de terminal: [../docs/app.md](../docs/app.md)
- Referencia completa del CLI: [docs/cli.md](docs/cli.md)
- Rutas y artefactos: [docs/paths.md](docs/paths.md)
- Instalacion y certificados: [docs/installation.md](docs/installation.md)
- Calidad, H1 y duplicados: [docs/quality.md](docs/quality.md)
- Sitios DocC (Swift/Apple): [docs/docc.md](docs/docc.md)
- API: [docs/api.md](docs/api.md) y [docs/api-surface.md](docs/api-surface.md)
- Notion: [docs/notion-setup.md](docs/notion-setup.md)
- Recetario paso a paso: [instructions.md](instructions.md)

---

## Tabla de contenido

- [Que hace](#que-hace)
- [Arquitectura](#arquitectura)
- [Requisitos](#requisitos)
- [Instalacion garantizada](#instalacion-garantizada)
- [Verificacion en 60 segundos](#verificacion-en-60-segundos)
- [La app](#la-app)
- [Primer corpus](#primer-corpus)
- [Recetas](#recetas)
- [Donde quedo todo](#donde-quedo-todo)
- [Configuracion](#configuracion)
- [Calidad y duplicados](#calidad-y-duplicados)
- [Notion](#notion)
- [API y workers](#api-y-workers)
- [Docker](#docker)
- [Solucion de problemas](#solucion-de-problemas)
- [Desarrollo](#desarrollo)
- [Estado del proyecto](#estado-del-proyecto)
- [Licencia](#licencia)

---

## Que hace

`docscraper` ejecuta un pipeline reproducible:

1. **Descubre** URLs desde seeds, sitemaps, `llms.txt` o navegacion.
2. **Descarga** con reintentos, robots.txt, cache condicional y render JS opcional.
3. **Extrae** el contenido principal y **convierte** HTML a Markdown.
4. **Valida** calidad (H1 unico, longitud, ratio texto/HTML) y deduplica.
5. **Organiza** el corpus con layouts (jerarquico, plano, por seccion, numerado).
6. **Exporta** a ZIP compatible con Notion o directamente a la API de Notion.
7. **Monitorea** runs, eventos SSE y carga del servicio desde CLI o API.

Todo el trabajo pesado se ejecuta en workers; CLI y API solo encolan y consultan.

## Arquitectura

```mermaid
flowchart LR
    CLI["CLI / TUI"] -->|encola| Q[("SQLite WAL\njobs")]
    API["Robyn API"] -->|encola| Q
    Q --> W["Workers"]
    W --> D["Discover"]
    D --> F["Fetch / Render"]
    F --> C["Extract + Convert"]
    C --> V["Validate"]
    V --> L["Link check"]
    V --> E["Export"]
    E --> MD[("out/**/*.md")]
    E --> N["Notion ZIP / API"]
    W --> EV[("events + logs")]
```

- **Estado compartido:** SQLite en WAL (`DOCSCRAPER_DB_PATH`).
- **Cola:** jobs con lease, reintentos y dead-letter.
- **Escalado:** `docker compose up -d --scale worker=N` o varios `docscraper worker`.

## Requisitos

| Componente | Version | Nota |
|---|---|---|
| Python | 3.12+ | `uv` puede instalarlo por ti |
| [uv](https://docs.astral.sh/uv/) | reciente | Ruta recomendada |
| Docker | 24+ | Ruta alternativa sin Python local |
| Rust | opcional | Solo para el conversor `html2md` (`--extra rust`) |
| Chromium | opcional | Solo para paginas con JS (`playwright install chromium`) |

## Instalacion garantizada

Elige **una** ruta. Las tres dejan la app usable.

### Ruta A - uv local (recomendada)

```bash
# Desde la raiz del repo
cd backend
uv python install 3.12
uv sync
uv run docscraper --version
```

Esperado: `docscraper 0.1.2`.

### Ruta B - comando global

Desde `backend/`.

```bash
# macOS / Linux
./scripts/install.sh

# Windows PowerShell
.\scripts\install.ps1
```

O manualmente:

```bash
uv tool install /ruta/a/docscraper/backend
docscraper --version
```

Tambien hay formula de Homebrew: [docs/installation.md](docs/installation.md).

### Ruta C - Docker (sin Python local)

```bash
cd backend
cp .env.example .env
# Edita DOCSCRAPER_API_TOKEN y, si usas Notion, sus credenciales.
docker compose up -d --build
curl -fsS http://127.0.0.1:8080/health
```

Esperado: `{"ok":true,...}` o HTTP 200. La API queda en `http://127.0.0.1:8080`
y el worker comparte `out/` y `.data/` via bind mounts.

> **Si una ruta falla:** prueba la siguiente. Docker no necesita Python ni Rust;
> uv local no necesita Docker. La app incluye fallback a conversor Python si el
> wheel Rust no esta instalado.

## Verificacion en 60 segundos

Estos comandos no dependen de red y deben salir con codigo 0:

```bash
cd backend
uv run docscraper --version      # docscraper 0.1.2
uv run docscraper --help         # ayuda categorizada
uv run docscraper paths          # imprime DB, output, logs y configs
uv run pytest tests/unit tests/api -q
```

`docscraper paths` es la fuente de verdad: si algo "no aparece", compara sus
rutas con las que estas mirando.

## La app

`docscraper init` abre la app de terminal, con siete modos: Rastrear,
Web a .md, Lista URLs, Pipeline, Corridas, Corpus y Sistema.

```bash
uv run docscraper init
```

Si la carpeta contiene `configs/sites` o `.data`, trabaja ahi; si no, usa
`~/docscraper`. Prueba guiada: [../docs/app.md](../docs/app.md#probarla-en-5-minutos).
Decisiones de diseño: [docs/decisions.md](docs/decisions.md).

## Primer corpus

### Opcion 1 - lista de URLs

```bash
cd backend
cat > urls.txt <<'EOF'
https://react.dev/reference/react
https://react.dev/learn
EOF

uv run docscraper run-links urls.txt -t demo -o ./out \
  --db-path ./out/.data/docscraper.sqlite
```

Salida: `out/demo/adhoc/<ruta-url>/index.md` (tech `demo`) y log en
`out/runs/<run_id>/log.txt`.

### Opcion 2 - rastrear una documentacion completa

```bash
uv run docscraper crawl-links https://react.dev/reference -o ./out/react \
  -t react --bundle --save-lists
```

Salida: `out/react/` con `plan.md`, `crawl.log`, `crawl.ndjson`, `summary.md`,
`summary.json`, `combined.md` y los `.md` organizados por layout.

### Validar y exportar

```bash
uv run docscraper validate demo --version adhoc \
  --db-path ./out/.data/docscraper.sqlite

uv run docscraper export demo --version adhoc --target notion-zip \
  --out ./demo.zip
```

`validate` requiere `--version`; solo `failed` hace salir con codigo 1.

## Recetas

### Rastrear con layout y bundle

```bash
uv run docscraper crawl-links https://docs.rs/serde -o ./out/serde -t serde \
  --layout hierarchical --bundle --save-lists
```

Layouts: `hierarchical` (default), `flat`, `by-section`, `numbered`, `nested`.
`--mermaid-tables` esta activo por defecto; desactivalo con `--no-mermaid-tables`.

### Rastrear un sitio DocC (Swift, Apple)

Los sitios construidos con DocC sirven una SPA: el HTML estatico es un shell
vacio. Con `adapter: docc` en `configs/sites/<tech>.yaml` el rastreo usa los
payloads JSON de DocC (1 request por pagina, sin navegador) y es reanudable:

```bash
uv run docscraper crawl-links https://docs.swift.org/latest/documentation \
  -o ./out/swift -t swift --layout hierarchical
```

Detalle y comparativa de estrategias: [docs/docc.md](docs/docc.md).

### Procesar varias fuentes (y stdin)

```bash
uv run docscraper run-links lista1.txt lista2.txt https://ejemplo.com/docs -t demo
cat urls.txt | uv run docscraper run-links - -t demo
```

### Pipeline por etapas sobre un tech configurado

```bash
uv run docscraper run actix --version 4.0 --stages discover,fetch,convert,validate
```

Los techs disponibles viven en `configs/sites/*.yaml` (`react`, `angular`,
`nextjs`, `actix`, `rust`, `ruff`, `uv`, ...). `--force` reprocesa aunque el
hash no cambie; `--limit` acota paginas; `--idempotency-key` deduplica runs.

### API + worker

```bash
# Terminal 1
uv run docscraper serve --host 127.0.0.1 --port 8080

# Terminal 2
uv run docscraper worker --concurrency 4
```

Crear un run:

```bash
curl -sS -X POST http://127.0.0.1:8080/v1/runs \
  -H "Authorization: Bearer ${DOCSCRAPER_API_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"tech":"actix","version":"4.0","stages":["fetch"]}'
```

Consultar y seguir:

```bash
curl -sS http://127.0.0.1:8080/v1/runs/<run_id> \
  -H "Authorization: Bearer ${DOCSCRAPER_API_TOKEN}"

curl -N http://127.0.0.1:8080/v1/runs/<run_id>/events \
  -H "Authorization: Bearer ${DOCSCRAPER_API_TOKEN}"
```

### Exportar a Notion

ZIP (offline, importable desde Notion):

```bash
uv run docscraper export react --version 1.0 --target notion-zip --out react.zip
```

API de Notion (requiere token y pagina padre compartida):

```bash
export DOCSCRAPER_NOTION_TOKEN="secret_..."
export DOCSCRAPER_NOTION_PARENT_PAGE_ID="0000000000000000000000000000dead"

uv run docscraper serve --port 8080
curl -sS -X POST http://127.0.0.1:8080/v1/export/notion \
  -H "Authorization: Bearer ${DOCSCRAPER_API_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"tech":"react","version":"1.0"}'
uv run docscraper worker --max-jobs 1
```

Detalle completo: [docs/notion-setup.md](docs/notion-setup.md).

### Exportar a Obsidian y AppFlowy

Obsidian escribe directamente en un vault local (sin plugins): notas con nombre
unico, `_MOC.md`, enlaces relativos, `_attachments/` opcional y manifiesto de
idempotencia.

```bash
export DOCSCRAPER_OBSIDIAN_VAULT_PATH="$HOME/Obsidian/MiVault"
uv run docscraper export emdash --version adhoc --target obsidian
# opciones: --wikilinks --download-images --prune
# o un ZIP portable:
uv run docscraper export emdash --version adhoc --target obsidian --out emdash.obsidian.zip
```

AppFlowy genera un arbol Markdown (ZIP o carpeta) para **Import > Markdown**, sin
frontmatter YAML y con nombres unicos:

```bash
uv run docscraper export emdash --version adhoc --target appflowy --out emdash.appflowy.zip
uv run docscraper export emdash --version adhoc --target appflowy --out-dir ./appflowy-emdash
```

Tambien hay descargas por API: `GET /v1/export/obsidian-zip/{tech}/{version}` y
`GET /v1/export/appflowy-zip/{tech}/{version}`. La API nunca escribe en el vault.
Guia: `../docs/export-targets.md`.

### Monitorear

```bash
uv run docscraper top                 # dashboard en vivo
uv run docscraper top --once          # snapshot
uv run docscraper list --limit 5
uv run docscraper status <run_id>
uv run docscraper logs <run_id>
uv run docscraper diff <run_a> <run_b>
```

## Donde quedo todo

| Comando | Salida principal |
|---|---|
| `crawl-links` / `crawl-link` | `<output_dir>/<root_folder_name>/` |
| `run-links` (`--tech adhoc`) | `<output_dir>/adhoc/<run_id>/<slug>.md` |
| `run-links` (`--tech <otro>`) | `<output_dir>/<tech>/adhoc/<ruta-url>/index.md` |
| `run` / `fetch` / `convert` | `<output_dir>/<tech>/<version>/` |
| `logs` | `<output_dir>/runs/<run_id>/log.txt` |
| `top` | Lee la DB (`settings.db_path`) |
| `paths` | Imprime las rutas resueltas (no escribe) |

La DB vive en `DOCSCRAPER_DB_PATH` (default `./.data/docscraper.sqlite`) y **no**
se mueve con `-o`. Usa `--db-path`/`--db` o la variable de entorno para tenerla
junto al corpus. Detalle: [docs/paths.md](docs/paths.md).

## Configuracion

Copia `.env.example` a `.env` para Docker o exporta variables en tu shell.

| Variable | Default | Uso |
|---|---|---|
| `DOCSCRAPER_OUTPUT_DIR` | `./out` | Corpus, logs y muestras |
| `DOCSCRAPER_DATA_DIR` | `./.data` | Estado interno |
| `DOCSCRAPER_DB_PATH` | `./.data/docscraper.sqlite` | SQLite de runs/jobs |
| `DOCSCRAPER_CONFIG_DIR` | `./configs` | `configs/sites/*.yaml` |
| `DOCSCRAPER_ERROR_SAMPLES_DIR` | `./out/_errors` | Muestras gzip de errores |
| `DOCSCRAPER_API_TOKEN` | vacio | Bearer token de la API |
| `DOCSCRAPER_CORS_ORIGINS` | localhost:3000 | JSON de origenes |
| `DOCSCRAPER_HTTP_USER_AGENT` | docscraper/0.1.2 | UA de cortesia |
| `DOCSCRAPER_CRAWL_DELAY_DEFAULT_SECONDS` | `1.0` | Delay por host |
| `DOCSCRAPER_ROBOTS_CACHE_SECONDS` | `3600` | Cache de robots.txt |
| `DOCSCRAPER_CONVERT_BACKEND` | `python` | `python`, `auto` o `rust` |
| `DOCSCRAPER_LOG_LEVEL` | `INFO` | Nivel de log |
| `DOCSCRAPER_LOG_FORMAT` | `json` | `json` o `text` |
| `DOCSCRAPER_NOTION_TOKEN` | vacio | Integracion Notion |
| `DOCSCRAPER_NOTION_PARENT_PAGE_ID` | vacio | Pagina padre en Notion |
| `DOCSCRAPER_OBSIDIAN_VAULT_PATH` | vacio | Vault destino de `--target obsidian` |
| `DOCSCRAPER_OBSIDIAN_SUBDIR` | `docscraper` | Subcarpeta dentro del vault |

SSL/TLS: `truststore` usa el almacen del sistema. Para proxies corporativos:

```bash
uv run docscraper crawl-links https://docs.example.com --ca-bundle corp-ca.pem
export DOCSCRAPER_HTTP_CA_BUNDLE=/ruta/corp-ca.pem
```

Solo en pruebas locales: `--insecure` (o `-k`). Nunca en produccion.

## Calidad y duplicados

Estados: `OK`, `SUSPICIOUS`, `FAILED`, `DUPLICATE`, `SKIPPED`.

- `SUSPICIOUS` es advertencia y **no** cuenta como fallo.
- `SingleH1Validator` ignora `#` dentro de bloques cercados.
- `run-links` y `crawl-links` deduplican por cuerpo Markdown identico: se
  conserva la primera pagina y el alias queda `DUPLICATE` sin `.md`.
- Usa `--no-dedupe` para conservar todos los archivos.
- `validate` reporta `duplicates` sin borrar nada.

Detalles: [docs/quality.md](docs/quality.md).

## Notion

La exportacion por API usa el `markdown` v2 de Notion. Limitaciones conocidas:
anclas internas, `<details>`/`<summary>` y footnotes. El ZIP es la ruta offline
recomendada para corpus grandes o redes restringidas.

Pasos completos: [docs/notion-setup.md](docs/notion-setup.md).

## API y workers

La API solo encola/consulta/transmite; el scraping corre en workers. Estado en
SQLite WAL. Rutas y ejemplos: [docs/api.md](docs/api.md),
[docs/api-surface.md](docs/api-surface.md) y `docs/openapi.json`.

Si la API devuelve 401, define `DOCSCRAPER_API_TOKEN` y envia
`Authorization: Bearer <token>`. Si el worker no procesa, verifica que API y
worker apunten al mismo `DOCSCRAPER_DB_PATH` y al mismo `out/`.

## Docker

```bash
cd backend
cp .env.example .env
docker compose up -d --build
docker compose logs -f --tail=200
docker compose down
```

Escalar workers:

```bash
docker compose up -d --scale worker=4
```

Los servicios comparten `./out` y `./.data` con bind mounts. En produccion usa
volumenes nombrados y un reverse proxy para TLS/CORS/rate limiting.

## Solucion de problemas

| Sintoma | Causa probable | Solucion |
|---|---|---|
| `command not found: docscraper` | No instalado global | Usa `uv run docscraper ...` o `uv tool install ./backend` |
| `--version is required` | El comando exige version | Anade `--version <v>` |
| `uv sync` falla | Python/uv/proxy | `uv python install 3.12`; revisa proxy; usa Docker |
| No aparecen los `.md` | `-o` no mueve la DB | Usa `--db-path` o `DOCSCRAPER_DB_PATH`; ejecuta `paths` |
| 404/403 al descargar | Barra final o robots | Prueba sin barra final; revisa `docs/paths.md`; robots bloquea |
| `CERTIFICATE_VERIFY_FAILED` | CA corporativa | `--ca-bundle corp-ca.pem`; `truststore` ya cubre el sistema |
| Falta Chromium | Pagina con JS | `uv run playwright install chromium` |
| Puerto 8080 ocupado | Otro proceso | `serve --port 8081` o cambia compose |
| API 401 | Token ausente/incorrecto | Define `DOCSCRAPER_API_TOKEN` y envia Bearer |
| Notion 401/403 | Token o pagina no compartida | Revisa [docs/notion-setup.md](docs/notion-setup.md) |
| Worker no procesa | DB/output distintos | Mismo `DOCSCRAPER_DB_PATH` y `out/` en API y worker |
| Tests de integracion fallan | Red/servicios externos | Corre `pytest tests/unit tests/api -q` (offline) |

Diagnostico rapido:

```bash
uv run docscraper paths
uv run docscraper --version
uv run docscraper list --limit 5
uv run docscraper status <run_id>
uv run docscraper logs <run_id>
uv run docscraper top --once
```

## Desarrollo

```bash
cd backend
uv run pytest tests/unit tests/api -q     # offline
uv run pytest tests/integration -q        # puede requerir red/servicios
uv run pytest -q                          # suite completa
uv run ruff check src tests bench
uv run ruff format --check src tests bench
uv run mypy src
uv lock --check
```

Docs generadas:

```bash
just docs
just docs-check
```

`docs/cli.md` se genera con `tests/scripts/render_cli_md.py`; no lo edites a mano.

Bench:

```bash
just bench          # 5 reps
just bench-check    # compara contra baseline.json
```

## Estado del proyecto

Fases 1-64 completadas, mas correcciones post-auditoria del 2026-11-30:

- Ciclo de vida de jobs/runs: un handler que devuelve `failed` pasa por
  reintento/dead-letter; los runs alcanzan `SUCCEEDED`/`FAILED`; cancelacion
  atomica; heartbeat de lease para jobs largos.
- Etapas run-scoped (`link_check`, `export`) se encolan solo cuando termina la
  cadena por pagina.
- Recuperacion de `DISCOVER` perdido y reconciliacion de runs atascados.
- `last_modified` HTTP-date normalizado a ISO.
- Aislamiento de almacenamiento en tests y limpieza de muestras de error.
- `README`, `docs/` y sitio de documentacion actualizados.

Historico de auditoria: [docs/audit.md](docs/audit.md) (documento historico).

## Licencia

Gratis para uso no comercial, con la licencia PolyForm Noncommercial 1.0.0: ver
[LICENSE](../LICENSE). El uso comercial, incluido el interno de una empresa,
necesita una licencia de pago: ver [COMMERCIAL.md](../COMMERCIAL.md) o escribe a
<martin@tehuti.cl>.