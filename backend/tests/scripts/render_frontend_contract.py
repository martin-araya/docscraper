"""Render ``docs/frontend-contract.md`` (Fase 45; hardened in Fase 50).

Auto-generates the frontend handoff document from:

* the live :class:`docscraper.core.config.Settings` (envs, CORS, ports);
* :func:`docscraper.api.introspect.introspect_routes` (route catalog);
* the OpenAPI snapshot at ``tests/snapshots/openapi.json`` (info,
  components, security scheme);
* the static screen-to-endpoint mapping in :data:`SCREENS`;
* ``pyproject.toml`` for the docscraper version.

The document is the source of truth for the Next.js 16 / Tailwind 4 /
shadcn client team. Every ``bash`` fenced block under the
"Examples" appendix is parsed and executed by the
``tests/integration/contract`` suite against a real Robyn server
using a real ``bash`` subprocess (and ``zsh`` when available),
so the examples in this file MUST work when copied verbatim into
a terminal (Fase 50 acceptance criteria).

Usage::

    python tests/scripts/render_frontend_contract.py            # writes docs/frontend-contract.md
    python tests/scripts/render_frontend_contract.py --stdout   # print to stdout
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from docscraper.api import create_app
from docscraper.api.introspect import introspect_routes
from docscraper.core.config import Settings, load_settings

REPO = Path(__file__).resolve().parent.parent.parent
SNAPSHOT = REPO / "tests" / "snapshots" / "openapi.json"
DOCS_OPENAPI = REPO / "docs" / "openapi.json"
OUTPUT = REPO / "docs" / "frontend-contract.md"


@dataclass(frozen=True)
class Screen:
    """A frontend screen and the endpoints it consumes.

    ``method`` is uppercase (``GET``/``POST``/...). ``path`` may
    contain ``{param}`` placeholders that the test substitutes with
    values from the fixture.
    """

    name: str
    method: str
    path: str
    auth: str  # "bearer" | "stream" | "public"
    note: str = ""


#: The static screen catalog. Keep in sync with the design notes in
#: ``docs/frontend-contract.md`` (Fase 45). The contract test
#: verifies that every non-infrastructure route in the inventory
#: appears here.
SCREENS: tuple[Screen, ...] = (
    # --- health & meta (public-ish) ---
    Screen("Health probe", "GET", "/health", "public", "liveness"),
    Screen("Readiness probe", "GET", "/ready", "public", "readiness (DB + workers)"),
    Screen(
        "Service version", "GET", "/v1/meta/version", "bearer", "name/version/commit/python/robyn"
    ),
    Screen(
        "Service config (redacted)", "GET", "/v1/meta/config", "bearer", "non-sensitive Settings"
    ),
    Screen("Route inventory", "GET", "/v1/meta/routes", "bearer", "full catalog incl. infra"),
    Screen("Service topology", "GET", "/v1/meta/services", "bearer", "URLs/ports/CORS/workers"),
    Screen(
        "Service load",
        "GET",
        "/v1/service/load",
        "bearer",
        "paginas/jobs/runs counters for the dashboard",
    ),
    # --- sites (read-only) ---
    Screen("List sites", "GET", "/v1/sites", "bearer", "all configured techs"),
    Screen("Site detail", "GET", "/v1/sites/{tech}", "bearer", "single SiteConfig"),
    # --- runs ---
    Screen("Create run", "POST", "/v1/runs", "bearer", "Idempotency-Key supported; 202"),
    Screen(
        "Create ad-hoc links run",
        "POST",
        "/v1/runs/links",
        "bearer",
        "direct URL list; 202 accepted",
    ),
    Screen(
        "Upload links file",
        "POST",
        "/v1/runs/upload-links",
        "bearer",
        "multipart .txt/.md upload; 202 accepted",
    ),
    Screen(
        "Compute crawl plan",
        "POST",
        "/v1/crawl/plan",
        "bearer",
        "compute crawl plan preview with sections",
    ),
    Screen(
        "Create crawl run",
        "POST",
        "/v1/runs/crawl",
        "bearer",
        "enqueued crawl plan run execution; 202 accepted",
    ),
    Screen("List runs", "GET", "/v1/runs", "bearer", "keyset pagination"),
    Screen("Run detail", "GET", "/v1/runs/{run_id}", "bearer", "full Run + counters"),
    Screen(
        "Run real-time progress",
        "GET",
        "/v1/runs/{run_id}/progress",
        "bearer",
        "live progress percentage, speed, ETA, and stage breakdown",
    ),
    Screen(
        "Run execution log", "GET", "/v1/runs/{run_id}/log", "bearer", "plain text log download"
    ),
    Screen(
        "Run structured logs",
        "GET",
        "/v1/runs/{run_id}/log/structured",
        "bearer",
        "paginated structured log entries with filtering",
    ),
    Screen(
        "Run summary report",
        "GET",
        "/v1/runs/{run_id}/summary",
        "bearer",
        "run summary markdown and KPI statistics",
    ),
    Screen(
        "Run crawl plan",
        "GET",
        "/v1/runs/{run_id}/plan",
        "bearer",
        "persisted crawl plan markdown and JSON breakdown",
    ),
    Screen(
        "Run log stream",
        "GET",
        "/v1/runs/{run_id}/log/stream",
        "stream",
        "live streaming log",
    ),
    Screen(
        "Run failure diagnostics",
        "GET",
        "/v1/runs/{run_id}/diagnostics",
        "bearer",
        "structured JSON failures summary",
    ),
    Screen("Cancel run", "POST", "/v1/runs/{run_id}/cancel", "bearer", "409 if already terminal"),
    Screen(
        "Run events (SSE)",
        "GET",
        "/v1/runs/{run_id}/events",
        "stream",
        "Last-Event-ID resume; heartbeat",
    ),
    # --- corpus / pages ---
    Screen(
        "Download corpus (ZIP)",
        "GET",
        "/v1/corpus/{tech}/{version}",
        "bearer",
        "streaming, 404 if empty",
    ),
    Screen("List pages", "GET", "/v1/pages", "bearer", "filters: tech/version/status/q"),
    Screen(
        "Page detail (MD + frontmatter)",
        "GET",
        "/v1/pages/{page_id}",
        "bearer",
        "renders frontmatter",
    ),
    Screen(
        "Notion ZIP download",
        "GET",
        "/v1/export/notion-zip/{tech}/{version}",
        "bearer",
        "Notion import-ready",
    ),
    Screen(
        "Obsidian ZIP download",
        "GET",
        "/v1/export/obsidian-zip/{tech}/{version}",
        "bearer",
        "vault-ready Markdown tree",
    ),
    Screen(
        "AppFlowy ZIP download",
        "GET",
        "/v1/export/appflowy-zip/{tech}/{version}",
        "bearer",
        "Import > Markdown tree",
    ),
    # --- diff / quality ---
    Screen("Diff runs", "GET", "/v1/diff", "bearer", "?a=RUN_A&b=RUN_B"),
    Screen("Quality report", "GET", "/v1/quality/{run_id}", "bearer", "summary + per-status list"),
    # --- errors ---
    Screen("List errors", "GET", "/v1/errors", "bearer", "filtros + cursor; status/category/stage"),
    Screen("Error detail", "GET", "/v1/errors/{error_id}", "bearer", "occurrences + sample link"),
    Screen("Update error", "PATCH", "/v1/errors/{error_id}", "bearer", "status + note"),
    Screen("Error stats", "GET", "/v1/errors/stats", "bearer", "by category/stage/tech/severity"),
    Screen(
        "Export errors NDJSON", "GET", "/v1/errors/export.ndjson", "bearer", "StreamingResponse"
    ),
    Screen("Errors SSE", "GET", "/v1/errors/stream", "bearer", "live new errors"),
    Screen(
        "Download error sample", "GET", "/v1/errors/{error_id}/sample", "bearer", "redacted HTML/MD"
    ),
    Screen(
        "Promote error sample to fixture",
        "POST",
        "/v1/errors/{error_id}/promote-fixture",
        "bearer",
        "writes test fixture",
    ),
    Screen(
        "Report client error", "POST", "/v1/errors/client", "bearer", "from frontend; rate-limited"
    ),
    # --- audit ---
    Screen(
        "Audit sitemap", "GET", "/v1/audit/sitemap/{tech}/{version}", "bearer", "tree with status"
    ),
    Screen(
        "Audit coverage",
        "GET",
        "/v1/audit/coverage/{tech}/{version}",
        "bearer",
        "discovered vs scraped",
    ),
    Screen("Audit selectors", "GET", "/v1/audit/selectors/{tech}", "bearer", "hit rate by adapter"),
    Screen("Audit links (run)", "GET", "/v1/audit/links/{run_id}", "bearer", "broken + anchors"),
    Screen(
        "Audit external links",
        "GET",
        "/v1/audit/links-external/{run_id}",
        "bearer",
        "head/get results",
    ),
    Screen(
        "Audit links stream",
        "GET",
        "/v1/audit/links-external/{run_id}/stream",
        "bearer",
        "SSE of checks",
    ),
    Screen("Start audit scan", "POST", "/v1/audit/scan", "bearer", "enqueues link scan; 202"),
    # --- notion export ---
    Screen(
        "Start Notion export", "POST", "/v1/export/notion", "bearer", "202; idempotency_key in body"
    ),
    Screen("Notion export status", "GET", "/v1/export/notion/{run_id}/status", "bearer", "summary"),
    Screen(
        "Notion export cancel",
        "POST",
        "/v1/export/notion/{run_id}/cancel",
        "bearer",
        "stop in-flight",
    ),
    Screen(
        "Notion export events (SSE)",
        "GET",
        "/v1/export/notion/{run_id}/events",
        "stream",
        "Last-Event-ID",
    ),
    # --- auth ---
    Screen(
        "Mint stream token",
        "POST",
        "/v1/auth/stream-token",
        "bearer",
        "returns {token, expires_at}",
    ),
    # --- OpenAPI infra ---
    Screen(
        "OpenAPI spec", "GET", "/openapi.json", "public", "JSON; consumed by openapi-typescript"
    ),
    Screen("Swagger UI", "GET", "/docs", "public", "interactive docs"),
)


def _git_commit() -> str:
    try:
        return (
            subprocess.check_output(
                ["git", "rev-parse", "--short", "HEAD"],
                stderr=subprocess.DEVNULL,
                timeout=1.0,
                cwd=str(REPO),
            )
            .decode("utf-8", errors="replace")
            .strip()
        )
    except (subprocess.SubprocessError, FileNotFoundError, OSError):
        return "unknown"


def _package_version() -> str:
    try:
        from importlib.metadata import version

        return version("docscraper")
    except Exception:  # pragma: no cover - importlib failure paths
        return "0.0.0"


def _pyproject_version() -> str:
    """Read the version pin from ``pyproject.toml`` as a backup."""
    pyproject = REPO / "pyproject.toml"
    if not pyproject.exists():
        return "0.0.1"
    m = re.search(r'^version\s*=\s*"([^"]+)"', pyproject.read_text(), re.MULTILINE)
    return m.group(1) if m else "0.0.1"


def _load_openapi_spec() -> dict[str, Any]:
    if SNAPSHOT.exists():
        try:
            return json.loads(SNAPSHOT.read_text())
        except json.JSONDecodeError:
            pass
    return {}


def _safe_base_url(settings: Settings) -> str:
    return f"http://{settings.api_host}:{settings.api_port}"


def _env_table(settings: Settings) -> str:
    base = _safe_base_url(settings)
    rows: list[tuple[str, str, str]] = [
        (
            "dev local",
            f"`{base}`",
            str(settings.api_port),
            "frontend on `http://localhost:3000` (default `cors_origins`)",
        ),
        (
            "docker compose",
            "`http://127.0.0.1:8080` (api service bound to loopback)",
            "8080",
            "frontend on host; CORS origin must be added to `DOCSCRAPER_CORS_ORIGINS`",
        ),
        (
            "production",
            "TBD (reverse proxy in front; see Fase 36)",
            "TBD",
            "configurar `DOCSCRAPER_CORS_ORIGINS` y `DOCSCRAPER_API_TOKEN` por env",
        ),
    ]
    out = [
        "| Entorno | `API_BASE_URL` | Puerto | Origen esperado del frontend |",
        "|---------|----------------|--------|------------------------------|",
    ]
    for env, url, port, origin in rows:
        out.append(f"| {env} | {url} | `{port}` | {origin} |")
    return "\n".join(out)


def _client_env_table() -> str:
    return (
        "| Variable | Dónde se obtiene | Notas |\n"
        "|----------|------------------|-------|\n"
        "| `NEXT_PUBLIC_DOCSCRAPER_API_BASE_URL` | `.env.local` del frontend | "
        "única variable que el cliente necesita hardcodear; debe ser el valor de `API_BASE_URL` "
        "de la tabla de entornos. |\n"
        "| `DOCSCRAPER_API_TOKEN` | **NO** se hardcodea en el bundle | "
        "el cliente lo lee en runtime de un endpoint seguro o lo inyecta el proxy; nunca en `NEXT_PUBLIC_*`. |\n"
        "| `stream_token` | `POST /v1/auth/stream-token` | "
        "token efímero (`st_…`) TTL `stream_token_ttl_seconds` (default 60) para consumir SSE. "
        "Fase 48: cada token lleva un `scope` explícito (`run:<id>`, `export:<id>`, "
        "`audit:<id>` o `errors`) y solo se acepta en su endpoint. |"
    )


def _auth_section() -> str:
    return (
        "### Bearer token (REST + JSON)\n"
        "\n"
        "Todas las rutas bajo `/v1/*` (excepto `/v1/auth/stream-token` que requiere bearer para\n"
        "emitir el stream token, y los SSE que aceptan `?token=st_…`) exigen:\n"
        "\n"
        "```\n"
        "Authorization: Bearer $DOCSCRAPER_API_TOKEN\n"
        "```\n"
        "\n"
        "El cliente guarda el token **fuera** del bundle (cookie httpOnly o memoria del servidor de\n"
        "sesiones del frontend). Nunca lo exponga en una variable `NEXT_PUBLIC_*`.\n"
        "\n"
        "### Stream token (SSE) — Fase 48 con scopes\n"
        "\n"
        "`EventSource` del navegador no permite cabeceras; para consumir SSE el cliente\n"
        "sigue este flujo:\n"
        "\n"
        "1. `POST /v1/auth/stream-token` con `Authorization: Bearer …` y **uno de**:\n"
        '   - `{scope: "run:<run_id>"}` para `/v1/runs/{id}/events`\n'
        '   - `{scope: "export:<run_id>"}` para `/v1/export/notion/{id}/events`\n'
        '   - `{scope: "audit:<run_id>"}` para `/v1/audit/links-external/{id}/stream`\n'
        '   - `{scope: "errors"}` para `/v1/errors/stream`\n'
        '   - (atajo legacy) `{run_id: "<run_id>"}` para `run:<run_id>`\n'
        "2. Recibe `{token, scope, expires_at, ttl_seconds}`. El token empieza con `st_`\n"
        "   y está firmado con HMAC-SHA256 sobre `(scope, exp)`.\n"
        "3. Abre el SSE como `GET <endpoint>?token=<token>` o, recomendado,\n"
        "   con `fetch` + `ReadableStream` para poder reintentar sin recargar.\n"
        "\n"
        "El token es de un solo scope; un token `run:abc` no sirve para `errors` ni para\n"
        "`export:abc`. Si expira, vuelve a pedirlo.\n"
    )


def _conventions_section() -> str:
    return (
        "### Envelope de error (`application/problem+json`, RFC 9457)\n"
        "\n"
        "Toda respuesta 4xx/5xx usa el mismo envelope (extensión pragmática con\n"
        "`request_id` top-level):\n"
        "\n"
        "```json\n"
        "{\n"
        '  "type": "about:blank",\n'
        '  "title": "Not Found",\n'
        '  "status": 404,\n'
        '  "detail": "page not found: <id>",\n'
        '  "instance": "/v1/pages/<id>#<request_id>",\n'
        '  "request_id": "<hex>",\n'
        '  "errors": []\n'
        "}\n"
        "```\n"
        "\n"
        "- `status` es el HTTP code.\n"
        "- `request_id` aparece en el header `X-Request-ID` y en los logs estructurados.\n"
        "- `errors[]` se rellena en 422 con un objeto `{loc, msg, type}` por campo.\n"
        "- Con `debug=false` (default) **nunca** se incluye stack trace.\n"
        "\n"
        "### Paginación por cursor (keyset)\n"
        "\n"
        "Los listados aceptan `limit` (≤ `api_pages_max_limit`, default 500) y `after=<cursor>`.\n"
        "La respuesta incluye `next_cursor: <base64>` o `null` cuando no hay más.\n"
        "Estabilidad: cursores son opacos; el orden es por clave monotónica\n"
        "(`(timestamp, id)` o `(id,)`); no paginar con offsets.\n"
        "\n"
        "### Idempotencia\n"
        "\n"
        "- `POST /v1/runs`: header `Idempotency-Key: <uuid>`. Reintentar con la misma\n"
        "  key devuelve la misma respuesta (mismo `run_id`, mismo 202).\n"
        "- `POST /v1/export/notion`: body field `idempotency_key: <uuid>` (mismo\n"
        "  comportamiento, mismo `run_id`).\n"
        "- `POST /v1/audit/scan`: no es idempotente (genera un `audit_id` nuevo).\n"
        "\n"
        "### IDs y fechas\n"
        "\n"
        "- `run_id`, `page_id`, `job_id`, `event_id`, `error_id` son strings.\n"
        "  `run_id` se deriva del timestamp; los demás son ULIDs o UUIDs hex.\n"
        "- Todas las fechas son **ISO-8601 UTC con offset** (ej. `2026-10-11T14:30:00+00:00`).\n"
        "- `limit` es `int`, `q` es `str` (LIKE sobre `title`/`source_url`).\n"
        "\n"
        "### Límites y cortes\n"
        "\n"
        "- `Content-Length` máximo: `api_max_body_bytes` (default 1 MiB). 413 si excede.\n"
        "- Rate limit: `api_rate_limit_per_minute` por token/IP (default 120, 0 desactiva).\n"
        "- 429 con `Retry-After` header en segundos.\n"
        "\n"
        "### Monitoreo de progreso y logs exhaustivos\n"
        "\n"
        "- **Progreso en tiempo real:** `GET /v1/runs/{id}/progress` computa KPIs de ejecución\n"
        "  (`total_pages`, `processed_pages`, `percent`, `speed_pages_per_sec`, `eta_seconds`,\n"
        "  `stages`, `status_counts`, `recent_activity`, `active_tasks`).\n"
        "- **Eventos SSE de progreso:** `GET /v1/runs/{id}/events` emite `event: progress` en vivo\n"
        "  con el payload completo de progreso cada vez que el estado cambia o tras eventos.\n"
        "- **Logs estructurados (NDJSON):** `GET /v1/runs/{id}/log/structured` soporta paginación por\n"
        "  cursor (`cursor=N`), filtros por `stage` (`fetch`, `extract`, `convert`), severidad `level`\n"
        "  (`info`, `warning`, `error`) y búsqueda textual con `q`.\n"
        "- **Diagnósticos y sugerencias:** Las fallas registradas incluyen `category`, `error_type`,\n"
        "  `clean_trace` y `suggested_fix` accionable para ajustar adaptadores de tecnologías.\n"
        "- **Planes de rastreo y resúmenes:** `POST /v1/crawl/plan` (previsualización), `POST /v1/runs/crawl`\n"
        "  (ejecución completa en background), `GET /v1/runs/{id}/summary` (resumen markdown/JSON),\n"
        "  y `GET /v1/runs/{id}/plan` (plan mapeado por secciones).\n"
    )


def _sse_section(settings: Settings) -> str:
    return (
        "### Formato del stream\n"
        "\n"
        "Cada evento es:\n"
        "\n"
        "```\n"
        "id: <cursor-base64>\n"
        "event: <kind>           # run_event | progress | error | audit | notion | end\n"
        "data: { ...JSON... }\n"
        "\n"
        "```\n"
        "\n"
        "El servidor emite `: keepalive\\n\\n` (línea de comentario) cada\n"
        f"`api_sse_heartbeat_seconds` segundos (default {settings.api_sse_heartbeat_seconds:g}).\n"
        "Si pasan 60s sin actividad, el servidor cierra con `event: end`.\n"
        "\n"
        "### Reanudar desde `Last-Event-ID`\n"
        "\n"
        "El cliente guarda el último `id` recibido y lo envía en `Last-Event-ID`\n"
        "(o `?last_event_id=…`) al reconectar. El cursor es base64(`last_seen|id`)\n"
        "y la respuesta continúa desde ahí.\n"
        "\n"
        "### Cliente recomendado: `fetch` + `ReadableStream`\n"
        "\n"
        "```ts\n"
        "const r = await fetch(`${API}/v1/runs/${runId}/events?token=${streamToken}`);\n"
        "const reader = r.body!.getReader();\n"
        "const dec = new TextDecoder();\n"
        "let buf = '';\n"
        "while (true) {\n"
        "  const { value, done } = await reader.read();\n"
        "  if (done) break;\n"
        "  buf += dec.decode(value, { stream: true });\n"
        "  let idx;\n"
        "  while ((idx = buf.indexOf('\\n\\n')) >= 0) {\n"
        "    const evt = buf.slice(0, idx); buf = buf.slice(idx + 2);\n"
        "    // parsea `id:`, `event:`, `data:` y dispatch.\n"
        "  }\n"
        "}\n"
        "```\n"
        "\n"
        "### Descargas en streaming\n"
        "\n"
        "Endpoints que streamean body (`/v1/corpus/...`, `/v1/errors/export.ndjson`):\n"
        "\n"
        "- `Content-Type` define el formato (`application/zip`, `application/x-ndjson`).\n"
        "- `Content-Disposition: attachment; filename=...` para descargas con nombre.\n"
        "- El cliente debe consumir con `ReadableStream` y `Blob` al final; no\n"
        "  cargar todo en memoria si el corpus pesa cientos de MB.\n"
    )


def _screens_section() -> str:
    out: list[str] = [
        "| Pantalla | Método | Ruta | Auth | Notas |",
        "|----------|--------|------|------|-------|",
    ]
    for s in SCREENS:
        auth = {"public": "no", "bearer": "Bearer", "stream": "stream token"}[s.auth]
        note = s.note.replace("|", "\\|")
        out.append(f"| {s.name} | `{s.method}` | `{s.path}` | {auth} | {note} |")
    return "\n".join(out)


def _typescript_section() -> str:
    return (
        "### Generar tipos desde `docs/openapi.json`\n"
        "\n"
        "El backend publica el spec en dos sitios:\n"
        "\n"
        "- `GET /openapi.json` (en runtime).\n"
        "- `docs/openapi.json` (versionado, regenerado por `just docs`).\n"
        "\n"
        "Para el frontend Next.js se recomienda [`openapi-typescript`](https://openapi-ts.dev):\n"
        "\n"
        "```sh\n"
        "# En el repo del frontend:\n"
        "npm i -D openapi-typescript@7\n"
        "npx openapi-typescript ../backend/docs/openapi.json -o src/lib/api/types.ts\n"
        "```\n"
        "\n"
        "El archivo generado se importa como:\n"
        "\n"
        "```ts\n"
        "import type { components } from '@/lib/api/types';\n"
        "type CreateRunRequest = components['schemas']['CreateRunRequest'];\n"
        "type Run = components['schemas']['Run'];\n"
        "```\n"
        "\n"
        "Combinado con un helper tipado sobre `fetch`:\n"
        "\n"
        "```ts\n"
        "async function apiGet<T>(path: string): Promise<T> {\n"
        "  const r = await fetch(`${process.env.NEXT_PUBLIC_DOCSCRAPER_API_BASE_URL}${path}`, {\n"
        "    headers: { Authorization: `Bearer ${token}` },\n"
        "    cache: 'no-store',\n"
        "  });\n"
        "  if (!r.ok) throw await toProblemError(r);\n"
        "  return r.json() as Promise<T>;\n"
        "}\n"
        "```\n"
        "\n"
        "Cuando se regenere el backend (`just docs`), ejecuta de nuevo el comando\n"
        "anterior y commitea el diff de `types.ts`.\n"
    )


def _curl_examples_block() -> str:
    """The fenced ```bash``` blocks that the contract test executes.

    Each block uses ``$API_BASE_URL`` and ``$TOKEN`` placeholders that
    the test substitutes with the live server. Optional
    ``# expect: …`` comments pin assertions:

    * ``status=N`` — expected HTTP status (default 2xx if absent).
    * ``json[key]=present|absent|<value>`` — body field check.
    * ``header[Name]=present|<value>`` — response header check.
    * ``stream=true`` — body must be ``text/event-stream`` and contain
      at least one ``\\n\\n``-delimited event.
    * ``sse_first_event=<kind>`` — first SSE event name (optional).
    """
    return (
        "## Apéndice: ejemplos curl ejecutables\n"
        "\n"
        "> **Cada bloque de esta sección lo ejecuta el test "
        "`tests/integration/contract/test_curl_blocks_execute.py`** "
        "contra un servidor Robyn real (levanta `docscraper serve` con "
        "fixtures en `tmp_path`). Si cambias un endpoint, actualiza el "
        "bloque y la aserción (`# expect: …`); el contract-check "
        "romperá la build.\n"
        "\n"
        "Sustituciones: `$API_BASE_URL`, `$TOKEN` (bearer), "
        "`$RUN_ID` (run de prueba), `$STREAM_TOKEN` (token efímero `run:<id>`), "
        "`$EXPORT_TOKEN` (token efímero `export:<id>` para el SSE de Notion), "
        "`$PAGE_ID` y `$ERROR_ID`.\n"
        "\n"
        "### Health (público)\n"
        "```bash\n"
        "curl -fsS $API_BASE_URL/health\n"
        "# expect: status=200\n"
        "```\n"
        "\n"
        "### Version (bearer)\n"
        "```bash\n"
        "curl -fsS $API_BASE_URL/v1/meta/version \\\n"
        '  -H "Authorization: Bearer $TOKEN"\n'
        "# expect: status=200\n"
        "# expect: json[name]=docscraper\n"
        "```\n"
        "\n"
        "### Services (bearer)\n"
        "```bash\n"
        "curl -fsS $API_BASE_URL/v1/meta/services \\\n"
        '  -H "Authorization: Bearer $TOKEN"\n'
        "# expect: status=200\n"
        "# expect: json[api][docs_url]=present\n"
        "```\n"
        "### Create run (bearer + Idempotency-Key)\n"
        "```bash\n"
        "curl -fsS -X POST $API_BASE_URL/v1/runs \\\n"
        '  -H "Authorization: Bearer $TOKEN" \\\n'
        '  -H "Content-Type: application/json" \\\n'
        '  -H "Idempotency-Key: $(uuidgen)" \\\n'
        '  -d "{\\"tech\\":\\"actix\\",\\"version\\":\\"4.0\\",\\"stages\\":[\\"fetch\\"]}"\n'
        "# expect: status=202\n"
        "# expect: json[run][id]=present\n"
        "```\n"
        "\n"
        "### List runs (bearer)\n"
        "```bash\n"
        'curl -fsS "$API_BASE_URL/v1/runs?limit=5" \\\n'
        '  -H "Authorization: Bearer $TOKEN"\n'
        "# expect: status=200\n"
        "# expect: json[items]=present\n"
        "```\n"
        "\n"
        "### Get run (bearer)\n"
        "```bash\n"
        "curl -fsS $API_BASE_URL/v1/runs/$RUN_ID \\\n"
        '  -H "Authorization: Bearer $TOKEN"\n'
        "# expect: status=200\n"
        "```\n"
        "\n"
        "### Cancel run (bearer)\n"
        "```bash\n"
        "curl -fsS -X POST $API_BASE_URL/v1/runs/$RUN_ID/cancel \\\n"
        '  -H "Authorization: Bearer $TOKEN"\n'
        "# expect: status=200\n"
        "```\n"
        "\n"
        "### Mint stream token (bearer) — Fase 48 scope explícito\n"
        "```bash\n"
        "curl -fsS -X POST $API_BASE_URL/v1/auth/stream-token \\\n"
        '  -H "Authorization: Bearer $TOKEN" \\\n'
        '  -H "Content-Type: application/json" \\\n'
        '  -d "{\\"scope\\":\\"run:$RUN_ID\\"}"\n'
        "# expect: status=200\n"
        "# expect: json[token]=present\n"
        "# expect: json[scope]=present\n"
        "```\n"
        "\n"
        "### Mint export token (bearer) — scope export:<id> para el SSE de Notion\n"
        "```bash\n"
        "curl -fsS -X POST $API_BASE_URL/v1/auth/stream-token \\\n"
        '  -H "Authorization: Bearer $TOKEN" \\\n'
        '  -H "Content-Type: application/json" \\\n'
        '  -d "{\\"scope\\":\\"export:$RUN_ID\\"}"\n'
        "# expect: status=200\n"
        "# expect: json[token]=present\n"
        "# expect: json[scope]=present\n"
        "```\n"
        "\n"
        "### Run events SSE (stream token)\n"
        "```bash\n"
        'curl -fsSN "$API_BASE_URL/v1/runs/$RUN_ID/events?token=$STREAM_TOKEN"\n'
        "# expect: status=200\n"
        "# expect: stream=true\n"
        "```\n"
        "\n"
        "### List pages (bearer)\n"
        "```bash\n"
        'curl -fsS "$API_BASE_URL/v1/pages?tech=actix&limit=5" \\\n'
        '  -H "Authorization: Bearer $TOKEN"\n'
        "# expect: status=200\n"
        "```\n"
        "\n"
        "### Diff runs (bearer)\n"
        "```bash\n"
        'curl -fsS "$API_BASE_URL/v1/diff?a=$RUN_ID&b=$RUN_ID" \\\n'
        '  -H "Authorization: Bearer $TOKEN"\n'
        "# expect: status=200\n"
        "```\n"
        "\n"
        "### Quality report (bearer)\n"
        "```bash\n"
        "curl -fsS $API_BASE_URL/v1/quality/$RUN_ID \\\n"
        '  -H "Authorization: Bearer $TOKEN"\n'
        "# expect: status=200\n"
        "```\n"
        "\n"
        "### List errors (bearer)\n"
        "```bash\n"
        'curl -fsS "$API_BASE_URL/v1/errors?status=open&limit=5" \\\n'
        '  -H "Authorization: Bearer $TOKEN"\n'
        "# expect: status=200\n"
        "```\n"
        "\n"
        "### Error stats (bearer)\n"
        "```bash\n"
        "curl -fsS $API_BASE_URL/v1/errors/stats \\\n"
        '  -H "Authorization: Bearer $TOKEN"\n'
        "# expect: status=200\n"
        "```\n"
        "\n"
        "### Errors SSE (bearer)\n"
        "```bash\n"
        'curl -fsSN "$API_BASE_URL/v1/errors/stream" \\\n'
        '  -H "Authorization: Bearer $TOKEN"\n'
        "# expect: status=200\n"
        "# expect: stream=true\n"
        "```\n"
        "\n"
        "### Audit sitemap (bearer)\n"
        "```bash\n"
        "curl -fsS $API_BASE_URL/v1/audit/sitemap/actix/4.0 \\\n"
        '  -H "Authorization: Bearer $TOKEN"\n'
        "# expect: status=200\n"
        "```\n"
        "\n"
        "### Audit coverage (bearer)\n"
        "```bash\n"
        "curl -fsS $API_BASE_URL/v1/audit/coverage/actix/4.0 \\\n"
        '  -H "Authorization: Bearer $TOKEN"\n'
        "# expect: status=200\n"
        "```\n"
        "\n"
        "### Audit selectors (bearer)\n"
        "```bash\n"
        "curl -fsS $API_BASE_URL/v1/audit/selectors/actix \\\n"
        '  -H "Authorization: Bearer $TOKEN"\n'
        "# expect: status=200\n"
        "```\n"
        "\n"
        "### Audit links (bearer)\n"
        "```bash\n"
        "curl -fsS $API_BASE_URL/v1/audit/links/$RUN_ID \\\n"
        '  -H "Authorization: Bearer $TOKEN"\n'
        "# expect: status=200\n"
        "```\n"
        "\n"
        "### Start audit scan (bearer)\n"
        "```bash\n"
        "curl -fsS -X POST $API_BASE_URL/v1/audit/scan \\\n"
        '  -H "Authorization: Bearer $TOKEN" \\\n'
        '  -H "Content-Type: application/json" \\\n'
        '  -d "{\\"tech\\":\\"actix\\",\\"version\\":\\"4.0\\",\\"sample_size\\":3}"\n'
        "# expect: status=202\n"
        "```\n"
        "\n"
        "### Start Notion export (bearer)\n"
        "```bash\n"
        "curl -fsS -X POST $API_BASE_URL/v1/export/notion \\\n"
        '  -H "Authorization: Bearer $TOKEN" \\\n'
        '  -H "Content-Type: application/json" \\\n'
        '  -d "{\\"tech\\":\\"actix\\",\\"version\\":\\"4.0\\",\\"idempotency_key\\":\\"$(uuidgen)\\"}"\n'
        "# expect: status=202\n"
        "```\n"
        "\n"
        "### Notion export status (bearer)\n"
        "```bash\n"
        "curl -fsS $API_BASE_URL/v1/export/notion/$RUN_ID/status \\\n"
        '  -H "Authorization: Bearer $TOKEN"\n'
        "# expect: status=200\n"
        "```\n"
        "\n"
        "### Notion export events SSE (export scope token)\n"
        "```bash\n"
        'curl -fsSN "$API_BASE_URL/v1/export/notion/$RUN_ID/events?token=$EXPORT_TOKEN"\n'
        "# expect: status=200\n"
        "# expect: stream=true\n"
        "```\n"
        "\n"
        "### OpenAPI spec (público)\n"
        "```bash\n"
        "curl -fsS $API_BASE_URL/openapi.json | head -c 200\n"
        "# expect: status=200\n"
        "```\n"
        "\n"
        "### 401 sin token\n"
        "```bash\n"
        "curl -sS -o /dev/null -w '%{http_code}' $API_BASE_URL/v1/runs\n"
        "# expect: status=401\n"
        "```\n"
        "\n"
        "### 422 con body inválido\n"
        "```bash\n"
        "curl -sS -o /dev/null -w '%{http_code}' -X POST $API_BASE_URL/v1/runs \\\n"
        '  -H "Authorization: Bearer $TOKEN" \\\n'
        '  -H "Content-Type: application/json" \\\n'
        '  -d "{\\"tech\\":\\"BAD!TECH\\"}"\n'
        "# expect: status=422\n"
        "```\n"
        "\n"
        "### 404 con tech inexistente\n"
        "```bash\n"
        "curl -sS -o /dev/null -w '%{http_code}' \\\n"
        '  "$API_BASE_URL/v1/audit/coverage/nope/0.0" \\\n'
        '  -H "Authorization: Bearer $TOKEN"\n'
        "# expect: status=404\n"
        "```\n"
    )


def build_document(settings: Settings | None = None) -> str:
    settings = settings or load_settings()
    spec = _load_openapi_spec()
    info = spec.get("info", {})
    components = spec.get("components", {})
    sec_schemes = list(components.get("securitySchemes", {}).keys())
    api_title = info.get("title", "docscraper API")
    api_version = info.get("version", _package_version())

    # Inventory: only used for the "scope" line and the completeness
    # test (we render the catalog in the screens table).
    app = create_app(settings)
    inventory = introspect_routes(app)
    route_count = len(inventory)
    public_paths = {"/health", "/ready", "/docs", "/openapi.json"}
    public_routes = sum(1 for r in inventory if r["is_infra"] or r["path"] in public_paths)
    protected_routes = route_count - public_routes

    base = _safe_base_url(settings)

    lines: list[str] = []
    lines.append("# Contrato para el frontend")
    lines.append("")
    lines.append(
        "> Entregable de handoff de **Fase 45** (endurecido en **Fase 50**). "
        "Pensado para pasárselo al equipo del frontend (Next.js 16 App Router, "
        "Tailwind 4, shadcn/ui, Docker multi-stage). Este documento "
        "**se regenera** con `just contract`; el contenido se construye a "
        "partir del código real de la API, de `Settings` y de "
        "`tests/snapshots/openapi.json`. **No lo edites a mano** — los "
        "ejemplos curl de la última sección los ejecuta `just contract-check` "
        "con un `bash` real (y `zsh` si está disponible); un linter estático "
        "rechaza bloques con `$(…)` dentro de comillas simples o URLs con `?` "
        "sin comillas."
    )
    lines.append("")
    lines.append("## 1. Resumen ejecutivo")
    lines.append("")
    lines.append(f"- **API base:** `{base}` (dev). Production: TBD vía reverse proxy (Fase 36).")
    lines.append(f"- **Versión del backend:** `{_package_version()}` (commit `{_git_commit()}`).")
    lines.append(
        f"- **Spec OpenAPI:** `{api_title}` v`{api_version}` en "
        f"`{base}/openapi.json` (runtime) y `docs/openapi.json` (versionado)."
    )
    lines.append(
        f"- **Esquema de seguridad declarado:** "
        f"{', '.join('`' + s + '`' for s in sec_schemes) or 'ninguno'}."
    )
    lines.append(
        f"- **Catálogo de rutas:** {route_count} registradas, "
        f"{protected_routes} protegidas con bearer, {public_routes} públicas o de infra."
    )
    lines.append("")
    lines.append("El cliente debe tratar este documento como **la** fuente de verdad;")
    lines.append("los tipos TypeScript se derivan del OpenAPI versionado (§7).")
    lines.append("")

    # --- 2. Entornos y URLs ---
    lines.append("## 2. Entornos y URLs")
    lines.append("")
    lines.append(_env_table(settings))
    lines.append("")
    lines.append("**URLs siempre disponibles en cualquier entorno:**")
    lines.append("")
    lines.append(f"- Health: `{base}/health` (sin auth).")
    lines.append(f"- Ready: `{base}/ready` (sin auth; ping a SQLite).")
    lines.append(f"- Swagger UI: `{base}/docs`.")
    lines.append(f"- OpenAPI spec: `{base}/openapi.json`.")
    lines.append("- `/v1/meta/services` — topología (incluye CORS permitidos).")
    lines.append("")

    # --- 3. Variables de entorno del cliente ---
    lines.append("## 3. Variables de entorno del cliente")
    lines.append("")
    lines.append(_client_env_table())
    lines.append("")
    lines.append(
        "**Regla de oro:** nada de secretos en variables `NEXT_PUBLIC_*` "
        "(queda en el bundle del cliente). El token llega al cliente en "
        "runtime desde un endpoint seguro del propio backend del frontend "
        "o desde una cookie httpOnly sembrada por el reverse proxy."
    )
    lines.append("")

    # --- 4. Autenticación ---
    lines.append("## 4. Autenticación")
    lines.append("")
    lines.append(_auth_section())

    # --- 5. Convenciones ---
    lines.append("## 5. Convenciones del API")
    lines.append("")
    lines.append(_conventions_section())

    # --- 6. SSE y streaming ---
    lines.append("## 6. SSE y descargas en streaming")
    lines.append("")
    lines.append(_sse_section(settings))

    # --- 7. Pantallas ↔ endpoints ---
    lines.append("## 7. Catálogo de pantallas")
    lines.append("")
    lines.append(_screens_section())
    lines.append("")

    # --- 8. TypeScript ---
    lines.append("## 8. Generación de tipos TypeScript")
    lines.append("")
    lines.append(_typescript_section())

    # --- 9. Anexo: ejemplos curl ejecutables ---
    lines.append("## 9. Anexo: ejemplos curl ejecutables")
    lines.append("")
    lines.append(_curl_examples_block())

    lines.append("")
    lines.append("---")
    lines.append("")
    lines.append(
        f"_Generado por `tests/scripts/render_frontend_contract.py` "
        f"(commit `{_git_commit()}`, backend `{_package_version()}`)._"
    )
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--stdout",
        action="store_true",
        help="Print to stdout instead of writing docs/frontend-contract.md",
    )
    args = parser.parse_args()

    settings = load_settings()
    document = build_document(settings)

    # Always refresh docs/openapi.json from the snapshot so the
    # TypeScript tool (consumed by the frontend) reads a stable,
    # versionado file even when the snapshot moves.
    if SNAPSHOT.exists() and DOCS_OPENAPI.exists():
        shutil.copyfile(SNAPSHOT, DOCS_OPENAPI)
    elif SNAPSHOT.exists() and not DOCS_OPENAPI.exists():
        DOCS_OPENAPI.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(SNAPSHOT, DOCS_OPENAPI)

    if args.stdout:
        sys.stdout.write(document)
        return 0
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(document, encoding="utf-8")
    print(f"wrote {OUTPUT} ({len(document.splitlines())} lines)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
