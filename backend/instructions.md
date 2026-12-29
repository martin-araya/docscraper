# Manual de uso de docscraper

Guía práctica para usar la app de terminal y los comandos sin depender de un
agente. La referencia exacta de cada opción está en [docs/cli.md](docs/cli.md);
las rutas, en [docs/paths.md](docs/paths.md); la semántica de calidad, en
[docs/quality.md](docs/quality.md).

## 1. Instalación

Elige una opción.

**Desde el repositorio** (macOS, Linux y Windows):

```bash
cd backend
uv sync
uv run docscraper init
```

**Comando global**, para usarlo desde cualquier carpeta:

```bash
cd backend
./scripts/install.sh        # Windows: .\scripts\install.ps1
docscraper init
```

Es una copia del código: vuelve a ejecutar el instalador para actualizarla. Se
quita con `uv tool uninstall docscraper`.

**Homebrew** (macOS y Linux):

```bash
brew tap martin-araya/docscraper https://github.com/martin-araya/docscraper.git
brew trust --formula martin-araya/docscraper/docscraper   # Homebrew 7 o posterior
brew install docscraper
docscraper init
```

- La primera apertura puede tardar varios segundos; las siguientes son inmediatas.
- Homebrew puede cambiar la versión de `openssl@3`.
- Actualizar: `brew update && brew upgrade docscraper`. Quitar:
  `brew uninstall docscraper`.

Certificados y redes corporativas: [docs/installation.md](docs/installation.md).

En las recetas se escribe `uv run docscraper ...` desde `backend/`. Si instalaste
el comando, escribe solo `docscraper ...`.

## 2. La app de terminal

```bash
docscraper init
```

`docscrapper init`, `docscraper menu` y `docscraper` sin argumentos hacen lo
mismo. Necesita una terminal interactiva; en scripts usa los comandos.

| Tecla | Modo | Para qué | Comandos equivalentes |
|---|---|---|---|
| `1` | Rastrear | Descargar una documentación completa | `crawl-links` |
| `2` | Web a .md | Escanear cualquier sitio web y dejarlo en un solo archivo | `web` |
| `3` | Lista URLs | Convertir solo las páginas que indiques | `run-links` |
| `4` | Pipeline | Ejecutar por etapas una tecnología configurada | `run` |
| `5` | Corridas | Historial, progreso, errores y registro; cancelar | `list`, `status`, `top`, `logs`, `cancel` |
| `6` | Corpus | Leer, validar y exportar | `validate`, `export` |
| `7` | Sistema | Rutas, API, workers y navegador | `paths`, `serve`, `worker` |

`Enter` entra en el modo, `Tab` cambia de campo, `Esc` vuelve al menú, `?`
muestra la ayuda y `q` sale. Si una tecla se escribe en un campo, pulsa `Esc`
antes.

### Prueba rápida

1. Pulsa `1` y `Enter`, y escribe `https://docs.astral.sh/uv/`.
2. Pulsa `Tab` dos veces y escribe `5` en **Máx. páginas**.
3. Pulsa `Tab` hasta **Iniciar** y luego `Enter`.
4. Pulsa `Esc` y `5` para ver la corrida, y `Esc` y `6` para leer las páginas.

### Dónde trabaja

Si la carpeta actual contiene `configs/sites` o `.data`, la app trabaja ahí. En
cualquier otra usa `~/docscraper`. **Sistema** muestra las rutas; para los
comandos, ejecuta `docscraper paths`.

## 3. Recetas

### Receta 1 — Rastrear una documentación completa

```bash
uv run docscraper crawl-links https://react.dev/reference \
  -o ./out/react -t react
```

Artefactos en `out/react/`: `plan.md`, `crawl.log`, `crawl.ndjson`,
`summary.md`, `summary.json`, `discovered/` y los `.md`. Añade `--bundle` para
`combined.md`.

El rastreo queda en el historial con la versión `crawl`:

```bash
uv run docscraper list
uv run docscraper validate react --version crawl
uv run docscraper cancel <run_id>      # mientras está en marcha
```

Variantes:

```bash
# Layout plano y límite de 50 páginas
uv run docscraper crawl-links https://actix.rs/docs/ -o ./out/actix \
  --layout flat --limit 50
```

### Receta 1b — Pasar una web a un solo .md

```bash
uv run docscraper web https://ejemplo.com                 # todo el sitio
uv run docscraper web https://ejemplo.com/blog -n 50      # solo /blog, 50 páginas
uv run docscraper web https://ejemplo.com/post --only-page -o post.md
```

Escribe un único archivo, por defecto `out/web/<sitio>.md`. El registro queda
aparte, en `.data/web/<sitio>/crawl.log`. Con `--json`, la última línea de la
salida describe el resultado. Sale con código 1 si no pudo leer ninguna página.

### Receta 2 — Procesar una lista de URLs

```bash
uv run docscraper run-links ../lista.txt -t transbank \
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
uv run docscraper parse-links ../lista.txt --validate --json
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

### Receta 6 — Exportar a Notion, Obsidian o AppFlowy

```bash
uv run docscraper export react --version 19.0 --target notion-zip --out react.zip
uv run docscraper export react --version 19.0 --target obsidian --vault ~/Obsidian/MiVault
uv run docscraper export react --version 19.0 --target appflowy --out react.appflowy.zip
```

Para la API de Notion, configura `DOCSCRAPER_NOTION_TOKEN` y
`DOCSCRAPER_NOTION_PARENT_PAGE_ID`; los pasos están en
[docs/notion-setup.md](docs/notion-setup.md).

### Receta 7 — Monitorizar

```bash
uv run docscraper top
uv run docscraper logs <run_id> -f
```

En la app, el modo **Corridas** (`5`) muestra lo mismo.

`logs` busca en `<output_dir>/runs/<run_id>/log.txt` y, si es un rastreo, en su
`crawl.log`. Si usaste un `-o` que no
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
| `DOCSCRAPER_NOTION_TOKEN` | Token de Notion | — |
| `DOCSCRAPER_NOTION_PARENT_PAGE_ID` | Página de Notion donde se exporta | — |
| `DOCSCRAPER_OBSIDIAN_VAULT_PATH` | Vault de Obsidian | — |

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

**La app no muestra mis corridas.**
La abriste en otra carpeta. Compara la ruta de **Sistema** con la de tu proyecto.

**Homebrew dice `Refusing to load formula ... from untrusted tap`.**
Ejecuta `brew trust --formula martin-araya/docscraper/docscraper`.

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
