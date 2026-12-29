# Contrato para el frontend

> Entregable de handoff de **Fase 45** (endurecido en **Fase 50**). Pensado para pasárselo al equipo del frontend (Next.js 16 App Router, Tailwind 4, shadcn/ui, Docker multi-stage). Este documento **se regenera** con `just contract`; el contenido se construye a partir del código real de la API, de `Settings` y de `tests/snapshots/openapi.json`. **No lo edites a mano** — los ejemplos curl de la última sección los ejecuta `just contract-check` con un `bash` real (y `zsh` si está disponible); un linter estático rechaza bloques con `$(…)` dentro de comillas simples o URLs con `?` sin comillas.

## 1. Resumen ejecutivo

- **API base:** `http://127.0.0.1:8080` (dev). Production: TBD vía reverse proxy (Fase 36).
- **Versión del backend:** `0.1.0` (commit `c4cf18df`).
- **Spec OpenAPI:** `docscraper API` v`0.1.0` en `http://127.0.0.1:8080/openapi.json` (runtime) y `docs/openapi.json` (versionado).
- **Esquema de seguridad declarado:** `bearerAuth`.
- **Catálogo de rutas:** 56 registradas, 52 protegidas con bearer, 4 públicas o de infra.

El cliente debe tratar este documento como **la** fuente de verdad;
los tipos TypeScript se derivan del OpenAPI versionado (§7).

## 2. Entornos y URLs

| Entorno | `API_BASE_URL` | Puerto | Origen esperado del frontend |
|---------|----------------|--------|------------------------------|
| dev local | `http://127.0.0.1:8080` | `8080` | frontend on `http://localhost:3000` (default `cors_origins`) |
| docker compose | `http://127.0.0.1:8080` (api service bound to loopback) | `8080` | frontend on host; CORS origin must be added to `DOCSCRAPER_CORS_ORIGINS` |
| production | TBD (reverse proxy in front; see Fase 36) | `TBD` | configurar `DOCSCRAPER_CORS_ORIGINS` y `DOCSCRAPER_API_TOKEN` por env |

**URLs siempre disponibles en cualquier entorno:**

- Health: `http://127.0.0.1:8080/health` (sin auth).
- Ready: `http://127.0.0.1:8080/ready` (sin auth; ping a SQLite).
- Swagger UI: `http://127.0.0.1:8080/docs`.
- OpenAPI spec: `http://127.0.0.1:8080/openapi.json`.
- `/v1/meta/services` — topología (incluye CORS permitidos).

## 3. Variables de entorno del cliente

| Variable | Dónde se obtiene | Notas |
|----------|------------------|-------|
| `NEXT_PUBLIC_DOCSCRAPER_API_BASE_URL` | `.env.local` del frontend | única variable que el cliente necesita hardcodear; debe ser el valor de `API_BASE_URL` de la tabla de entornos. |
| `DOCSCRAPER_API_TOKEN` | **NO** se hardcodea en el bundle | el cliente lo lee en runtime de un endpoint seguro o lo inyecta el proxy; nunca en `NEXT_PUBLIC_*`. |
| `stream_token` | `POST /v1/auth/stream-token` | token efímero (`st_…`) TTL `stream_token_ttl_seconds` (default 60) para consumir SSE. Fase 48: cada token lleva un `scope` explícito (`run:<id>`, `export:<id>`, `audit:<id>` o `errors`) y solo se acepta en su endpoint. |

**Regla de oro:** nada de secretos en variables `NEXT_PUBLIC_*` (queda en el bundle del cliente). El token llega al cliente en runtime desde un endpoint seguro del propio backend del frontend o desde una cookie httpOnly sembrada por el reverse proxy.

## 4. Autenticación

### Bearer token (REST + JSON)

Todas las rutas bajo `/v1/*` (excepto `/v1/auth/stream-token` que requiere bearer para
emitir el stream token, y los SSE que aceptan `?token=st_…`) exigen:

```
Authorization: Bearer $DOCSCRAPER_API_TOKEN
```

El cliente guarda el token **fuera** del bundle (cookie httpOnly o memoria del servidor de
sesiones del frontend). Nunca lo exponga en una variable `NEXT_PUBLIC_*`.

