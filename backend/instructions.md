# Manual de uso de docscraper

Guía práctica para operar el CLI sin depender de un agente. La referencia exacta
de cada flag está en [docs/cli.md](docs/cli.md); las rutas, en
[docs/paths.md](docs/paths.md); la semántica de calidad, en
[docs/quality.md](docs/quality.md).

## 1. Instalación rápida

**macOS / Linux**

```bash
cd backend
uv sync
uv run docscraper --help
```

**Windows (PowerShell)**

```powershell
cd backend
uv sync
uv run docscraper --help
```

Si quieres el comando global y los certificados del sistema, sigue
[docs/installation.md](docs/installation.md).

Antes de cualquier receta:

```bash
uv run docscraper paths
```

Eso muestra la DB, `output_dir`, logs y configs resueltos.

## 2. Asistente interactivo

```bash
uv run docscraper
```

Opciones del menú:

1. Rastrear documentación (`crawl-links`).
2. Ingesta ad-hoc (`run-links`).
3. Inspeccionar enlaces o un sitemap (`parse-links`/`discover`). Solo imprime;
   para guardar inventario usa `crawl-links --save-lists`.
4. Convertir HTML ya descargado (`convert`).
5. Exportar a Notion (`export`).
6. Monitor de carga (`top`).
7. Ver o seguir logs (`logs`).
8. Diagnóstico del sistema (`paths`/configuración).

El menú solo aparece si la salida es una TTY; en scripts usa los comandos
directos.

## 3. Recetas

### Receta 1 — Rastrear una documentación completa

```bash
uv run docscraper crawl-links https://react.dev/reference \
  -o ./out/react -t react
```

Artefactos en `out/react/`: `plan.md`, `crawl.log`, `crawl.ndjson`,
`summary.md`, `summary.json`, `discovered/` y los `.md`. Añade `--bundle` para
`combined.md`.

Variantes:

```bash
# Layout plano y límite de 50 páginas
uv run docscraper crawl-links https://actix.rs/docs/ -o ./out/actix \
  --layout flat --limit 50
```

### Receta 2 — Procesar una lista de URLs

```bash
uv run docscraper run-links lista.txt -t transbank \
  -o ./out \
  --db-path ./out/transbank/.data/docscraper.sqlite
```

- Salida con `-t transbank`: `out/transbank/adhoc/<ruta-url>/index.md`.
- Salida con `-t adhoc`: `out/adhoc/<run_id>/<slug>.md` (layout plano por run).
- Log: `<output_dir>/runs/<run_id>/log.txt`.
- `--tech` etiqueta el corpus y, si no es `adhoc`, añade `<tech>/` a la ruta.
- `--db-path` es independiente de `-o`; si lo omites, la DB queda en
  `./.data/docscraper.sqlite`.

Varias fuentes:

```bash
uv run docscraper run-links lista1.txt lista2.txt https://ejemplo.com/docs -t demo
```

Stdin:

```bash
cat urls.txt | uv run docscraper run-links - -t demo
```

Los marcadores `[tech=...]` de una línea se parsean, pero **no** cambian el tech
del run; usa `--tech` para el conjunto.

### Receta 3 — Descubrir y validar enlaces

```bash
uv run docscraper parse-links lista.txt --validate --json
```

`--validate` hace HEAD (con fallback GET en 405/501) y reporta
`{"status": 200, "ok": true}` o el error. Un 404 es `ok:false`, no una excepción.

### Receta 4 — Convertir HTML ya descargado

```bash
uv run docscraper convert react --version 19.0 \
  --source ./out/react/19.0
```

`--version` es obligatorio. Si no hay filas en la DB, el comando camina el árbol
y usa una URL sintética.

### Receta 5 — Validar calidad

```bash
uv run docscraper validate transbank --version adhoc \
  --db-path ./out/transbank/.data/docscraper.sqlite
```

Salida:

```text
total=9 ok=8 suspicious=1 failed=0 duplicates=1 skipped_no_markdown=0
```

- `suspicious` no hace fallar el comando.
- `duplicates` cuenta aliases sin `.md` o cuerpos idénticos.
- Sin `--version`: error `--version is required` y lista de versiones.
- Con una versión inexistente: `no_pages` y `available_versions`.

