# Configuracion

La fuente de verdad de rutas es:

```bash
uv run docscraper paths
uv run docscraper paths --json
```

## Variables de entorno

Copia `backend/.env.example` a `backend/.env` para Docker o exporta las variables
en tu shell.

| Variable | Default | Descripcion |
|---|---|---|
| `DOCSCRAPER_OUTPUT_DIR` | `./out` | Corpus, logs y muestras |
| `DOCSCRAPER_DATA_DIR` | `./.data` | Estado interno |
| `DOCSCRAPER_DB_PATH` | `./.data/docscraper.sqlite` | SQLite de runs/jobs |
| `DOCSCRAPER_CONFIG_DIR` | `./configs` | `configs/sites/*.yaml` |
| `DOCSCRAPER_ERROR_SAMPLES_DIR` | `./out/_errors` | Muestras gzip de errores |
| `DOCSCRAPER_ERROR_SAMPLE_RETENTION_DAYS` | `30` | Retencion para `prune-errors` |
| `DOCSCRAPER_OBSIDIAN_VAULT_PATH` | vacio | Vault destino de `--target obsidian` |
| `DOCSCRAPER_OBSIDIAN_SUBDIR` | `docscraper` | Subcarpeta de docscraper dentro del vault |
| `DOCSCRAPER_API_TOKEN` | vacio | Bearer token de la API |
| `DOCSCRAPER_CORS_ORIGINS` | localhost:3000 | JSON de origenes permitidos |
| `DOCSCRAPER_HTTP_USER_AGENT` | `docscraper/0.0.1` | UA de cortesia |
| `DOCSCRAPER_CRAWL_DELAY_DEFAULT_SECONDS` | `1.0` | Delay por host |
| `DOCSCRAPER_ROBOTS_CACHE_SECONDS` | `3600` | Cache de robots.txt |
| `DOCSCRAPER_HTTP_VERIFY_SSL` | `true` | Verificacion TLS |
| `DOCSCRAPER_HTTP_CA_BUNDLE` | vacio | CA corporativa `.pem` |
| `DOCSCRAPER_CONVERT_BACKEND` | `python` | `python`, `auto` o `rust` |
| `DOCSCRAPER_LOG_LEVEL` | `INFO` | `DEBUG`, `INFO`, `WARNING`, `ERROR` |
| `DOCSCRAPER_LOG_FORMAT` | `json` | `json` o `text` |
| `DOCSCRAPER_NOTION_TOKEN` | vacio | Token de integracion Notion |
| `DOCSCRAPER_NOTION_PARENT_PAGE_ID` | vacio | Pagina padre compartida |
| `DOCSCRAPER_NOTION_DATABASE_ID` | vacio | Base de datos de idempotencia |
| `DOCSCRAPER_NOTION_API_VERSION` | `2026-03-11` | Version de la API de Notion |
| `DOCSCRAPER_NOTION_CONCURRENT_REQUESTS` | `3` | Limite de concurrencia |
| `DOCSCRAPER_NOTION_RETRY_MAX` | `5` | Reintentos |
| `DOCSCRAPER_NOTION_RETRY_INITIAL_DELAY_MS` | `1000` | Backoff inicial |
| `DOCSCRAPER_NOTION_RETRY_MAX_DELAY_MS` | `60000` | Backoff maximo |

## Rutas: `-o` no mueve la DB

Regla que evita la mayoria de "no veo los archivos":

- `-o/--output-dir` cambia **solo** `output_dir`.
- `--db-path` (o `--db`) cambia **solo** la DB.
- Los logs viven en `<output_dir>/runs/<run_id>/`.
- La configuracion vive en `DOCSCRAPER_CONFIG_DIR`.

Ejemplo coherente:

```bash
uv run docscraper run-links urls.txt -t demo -o ./out \
  --db-path ./out/.data/docscraper.sqlite
```

Sin `--db-path`, la DB seguiria en `./.data/docscraper.sqlite` aunque la salida
este en `./out`.

## Sitios (`configs/sites/*.yaml`)

Cada tech define `base_url`, discoverers y selectores:

```yaml
tech: actix
name: Actix
base_url: https://actix.rs/
needs_js: false
discoverers:
  - seeds
  - llms_txt
  - sitemap
  - nav_crawl
adapter_config:
  content_selector: "article, main"
  remove_selectors:
    - nav
    - footer
    - aside
```

Techs incluidos: `actix`, `angular`, `biome`, `docs_rs`, `javadoc`, `mdn`,
`micronaut`, `nextjs`, `notion`, `openrouter`, `prettier`, `react`, `robyn`,
`ruff`, `rust`, `sphinx`, `swift`, `typedoc`, `typescript`, `uv`.

Puedes crear uno nuevo con:

```bash
uv run docscraper new-adapter <tech>
```

## Conversor HTML -> Markdown

- `python` (default): conversor Python, sin toolchain Rust.
- `rust`: usa el wheel `docscraper-html2md` (mas rapido).
- `auto`: intenta Rust y cae a Python si no esta.

Instalar Rust:

```bash
uv sync --extra rust
export DOCSCRAPER_CONVERT_BACKEND=rust
```

El fallback a Python es automatico; el corpus siempre se genera.

## SSL/TLS y redes corporativas

`docscraper` usa `truststore`, que conecta Python con el almacen del sistema
(Keychain en macOS, CryptoAPI en Windows, trust store en Linux).

- CA corporativa:

```bash
uv run docscraper crawl-links https://docs.example.com --ca-bundle corp-ca.pem
export DOCSCRAPER_HTTP_CA_BUNDLE=/ruta/corp-ca.pem
```

- Solo pruebas locales: `--insecure` o `-k`. No usar en produccion.

## Notion

Requeridos para la API de Notion:

- `DOCSCRAPER_NOTION_TOKEN`
- `DOCSCRAPER_NOTION_PARENT_PAGE_ID`

Opcionales: `DOCSCRAPER_NOTION_DATABASE_ID`, limites de concurrencia y reintentos.
La pagina padre debe estar compartida con la integracion. Guia:
`backend/docs/notion-setup.md`.

## API y CORS

```bash
export DOCSCRAPER_API_TOKEN="un-token-largo-y-aleatorio"
export DOCSCRAPER_CORS_ORIGINS='["http://localhost:3000"]'
uv run docscraper serve --host 127.0.0.1 --port 8080
```

Si `DOCSCRAPER_API_TOKEN` esta vacio, la API no exige Bearer (solo para
desarrollo local). En produccion, definelo siempre.

## Docker

`docker-compose.yml` levanta `api` y `worker`; ambos comparten `./out` y
`./.data` por bind mount. Variables via `env_file: .env`.

En produccion:

- Usa volumenes nombrados en lugar de bind mounts.
- Pon la API detras de un reverse proxy con TLS.
- Define `DOCSCRAPER_API_TOKEN`.
- Escala workers con `--scale worker=N`.

## Logs

- Formato: `DOCSCRAPER_LOG_FORMAT=json|text`.
- Nivel: `DOCSCRAPER_LOG_LEVEL`.
- Run logs: `<output_dir>/runs/<run_id>/log.txt` y `log.ndjson`.
- `docscraper logs <run_id>` resuelve la ruta por ti.