### Stream token (SSE) — Fase 48 con scopes

`EventSource` del navegador no permite cabeceras; para consumir SSE el cliente
sigue este flujo:

1. `POST /v1/auth/stream-token` con `Authorization: Bearer …` y **uno de**:
   - `{scope: "run:<run_id>"}` para `/v1/runs/{id}/events`
   - `{scope: "export:<run_id>"}` para `/v1/export/notion/{id}/events`
   - `{scope: "audit:<run_id>"}` para `/v1/audit/links-external/{id}/stream`
   - `{scope: "errors"}` para `/v1/errors/stream`
   - (atajo legacy) `{run_id: "<run_id>"}` para `run:<run_id>`
2. Recibe `{token, scope, expires_at, ttl_seconds}`. El token empieza con `st_`
   y está firmado con HMAC-SHA256 sobre `(scope, exp)`.
3. Abre el SSE como `GET <endpoint>?token=<token>` o, recomendado,
   con `fetch` + `ReadableStream` para poder reintentar sin recargar.

El token es de un solo scope; un token `run:abc` no sirve para `errors` ni para
`export:abc`. Si expira, vuelve a pedirlo.

## 5. Convenciones del API

### Envelope de error (`application/problem+json`, RFC 9457)

Toda respuesta 4xx/5xx usa el mismo envelope (extensión pragmática con
`request_id` top-level):

```json
{
  "type": "about:blank",
  "title": "Not Found",
  "status": 404,
  "detail": "page not found: <id>",
  "instance": "/v1/pages/<id>#<request_id>",
  "request_id": "<hex>",
  "errors": []
}
```

- `status` es el HTTP code.
- `request_id` aparece en el header `X-Request-ID` y en los logs estructurados.
- `errors[]` se rellena en 422 con un objeto `{loc, msg, type}` por campo.
- Con `debug=false` (default) **nunca** se incluye stack trace.

### Paginación por cursor (keyset)

Los listados aceptan `limit` (≤ `api_pages_max_limit`, default 500) y `after=<cursor>`.
La respuesta incluye `next_cursor: <base64>` o `null` cuando no hay más.
Estabilidad: cursores son opacos; el orden es por clave monotónica
(`(timestamp, id)` o `(id,)`); no paginar con offsets.

### Idempotencia

- `POST /v1/runs`: header `Idempotency-Key: <uuid>`. Reintentar con la misma
  key devuelve la misma respuesta (mismo `run_id`, mismo 202).
- `POST /v1/export/notion`: body field `idempotency_key: <uuid>` (mismo
  comportamiento, mismo `run_id`).
- `POST /v1/audit/scan`: no es idempotente (genera un `audit_id` nuevo).

### IDs y fechas

- `run_id`, `page_id`, `job_id`, `event_id`, `error_id` son strings.
  `run_id` se deriva del timestamp; los demás son ULIDs o UUIDs hex.
- Todas las fechas son **ISO-8601 UTC con offset** (ej. `2026-10-11T14:30:00+00:00`).
- `limit` es `int`, `q` es `str` (LIKE sobre `title`/`source_url`).

### Límites y cortes

- `Content-Length` máximo: `api_max_body_bytes` (default 1 MiB). 413 si excede.
- Rate limit: `api_rate_limit_per_minute` por token/IP (default 120, 0 desactiva).
- 429 con `Retry-After` header en segundos.

### Monitoreo de progreso y logs exhaustivos

- **Progreso en tiempo real:** `GET /v1/runs/{id}/progress` computa KPIs de ejecución
  (`total_pages`, `processed_pages`, `percent`, `speed_pages_per_sec`, `eta_seconds`,
  `stages`, `status_counts`, `recent_activity`, `active_tasks`).
- **Eventos SSE de progreso:** `GET /v1/runs/{id}/events` emite `event: progress` en vivo
  con el payload completo de progreso cada vez que el estado cambia o tras eventos.
- **Logs estructurados (NDJSON):** `GET /v1/runs/{id}/log/structured` soporta paginación por
  cursor (`cursor=N`), filtros por `stage` (`fetch`, `extract`, `convert`), severidad `level`
  (`info`, `warning`, `error`) y búsqueda textual con `q`.