### Receta 6 — Exportar a Notion

```bash
uv run docscraper export react --version 19.0 --target notion-zip --out react.zip
```

Para la API de Notion, configura `NOTION_API_KEY`/`DOCSCRAPER_NOTION_API_KEY` y
`DOCSCRAPER_NOTION_DATABASE_ID`; consulta `.env.example`.

### Receta 7 — Monitorizar

```bash
uv run docscraper top
uv run docscraper logs <run_id> -f
```

`logs` busca en `<output_dir>/runs/<run_id>/log.txt`. Si usaste un `-o` que no
está en el entorno, pasa `-o` o la ruta completa.

## 4. Variables de entorno

| Variable | Efecto | Default |
|---|---|---|
| `DOCSCRAPER_OUTPUT_DIR` | Carpeta base de salida | `./out` |
| `DOCSCRAPER_DATA_DIR` | Datos auxiliares | `./.data` |
| `DOCSCRAPER_DB_PATH` | Ruta SQLite | `./.data/docscraper.sqlite` |
| `DOCSCRAPER_CONFIG_DIR` | Configs de sitios | `./configs` |
| `DOCSCRAPER_ERROR_SAMPLES_DIR` | Muestras de error | `./out/_errors` |
| `DOCSCRAPER_HTTP_CONCURRENT_PER_HOST` | Conexiones por host | `4` |
| `DOCSCRAPER_HTTP_TIMEOUT_SECONDS` | Timeout HTTP | `30` |
| `DOCSCRAPER_CRAWL_DELAY_DEFAULT_SECONDS` | Delay entre requests | `1.0` |
| `DOCSCRAPER_ROBOTS_CACHE_SECONDS` | TTL de robots.txt | `3600` |
| `DOCSCRAPER_CONVERT_BACKEND` | Backend de conversión | `python` |
| `DOCSCRAPER_LOG_LEVEL` | Nivel de log | `INFO` |
| `DOCSCRAPER_CORS_ORIGINS` | Orígenes CORS de la API | localhost |
| `NOTION_API_KEY` | Token de Notion | — |
| `DOCSCRAPER_NOTION_DATABASE_ID` | DB destino de Notion | — |

Lista completa y comentada: [`.env.example`](.env.example).

## 5. Calidad: qué significan los veredictos

| Estado | Efecto |
|---|---|
| `OK` | Archivo válido |
| `SUSPICIOUS` | Advertencia; el archivo se conserva y no falla el run |
| `FAILED` | Error; `validate` sale 1 |
| `DUPLICATE` | Alias sin `.md` (dedupe) |
| `SKIPPED` | 304 o ya convertido |

`SingleH1Validator` ignora fences, así que `# comentario` dentro de un bloque
`bash`/`http` no cuenta como H1. `host-to-host` tiene dos H1 reales y sigue
marcado `SUSPICIOUS`.

## 6. FAQ

**¿Dónde están los archivos?**
`docscraper paths`, `docscraper list` y `docscraper status <run_id>`. Para
`run-links`, mira `<output_dir>/adhoc/<run_id>/` si usaste `--tech adhoc`, o
`<output_dir>/<tech>/adhoc/` si usaste un tech concreto. Para `crawl-links`,
`<output_dir>/<root_folder_name>/`.

**¿Por qué no aparece un `.md` de una URL?**
Puede ser un duplicado de contenido: revisa `duplicate_count`,
`duplicate_urls` y `status` en la DB. Usa `--no-dedupe` si quieres conservarlo.

**¿Por qué `/referencia/` da 404 y `/referencia` funciona?**
La normalización quita la barra final. No hay flag para preservarla; es una
limitación documentada.

**¿Y si el sitio no tiene `robots.txt`?**
Se trata como permitido (404). Si hay `Disallow`, el host se omite con
diagnóstico `ROBOTS`.

**`validate` dice `--version is required`.**
Es obligatorio desde la corrección del 2026-11-30. Pasa `--version adhoc` para
corridas ad-hoc.

**¿Cómo regenerar la documentación del CLI?**
`just docs`; `docs/cli.md` es generado. `just docs-check` falla si está
desincronizado.
