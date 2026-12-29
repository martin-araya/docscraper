# Uso

Todas las rutas asumen que estas en `backend/` y que ejecutas con `uv run
docscraper ...` (o `docscraper` si lo instalaste global).

`docscraper init` abre [la app](app.md). Esta pagina describe los
comandos, pensados para scripts y automatizacion.

## Mapa de comandos

| Grupo | Comandos |
|---|---|
| Scraping | `web`, `crawl-links`, `crawl-link`, `run-links` |
| Pipeline | `discover`, `fetch`, `extract`, `render`, `convert`, `validate`, `check-links`, `rewrite-links`, `export` |
| Corridas | `run`, `list`, `status`, `top`, `logs`, `diff`, `cancel`, `canary` |
| API / infra | `serve`, `worker`, `resolve-version`, `version` |
| Utilidades | `init`, `menu`, `parse-links`, `paths`, `new-adapter`, `prune-errors` |

Referencia completa: `docs/cli.md`.

## Pasar una web a un solo .md

```bash
uv run docscraper web https://ejemplo.com
```

Sirve para cualquier sitio. Escribe un unico archivo, `out/web/<sitio>.md`, con
indice y con los enlaces internos apuntando a su seccion.

- `-o archivo.md`: cambia el archivo de salida.
- `--only-page`: convierte solo esa pagina, sin seguir enlaces.
- `-n 50`: maximo de paginas (nunca mas de 2000).
- `-c 8`: paginas en paralelo (4 por defecto).
- `--json`: termina con una linea JSON con el resultado.

Para documentacion que quieras exportar a Notion, Obsidian o AppFlowy usa
`crawl-links`, que guarda un archivo por pagina.

## Rastrear un sitio completo

```bash
uv run docscraper crawl-links https://docs.rs/serde -o ./out/serde -t serde \
  --layout hierarchical --bundle --save-lists
```

- `--layout`: `hierarchical`, `flat`, `by-section`, `numbered`, `nested`.
- `--bundle`: genera `combined.md` con TOC y anclas.
- `--save-lists`: guarda el inventario en `discovered/`.
- `--no-mermaid-tables`: desactiva tablas Mermaid.
- `--no-dedupe`: conserva paginas duplicadas.

Salida: `out/serde/` con `plan.md`, `crawl.log`, `crawl.ndjson`, `summary.md`,
`summary.json` y el corpus.

## Procesar una lista de URLs

```bash
uv run docscraper run-links urls.txt -t demo -o ./out \
  --db-path ./out/.data/docscraper.sqlite
```

Varias fuentes y stdin:

```bash
uv run docscraper run-links lista1.txt lista2.txt https://ejemplo.com/docs -t demo
cat urls.txt | uv run docscraper run-links - -t demo
```

- Con `--tech adhoc` (default): `out/adhoc/<run_id>/<slug>.md`.
- Con `--tech demo`: `out/demo/adhoc/<ruta-url>/index.md`.
- Log: `out/runs/<run_id>/log.txt`.

## Pipeline por etapas

Techs configurados en `configs/sites/*.yaml`:

```bash
uv run docscraper run actix --version 4.0 --stages discover,fetch,convert,validate
```

Opciones utiles:

| Opcion | Efecto |
|---|---|
| `--force` | Reprocesa aunque el hash no cambie |
| `--limit N` | Maximo de paginas |
| `--idempotency-key K` | Deduplica runs |
| `--recover` | Re-encola etapas incompletas |
| `-V/--version` | Version concreta (obligatoria) |

## Validar calidad

```bash
uv run docscraper validate demo --version adhoc \
  --db-path ./out/.data/docscraper.sqlite
```

Salida: `total`, `ok`, `suspicious`, `failed`, `duplicates`,
`skipped_no_markdown`. Solo `failed` devuelve codigo 1.

- `SUSPICIOUS` es advertencia.
- `SingleH1Validator` ignora `#` dentro de bloques cercados.
- `DUPLICATE` no tiene `.md`; se conserva la primera pagina.

## Exportar

ZIP para Notion (offline):

```bash
uv run docscraper export react --version 1.0 --target notion-zip --out react.zip
```

API de Notion (online):

```bash
export DOCSCRAPER_NOTION_TOKEN="secret_..."
export DOCSCRAPER_NOTION_PARENT_PAGE_ID="0000000000000000000000000000dead"

uv run docscraper serve --port 8080
uv run docscraper worker --max-jobs 1

curl -sS -X POST http://127.0.0.1:8080/v1/export/notion \
  -H "Authorization: Bearer ${DOCSCRAPER_API_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"tech":"react","version":"1.0"}'
```

Detalle: `docs/notion-setup.md`.

Obsidian y AppFlowy:

```bash
export DOCSCRAPER_OBSIDIAN_VAULT_PATH="$HOME/Obsidian/MiVault"
uv run docscraper export emdash --version adhoc --target obsidian
uv run docscraper export emdash --version adhoc --target appflowy --out emdash.appflowy.zip
```

Obsidian escribe en el vault (notas con nombre unico, `_MOC.md`, enlaces
relativos y `--prune` opcional); AppFlowy genera un ZIP/carpeta para
**Import > Markdown** con el frontmatter eliminado.
Detalle: [Exportar a Notion, Obsidian y AppFlowy](export-targets.md).

## API y workers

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

Consultar:

```bash
curl -sS http://127.0.0.1:8080/v1/runs/<run_id> \
  -H "Authorization: Bearer ${DOCSCRAPER_API_TOKEN}"
```

SSE:

```bash
curl -N http://127.0.0.1:8080/v1/runs/<run_id>/events \
  -H "Authorization: Bearer ${DOCSCRAPER_API_TOKEN}"
```

Salud:

```bash
curl -fsS http://127.0.0.1:8080/health
curl -fsS http://127.0.0.1:8080/ready
```

## Monitorear

```bash
uv run docscraper top                 # dashboard en vivo
uv run docscraper top --once          # snapshot
uv run docscraper list --limit 5
uv run docscraper status <run_id>
uv run docscraper logs <run_id>
uv run docscraper diff <run_a> <run_b>
uv run docscraper cancel <run_id>
```

## Calidad y deduplicacion

- `run-links` y `crawl-links` deduplican por cuerpo Markdown identico.
- El alias queda `DUPLICATE` sin `.md`.
- `--no-dedupe` conserva todos los archivos.
- Un corpus viejo con duplicados se puede reprocesar; `validate` reporta
  `duplicates` sin borrar nada.

## Limpieza de muestras de error

```bash
uv run docscraper prune-errors --days 30          # dry-run
uv run docscraper prune-errors --days 30 --apply  # borra
```

Elimina muestras expiradas y fingerprints huerfanos, y pone
`errors.sample_path = NULL` antes de borrar.