- **Diagnósticos y sugerencias:** Las fallas registradas incluyen `category`, `error_type`,
  `clean_trace` y `suggested_fix` accionable para ajustar adaptadores de tecnologías.
- **Planes de rastreo y resúmenes:** `POST /v1/crawl/plan` (previsualización), `POST /v1/runs/crawl`
  (ejecución completa en background), `GET /v1/runs/{id}/summary` (resumen markdown/JSON),
  y `GET /v1/runs/{id}/plan` (plan mapeado por secciones).

## 6. SSE y descargas en streaming

### Formato del stream

Cada evento es:

```
id: <cursor-base64>
event: <kind>           # run_event | progress | error | audit | notion | end
data: { ...JSON... }

```

El servidor emite `: keepalive\n\n` (línea de comentario) cada
`api_sse_heartbeat_seconds` segundos (default 5).
Si pasan 60s sin actividad, el servidor cierra con `event: end`.

### Reanudar desde `Last-Event-ID`

El cliente guarda el último `id` recibido y lo envía en `Last-Event-ID`
(o `?last_event_id=…`) al reconectar. El cursor es base64(`last_seen|id`)
y la respuesta continúa desde ahí.

### Cliente recomendado: `fetch` + `ReadableStream`

```ts
const r = await fetch(`${API}/v1/runs/${runId}/events?token=${streamToken}`);
const reader = r.body!.getReader();
const dec = new TextDecoder();
let buf = '';
while (true) {
  const { value, done } = await reader.read();
  if (done) break;
  buf += dec.decode(value, { stream: true });
  let idx;
  while ((idx = buf.indexOf('\n\n')) >= 0) {
    const evt = buf.slice(0, idx); buf = buf.slice(idx + 2);
    // parsea `id:`, `event:`, `data:` y dispatch.
  }
}
```

### Descargas en streaming

Endpoints que streamean body (`/v1/corpus/...`, `/v1/errors/export.ndjson`):

- `Content-Type` define el formato (`application/zip`, `application/x-ndjson`).
- `Content-Disposition: attachment; filename=...` para descargas con nombre.
- El cliente debe consumir con `ReadableStream` y `Blob` al final; no
  cargar todo en memoria si el corpus pesa cientos de MB.

## 7. Catálogo de pantallas

