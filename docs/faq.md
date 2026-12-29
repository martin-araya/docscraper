# FAQ

## Que es docscraper?

Un pipeline que descubre, descarga, extrae y convierte documentacion tecnica en
Markdown, la valida, la organiza y la exporta a Notion, Obsidian o AppFlowy.
Incluye una app de terminal, CLI, API y workers.

## Como abro la app?

Ejecuta `docscraper init`, o `uv run docscraper init` desde `backend/`. La
guia esta en [La app](app.md).

## Necesito Rust?

No. El conversor por defecto es Python. Rust es opcional y mas rapido:

```bash
uv sync --extra rust
export DOCSCRAPER_CONVERT_BACKEND=rust   # o auto
```

Si el wheel Rust no esta, la app cae a Python automaticamente.

## Necesito Chromium/Playwright?

Solo para paginas que cargan contenido con JavaScript. Si no las usas, no hace
falta. Si las necesitas:

```bash
uv run playwright install chromium
```

## Necesito internet?

Para descargar documentacion, si. Para instalar y verificar el nucleo, no:

```bash
uv run docscraper --version
uv run docscraper paths
uv run pytest tests/unit tests/api -q
```

La exportacion a Notion por API requiere internet; el ZIP es offline.

## Donde escribe los archivos?

Depende del comando. Ejecuta:

```bash
uv run docscraper paths
```

Regla: `-o` cambia la salida; `--db-path` cambia la DB. La DB por defecto es
`./.data/docscraper.sqlite`.

## Puedo pasar una web entera a un solo archivo?

Si. En la app, modo **Web a .md** (`2`). Por comandos:

```bash
uv run docscraper web https://ejemplo.com
```

Deja todo en `out/web/<sitio>.md`. Detalles en
[La app](app.md#pasar-una-web-a-un-solo-md).

## Puedo procesar una lista de URLs?

Si:

```bash
uv run docscraper run-links urls.txt -t demo -o ./out \
  --db-path ./out/.data/docscraper.sqlite
```

Acepta varios archivos, URLs sueltas y `-` para stdin.

## Respeta robots.txt?

Si. Un `robots.txt` ausente (404) se interpreta como sin restricciones. Los
hosts bloqueados se omiten y quedan diagnosticados como `ROBOTS`.

## Por que exige `--version`?

Para evitar mezclar corpus de versiones distintas. Es obligatorio en `run`,
`fetch`, `convert` y `validate`. En `run-links` el default es `adhoc`.

## Por que algunas paginas son DUPLICATE?

El contenido Markdown es identico a otra pagina. Se conserva la primera y el
alias queda sin `.md`. Usa `--no-dedupe` para conservarlas todas.

## Que significa SUSPICIOUS?

Una advertencia de calidad (H1 unico, longitud, ratio texto/HTML). No cuenta
como fallo; solo `FAILED` devuelve codigo 1.

## Como exporto a Notion?

Dos rutas:

- ZIP offline: `export ... --target notion-zip --out archivo.zip`.
- API: configura token/pagina padre y `POST /v1/export/notion`.

Detalle: `backend/docs/notion-setup.md`.

## Hay API?

Si, Robyn:

```bash
uv run docscraper serve --host 127.0.0.1 --port 8080
uv run docscraper worker --concurrency 4
```

La API solo encola/consulta/transmite; el scraping corre en workers.

## Puedo usarlo sin instalar Python?

Si, con Docker:

```bash
cd backend
cp .env.example .env
docker compose up -d --build
```

## Funciona en Windows?

Si. Usa PowerShell y `uv` o Docker. Los instaladores estan en
`backend/scripts/install.ps1`. Evita rutas con caracteres raros; usa `uv run
docscraper ...` dentro de `backend/`.

## Como actualizo?

```bash
cd backend
uv sync
# o si lo instalaste global:
uv tool install --force /ruta/a/docscraper/backend
# o con Homebrew:
brew update && brew upgrade docscraper
```

## Como limpio?

```bash
uv run docscraper prune-errors --days 30 --apply   # muestras de error
just clean                                         # caches (borra .venv)
```

Si usas `just clean`, vuelve a ejecutar `uv sync`.

## Donde estan los logs?

- `<output_dir>/runs/<run_id>/log.txt`
- `<output_dir>/runs/<run_id>/log.ndjson`
- `uv run docscraper logs <run_id>`

## Como veo el progreso?

En la app, en **Corridas** (`5`). Por comandos:

```bash
uv run docscraper top
uv run docscraper top --once
uv run docscraper status <run_id>
```

O por API: `GET /v1/runs/<id>/progress` y `GET /v1/runs/<id>/events`.

## Mi worker no procesa. Que reviso?

1. API y worker deben usar la misma DB y el mismo `out/`.
2. `docker compose ps` debe mostrar `api` healthy y `worker` running.
3. `uv run docscraper paths` en ambos entornos.
4. Revisa `logs` del worker.

## Los tests de integracion fallan, es grave?

No necesariamente: pueden requerir red, navegador o servicios. La garantia
offline es:

```bash
uv run pytest tests/unit tests/api -q
```

## Que licencia tiene?

Gratis para uso no comercial, con la licencia PolyForm Noncommercial 1.0.0: ver
[LICENSE](https://github.com/martin-araya/docscraper/blob/dev/LICENSE). El uso comercial, incluido el interno de una empresa,
necesita una licencia de pago: ver [COMMERCIAL.md](https://github.com/martin-araya/docscraper/blob/dev/COMMERCIAL.md) o escribe a
<martin@tehuti.cl>.

La version 0.1.0 se publico con Apache License 2.0 y conserva esa licencia.

## Puedo usarlo en mi empresa?

Si, con una licencia comercial. Escribe a <martin@tehuti.cl>.