| Pantalla | Método | Ruta | Auth | Notas |
|----------|--------|------|------|-------|
| Health probe | `GET` | `/health` | no | liveness |
| Readiness probe | `GET` | `/ready` | no | readiness (DB + workers) |
| Service version | `GET` | `/v1/meta/version` | Bearer | name/version/commit/python/robyn |
| Service config (redacted) | `GET` | `/v1/meta/config` | Bearer | non-sensitive Settings |
| Route inventory | `GET` | `/v1/meta/routes` | Bearer | full catalog incl. infra |
| Service topology | `GET` | `/v1/meta/services` | Bearer | URLs/ports/CORS/workers |
| Service load | `GET` | `/v1/service/load` | Bearer | paginas/jobs/runs counters for the dashboard |
| List sites | `GET` | `/v1/sites` | Bearer | all configured techs |
| Site detail | `GET` | `/v1/sites/{tech}` | Bearer | single SiteConfig |
| Create run | `POST` | `/v1/runs` | Bearer | Idempotency-Key supported; 202 |
| Create ad-hoc links run | `POST` | `/v1/runs/links` | Bearer | direct URL list; 202 accepted |
| Upload links file | `POST` | `/v1/runs/upload-links` | Bearer | multipart .txt/.md upload; 202 accepted |
| Compute crawl plan | `POST` | `/v1/crawl/plan` | Bearer | compute crawl plan preview with sections |
| Create crawl run | `POST` | `/v1/runs/crawl` | Bearer | enqueued crawl plan run execution; 202 accepted |
| List runs | `GET` | `/v1/runs` | Bearer | keyset pagination |
| Run detail | `GET` | `/v1/runs/{run_id}` | Bearer | full Run + counters |
| Run real-time progress | `GET` | `/v1/runs/{run_id}/progress` | Bearer | live progress percentage, speed, ETA, and stage breakdown |
| Run execution log | `GET` | `/v1/runs/{run_id}/log` | Bearer | plain text log download |
| Run structured logs | `GET` | `/v1/runs/{run_id}/log/structured` | Bearer | paginated structured log entries with filtering |
| Run summary report | `GET` | `/v1/runs/{run_id}/summary` | Bearer | run summary markdown and KPI statistics |
| Run crawl plan | `GET` | `/v1/runs/{run_id}/plan` | Bearer | persisted crawl plan markdown and JSON breakdown |
| Run log stream | `GET` | `/v1/runs/{run_id}/log/stream` | stream token | live streaming log |
| Run failure diagnostics | `GET` | `/v1/runs/{run_id}/diagnostics` | Bearer | structured JSON failures summary |
| Cancel run | `POST` | `/v1/runs/{run_id}/cancel` | Bearer | 409 if already terminal |
| Run events (SSE) | `GET` | `/v1/runs/{run_id}/events` | stream token | Last-Event-ID resume; heartbeat |
| Download corpus (ZIP) | `GET` | `/v1/corpus/{tech}/{version}` | Bearer | streaming, 404 if empty |
| List pages | `GET` | `/v1/pages` | Bearer | filters: tech/version/status/q |
| Page detail (MD + frontmatter) | `GET` | `/v1/pages/{page_id}` | Bearer | renders frontmatter |
| Notion ZIP download | `GET` | `/v1/export/notion-zip/{tech}/{version}` | Bearer | Notion import-ready |
| Obsidian ZIP download | `GET` | `/v1/export/obsidian-zip/{tech}/{version}` | Bearer | vault-ready Markdown tree |
| AppFlowy ZIP download | `GET` | `/v1/export/appflowy-zip/{tech}/{version}` | Bearer | Import > Markdown tree |
| Diff runs | `GET` | `/v1/diff` | Bearer | ?a=RUN_A&b=RUN_B |
| Quality report | `GET` | `/v1/quality/{run_id}` | Bearer | summary + per-status list |
| List errors | `GET` | `/v1/errors` | Bearer | filtros + cursor; status/category/stage |
| Error detail | `GET` | `/v1/errors/{error_id}` | Bearer | occurrences + sample link |
| Update error | `PATCH` | `/v1/errors/{error_id}` | Bearer | status + note |
| Error stats | `GET` | `/v1/errors/stats` | Bearer | by category/stage/tech/severity |
| Export errors NDJSON | `GET` | `/v1/errors/export.ndjson` | Bearer | StreamingResponse |
| Errors SSE | `GET` | `/v1/errors/stream` | Bearer | live new errors |
| Download error sample | `GET` | `/v1/errors/{error_id}/sample` | Bearer | redacted HTML/MD |
| Promote error sample to fixture | `POST` | `/v1/errors/{error_id}/promote-fixture` | Bearer | writes test fixture |
| Report client error | `POST` | `/v1/errors/client` | Bearer | from frontend; rate-limited |
| Audit sitemap | `GET` | `/v1/audit/sitemap/{tech}/{version}` | Bearer | tree with status |
| Audit coverage | `GET` | `/v1/audit/coverage/{tech}/{version}` | Bearer | discovered vs scraped |
| Audit selectors | `GET` | `/v1/audit/selectors/{tech}` | Bearer | hit rate by adapter |
| Audit links (run) | `GET` | `/v1/audit/links/{run_id}` | Bearer | broken + anchors |
| Audit external links | `GET` | `/v1/audit/links-external/{run_id}` | Bearer | head/get results |
| Audit links stream | `GET` | `/v1/audit/links-external/{run_id}/stream` | Bearer | SSE of checks |
| Start audit scan | `POST` | `/v1/audit/scan` | Bearer | enqueues link scan; 202 |
| Start Notion export | `POST` | `/v1/export/notion` | Bearer | 202; idempotency_key in body |
| Notion export status | `GET` | `/v1/export/notion/{run_id}/status` | Bearer | summary |
| Notion export cancel | `POST` | `/v1/export/notion/{run_id}/cancel` | Bearer | stop in-flight |
| Notion export events (SSE) | `GET` | `/v1/export/notion/{run_id}/events` | stream token | Last-Event-ID |
| Mint stream token | `POST` | `/v1/auth/stream-token` | Bearer | returns {token, expires_at} |
| OpenAPI spec | `GET` | `/openapi.json` | no | JSON; consumed by openapi-typescript |
| Swagger UI | `GET` | `/docs` | no | interactive docs |

## 8. Generación de tipos TypeScript

### Generar tipos desde `docs/openapi.json`

El backend publica el spec en dos sitios:

- `GET /openapi.json` (en runtime).
- `docs/openapi.json` (versionado, regenerado por `just docs`).

Para el frontend Next.js se recomienda [`openapi-typescript`](https://openapi-ts.dev):

```sh
# En el repo del frontend:
npm i -D openapi-typescript@7
npx openapi-typescript ../backend/docs/openapi.json -o src/lib/api/types.ts
```

El archivo generado se importa como:

```ts
import type { components } from '@/lib/api/types';
type CreateRunRequest = components['schemas']['CreateRunRequest'];
type Run = components['schemas']['Run'];
```

Combinado con un helper tipado sobre `fetch`:

```ts
async function apiGet<T>(path: string): Promise<T> {
  const r = await fetch(`${process.env.NEXT_PUBLIC_DOCSCRAPER_API_BASE_URL}${path}`, {
    headers: { Authorization: `Bearer ${token}` },
    cache: 'no-store',
  });
  if (!r.ok) throw await toProblemError(r);
  return r.json() as Promise<T>;
}
```

Cuando se regenere el backend (`just docs`), ejecuta de nuevo el comando
anterior y commitea el diff de `types.ts`.

## 9. Anexo: ejemplos curl ejecutables

## Apéndice: ejemplos curl ejecutables

> **Cada bloque de esta sección lo ejecuta el test `tests/integration/contract/test_curl_blocks_execute.py`** contra un servidor Robyn real (levanta `docscraper serve` con fixtures en `tmp_path`). Si cambias un endpoint, actualiza el bloque y la aserción (`# expect: …`); el contract-check romperá la build.

Sustituciones: `$API_BASE_URL`, `$TOKEN` (bearer), `$RUN_ID` (run de prueba), `$STREAM_TOKEN` (token efímero `run:<id>`), `$EXPORT_TOKEN` (token efímero `export:<id>` para el SSE de Notion), `$PAGE_ID` y `$ERROR_ID`.

### Health (público)
```bash
curl -fsS $API_BASE_URL/health
# expect: status=200
```

### Version (bearer)
```bash
curl -fsS $API_BASE_URL/v1/meta/version \
  -H "Authorization: Bearer $TOKEN"
# expect: status=200
# expect: json[name]=docscraper
```

### Services (bearer)
```bash
curl -fsS $API_BASE_URL/v1/meta/services \
  -H "Authorization: Bearer $TOKEN"
# expect: status=200
# expect: json[api][docs_url]=present
```
### Create run (bearer + Idempotency-Key)
```bash
curl -fsS -X POST $API_BASE_URL/v1/runs \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -H "Idempotency-Key: $(uuidgen)" \
  -d "{\"tech\":\"actix\",\"version\":\"4.0\",\"stages\":[\"fetch\"]}"
# expect: status=202
# expect: json[run][id]=present
```

### List runs (bearer)
```bash
curl -fsS "$API_BASE_URL/v1/runs?limit=5" \
  -H "Authorization: Bearer $TOKEN"
# expect: status=200
# expect: json[items]=present
```

### Get run (bearer)
```bash
curl -fsS $API_BASE_URL/v1/runs/$RUN_ID \
  -H "Authorization: Bearer $TOKEN"
# expect: status=200
```

### Cancel run (bearer)
```bash
curl -fsS -X POST $API_BASE_URL/v1/runs/$RUN_ID/cancel \
  -H "Authorization: Bearer $TOKEN"
# expect: status=200
```

### Mint stream token (bearer) — Fase 48 scope explícito
```bash
curl -fsS -X POST $API_BASE_URL/v1/auth/stream-token \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d "{\"scope\":\"run:$RUN_ID\"}"
# expect: status=200
# expect: json[token]=present
# expect: json[scope]=present
```

### Mint export token (bearer) — scope export:<id> para el SSE de Notion
```bash
curl -fsS -X POST $API_BASE_URL/v1/auth/stream-token \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d "{\"scope\":\"export:$RUN_ID\"}"
# expect: status=200
# expect: json[token]=present
# expect: json[scope]=present
```

### Run events SSE (stream token)
```bash
curl -fsSN "$API_BASE_URL/v1/runs/$RUN_ID/events?token=$STREAM_TOKEN"
# expect: status=200
# expect: stream=true
```

### List pages (bearer)
```bash
curl -fsS "$API_BASE_URL/v1/pages?tech=actix&limit=5" \
  -H "Authorization: Bearer $TOKEN"
# expect: status=200
```

### Diff runs (bearer)
```bash
curl -fsS "$API_BASE_URL/v1/diff?a=$RUN_ID&b=$RUN_ID" \
  -H "Authorization: Bearer $TOKEN"
# expect: status=200
```

### Quality report (bearer)
```bash
curl -fsS $API_BASE_URL/v1/quality/$RUN_ID \
  -H "Authorization: Bearer $TOKEN"
# expect: status=200
```

### List errors (bearer)
```bash
curl -fsS "$API_BASE_URL/v1/errors?status=open&limit=5" \
  -H "Authorization: Bearer $TOKEN"
# expect: status=200
```

### Error stats (bearer)
```bash
curl -fsS $API_BASE_URL/v1/errors/stats \
  -H "Authorization: Bearer $TOKEN"
# expect: status=200
```

### Errors SSE (bearer)
```bash
curl -fsSN "$API_BASE_URL/v1/errors/stream" \
  -H "Authorization: Bearer $TOKEN"
# expect: status=200
# expect: stream=true
```

### Audit sitemap (bearer)
```bash
curl -fsS $API_BASE_URL/v1/audit/sitemap/actix/4.0 \
  -H "Authorization: Bearer $TOKEN"
# expect: status=200
```

### Audit coverage (bearer)
```bash
curl -fsS $API_BASE_URL/v1/audit/coverage/actix/4.0 \
  -H "Authorization: Bearer $TOKEN"
# expect: status=200
```

### Audit selectors (bearer)
```bash
curl -fsS $API_BASE_URL/v1/audit/selectors/actix \
  -H "Authorization: Bearer $TOKEN"
# expect: status=200
```

### Audit links (bearer)
```bash
curl -fsS $API_BASE_URL/v1/audit/links/$RUN_ID \
  -H "Authorization: Bearer $TOKEN"
# expect: status=200
```

### Start audit scan (bearer)
```bash
curl -fsS -X POST $API_BASE_URL/v1/audit/scan \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d "{\"tech\":\"actix\",\"version\":\"4.0\",\"sample_size\":3}"
# expect: status=202
```

### Start Notion export (bearer)
```bash
curl -fsS -X POST $API_BASE_URL/v1/export/notion \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d "{\"tech\":\"actix\",\"version\":\"4.0\",\"idempotency_key\":\"$(uuidgen)\"}"
# expect: status=202
```

### Notion export status (bearer)
```bash
curl -fsS $API_BASE_URL/v1/export/notion/$RUN_ID/status \
  -H "Authorization: Bearer $TOKEN"
# expect: status=200
```

### Notion export events SSE (export scope token)
```bash
curl -fsSN "$API_BASE_URL/v1/export/notion/$RUN_ID/events?token=$EXPORT_TOKEN"
# expect: status=200
# expect: stream=true
```

### OpenAPI spec (público)
```bash
curl -fsS $API_BASE_URL/openapi.json | head -c 200
# expect: status=200
```

### 401 sin token
```bash
curl -sS -o /dev/null -w '%{http_code}' $API_BASE_URL/v1/runs
# expect: status=401
```

### 422 con body inválido
```bash
curl -sS -o /dev/null -w '%{http_code}' -X POST $API_BASE_URL/v1/runs \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d "{\"tech\":\"BAD!TECH\"}"
# expect: status=422
```

### 404 con tech inexistente
```bash
curl -sS -o /dev/null -w '%{http_code}' \
  "$API_BASE_URL/v1/audit/coverage/nope/0.0" \
  -H "Authorization: Bearer $TOKEN"
# expect: status=404
```


---

_Generado por `tests/scripts/render_frontend_contract.py` (commit `c4cf18df`, backend `0.1.0`)._
