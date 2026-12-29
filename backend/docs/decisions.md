- **Detalle:** `_auth` middleware deja pasar requests con `?token=st_…` (el handler de events valida firma + binding + expiración). El token se firma con `hmac.compare_digest` (constant-time) y rechaza tokens con `run_id` distinto al de la URL. `lru_cache` en `_get_stream_signer(secret: bytes)` evita re-derivar la key por request.

## Bloque K (Fase 39) — Envelope único + `request_id` top-level

- **Decisión:** un solo helper `api/errors.py::problem_response` produce **el** envelope RFC 9457 con `Content-Type: application/problem+json`. Todos los caminos de error (handler de excepción, body-limit, rate-limit, unauthorized, validación Pydantic, 404s de rutas explícitas) lo usan. `debug=false` nunca expone stacktrace en el body; `debug=true` añade sólo `debug:true`. La traza siempre va al log vía `logger.warning(..., exc_info=...)`.
- **Extensión RFC 9457:** el envelope añade `request_id` como **campo top-level** (no en `instance`) para que el cliente no tenga que parsear headers o URIs. `instance` se rellena como `<path>#<request_id>` para que caches intermedias no envenenen a otros orígenes. Documentado en el módulo.
- **Pydantic ValidationError:** Robyn 0.88 sólo admite UN `@app.exception` (no es una lista), así que el handler único detecta el tipo con `isinstance(exc, ValidationError)` y despacha a `validation_problem_response` con el array `errors[]` poblado (type/loc/msg, nunca el input crudo por seguridad).
- **Robyn y request_id:** `before_request` y `after_request` reciben objetos request distintos (no es el mismo `request` Robyn), por lo que `request.state.request_id` no se preserva entre ellos. Solución: una `contextvars.ContextVar` (`_CURRENT_REQUEST_ID`) que `_request_id_from_request` rellena en `before_request` y el `after_request` lee de nuevo; el cuerpo del error (que no tiene acceso al request) también lo lee de la contextvar.
- **Status mapping:** `_exc_to_problem` usa el atributo de clase `status` de cada `DocscraperError` (NotFoundError→404, ConflictError→409, NetworkError→502, TimeoutError→504, InternalError→500, NotImplementedDocscraper→501, RateLimitedError→429) en vez del `context.get('status', 422)` que usaba Fase 20. `_render_exception` legacy se conserva para los tests de Fase 20/22 (mantiene el default 422); Fase 39 lo deja como helper no usado en producción.

## Bloque K (Fase 40) — Fingerprint estable + captura best-effort

- **Decisión:** fingerprint = `sha256(category|stage|exception_type|normalized_message|adapter|normalized_url)[:16]`. `normalize_url` colapsa query/fragment, lowercases scheme/host, colapsa default ports (80/443). `normalize_message` reemplaza URLs por `<url>` y hex≥16 chars por `<id>` (longitud de los IDs de docscraper) para que la misma ruta siempre dé el mismo fingerprint independientemente del run.
- **Razón:** el primer scan del corpus generó 200 filas con el mismo error pero con fingerprints distintos porque el mensaje incluía el ID del run. La normalización los colapsa a 1 fila con `count=200`, que es la pregunta que el operador quiere responder.
- **Captura best-effort:** `capture` y `capture_exception` NUNCA propagan excepciones. `Store.open` falla → `logger.warning` y seguimos; `upsert_by_fingerprint` falla → `logger.warning` y seguimos. La razón: un write glitch en la tabla de audit no debe causar que un job del worker falle dos veces, ni que un 5xx se transforme en otro 5xx.
- **Worker handlers no re-raise:** los handlers de Fase 17 (`run_fetch`, `run_convert`, etc.) convierten toda excepción en un return `"failed" + _append_event`. El `@capture` decorator no vería esas excepciones, así que cada `except` interno invoca `capture_exception` explícitamente con el stage correcto. El decorador cubre bugs (excepciones inesperadas que escapan al except del handler).
- **Run_validate → quality errors:** `_publish_quality_error` traduce `validate_page`'s output a un `DomainValidationError` con `context={page_id, validator_status}` y lo pasa a `capture_exception` con `category='quality'`. `suspicious` → severity=warning; `failed` → severity=error; `ok` → no se publica. El frontend (Fase 45) puede filtrar quality errors del run por severity.
- **Sample files:** el body se guarda en `Settings.error_samples_dir/<fingerprint>/<id>.html.gz` (gzip para ahorrar espacio), truncado a `error_sample_max_bytes` (256 KiB default) **antes** del gzip. La ruta aparece en `errors.sample_path` y se sirve vía `GET /v1/errors/:id/sample` (Fase 41).
- **5xx del API se persisten a `errors`:** el exception handler de `api/middleware.py` llama a `_record_api_5xx` cuando el status es >=500 (4xx NO — son user errors, no bugs). El path se rellena desde la contextvar; el body se sanitiza a `{stage, category, request_id, url}` y se guarda en `context_json`. Si la persistencia del 5xx falla, se loggea y se devuelve el 500 de todas formas (defensa en profundidad: el cliente recibe su envelope aunque la tabla de audit esté caída).

## Bloque K (Fase 41) — Orden de registro de rutas en Robyn 0.88

- **Decisión:** los endpoints de `/v1/errors*` con path estático (`/stats`, `/stream`, `/export.ndjson`, `/client`) se registran **antes** de los `/:error_id` y `/:error_id/sample`, en `routes/errors.py::install`.
- **Razón:** Robyn 0.88 matchea rutas en orden de registro, no por especificidad. Si `/v1/errors/:error_id` está registrado primero, captura `GET /v1/errors/stats` como `error_id=stats` y devuelve 404 (no hay muestra para `error_id=stats`). El test `test_stats_returns_grouped_counts` y los 4 integration E2E dependen de que `/stats` llegue al handler correcto.
- **Caveat:** cualquier nueva ruta estática bajo `/v1/errors/*` debe añadirse antes del bloque `/:error_id` en `install()`. Lo mismo aplica a `/v1/audit/links/:run_id` vs `/v1/audit/links-external/:run_id` — registrados en orden correcto en `routes/audit.py`.
- **Detalle:** Robyn no documenta este comportamiento en su doc oficial (sólo menciona "first match wins"). Descubierto empíricamente al añadir el endpoint `stats`; el primer intento daba 404 y el fix fue reordenar `install()`.

## Bloque K (Fase 41) — `from __future__ import annotations` rompe Pydantic body detection

- **Decisión:** `routes/errors.py`, `routes/audit.py` y `routes/auth.py` NO usan `from __future__ import annotations`, mientras que `routes/pages.py` y `routes/runs.py` (Fases 20-24) SÍ lo usan.
- **Razón:** Robyn 0.88 detecta Pydantic bodies con ``inspect.isclass(ann)``; con `from __future__ import annotations` todas las anotaciones son `str` (``typing.ForwardRef``) y `isclass` devuelve False → Robyn no parsea el body y lo pasa como ``bytes``. El resultado: 500 con `'bytes' object has no attribute 'context'`. El error fue la primera pista; el fix fue eliminar la importación futura.
- **Caveat:** un módulo con Pydantic body **y** `from __future__ import annotations` falla silenciosamente con 500. Si se quiere compatibilidad con anotaciones perezosas, hay que reescribir el handler con `body = SomeModel.model_validate(json.loads(await request.json()))` en vez de tipar `body: SomeModel`. Decisión de Fase 41: no usar import futuro en los nuevos routers; documentar en el docstring del módulo.

## Bloque K (Fase 42) — `generic_extractor_estimate` como proxy

- **Decisión:** `GET /v1/audit/selectors/:tech` devuelve ``generic_extractor_estimate = scraped_total - converted_total``, NO un conteo real de "páginas extraídas por el extractor genérico".
- **Razón:** la tabla ``pages`` no registra qué adaptador procesó cada página. Para saber el adaptador real necesitaríamos una migración nueva (`pages.adapter TEXT NOT NULL`) y cambiar el worker `run_convert` para escribirla. Esto es alcance de Fase 43.
- **Proxy actual:** páginas scrapeadas pero sin ``markdown_path`` son páginas que el conversor nunca corrió. Las razones reales son tres: (1) página excluida por el adaptador, (2) página saltada por un filtro de URL, (3) el worker nunca llegó a esa página. Las tres son "no tenemos output del extractor dedicado" — un proxy razonable pero no exacto.
- **Decisión de Fase 46:** añadir columna ``pages.adapter`` + endpoint para auditar selectores reales. Por ahora el endpoint muestra el proxy + un disclaimer en `docs/api.md`.

## Bloque K (Fase 42) — `audit_links` filtra localhost pero no respeta rate limit

- **Decisión:** `_collect_external_links` filtra `host.startswith('localhost')` y `host.startswith('127.')` para evitar recursión, pero `run_audit_links` no aplica throttling por host (usa `httpx.Client` con timeout global, no `TokenBucketRateLimiter`).
- **Razón:** el rate limit por host se gestiona fuera del handler en el worker runner global (``Settings.http_concurrent_per_host``). Fase 42 priorizó el flujo end-to-end (POST /v1/audit/scan → job enqueueado → handler corre → resultados en DB) sobre el throttling fino. Para un corpus pequeño (50 URLs sample) el riesgo de abusar del upstream es bajo.
- **Caveat:** un scan grande (sample_size=1000) sobre un sitio con muchos links al mismo host puede disparar cientos de requests paralelas y ser bloqueado por el servidor upstream. **Mitigación:** el handler usa `httpx.Client` sync (no async), así que las requests son serializadas; el riesgo real es alto volumen, no concurrencia. Fase 43 añadirá un wrapper `RateLimitedHttpxClient` que envuelve cada request con el token bucket existente de Fase 29.

## Bloque K (Fase 43) — Migración a OpenAPI nativo Robyn 0.88

- **Decisión:** sustituir el introspector hand-rolled de `src/docscraper/api/openapi.py` (Fase 26) por el OpenAPI nativo de Robyn 0.88. Cada handler se decora con `openapi_name`, `openapi_tags`, `status_code` y (cuando aplica) `response_model`/`responses`. La app se construye con `Robyn(__file__, openapi=OpenAPI(info=OpenAPIInfo(...)))` y llama `app._add_openapi_routes(auth_required=False)` para que `TestClient` también vea `/openapi.json` y `/docs`.
- **Razón:** la snapshot `tests/snapshots/openapi.json` era 700 líneas hand-curadas; cualquier nueva ruta se olvidaba de añadir a la snapshot y el contract test no lo detectaba. Robyn infiere el spec de las anotaciones en runtime, así que el snapshot es siempre correcto por construcción.
- **Caveats verificados empíricamente:**
  1. **Orden de decorators vs `include_router`:** Robyn 0.88 sólo copia las rutas de un SubRouter al router padre si esas rutas ya existen en el SubRouter al momento de `include_router`. Hacer `app.include_router(sr)` ANTES de los `@sr.get(...)` produce un router padre vacío. Solución: helper `make_router(app, prefix=...)` que devuelve `(router, include_fn)` y se invoca `include_fn()` al final de cada `install()`.
  2. **`SecurityScheme` no se exporta en 0.88:** hay que pasar el dict directamente via `Components(securitySchemes={...})` en `__post_init__`, o usar `app.openapi.add_security_scheme("bearerAuth", {...})` post-construcción. Elegimos la segunda (compatible con la API pública).
  3. **Cero kwargs de openapi en `@app.get(..., openapi_tags=...)` ⇒ `auth_required=False` por defecto**; los handlers que necesitan `auth_required=True` lo declaran. Nuestra auth vive en `before_request` middleware, no en `configure_authentication`, así que `auth_required` se queda en `False` salvo `/openapi.json` y `/docs` (que registramos con `auth_required=False` para que Swagger UI sea público).
  4. **El spec por defecto usa el `openapi_name` como summary.** Las docstrings pasan automáticamente a la `description`. Decisión: elegir un `openapi_name` corto y en imperativo (e.g. `list_runs`, `create_run`, `audit_selectors`) que sirva también como summary; dejar la docstring para la `description`.
  5. **Swagger UI no muestra el botón "Authorize" hasta que `components.securitySchemes` no esté vacío.** El helper `add_security_scheme` lo popula, así que el botón aparece sin más configuración.

## Bloque K (Fase 43) — `pages.adapter` columna + backfill best-effort

- **Decisión:** nueva migración `009_add_pages_adapter.sql` añade `pages.adapter TEXT NULL` con índice `(tech, adapter)`. El worker `run_convert` escribe `page.adapter = site.name` cuando hay `SiteConfig` para la tech. El endpoint `/v1/audit/selectors/:tech` pasa de devolver un proxy ("scraped pero sin markdown_path") a un breakdown real por adapter, con `unknown_adapter_total` separado.
- **Razón:** el proxy de Fase 42 confundía "no convertido aún" con "cayó al extractor genérico". La nueva columna distingue los dos casos y permite identificar qué adapters están rotos o no se invocan.
- **Caveat:** `SiteConfig` se carga desde YAML (no se persiste en SQLite), así que la migración no puede backfill-iar — las páginas pre-existentes quedan con `adapter = NULL` hasta su próxima conversión. El endpoint las cuenta aparte como `_unknown_` para que sean visibles.
- **Caveat de Fase 46:** la columna no obliga a marcadores explícitos (`_generic_`); un adapter que se llame así debe setear el campo por su cuenta. La convención es: adapters tipados → su nombre; extractor genérico → `"_generic_"`; desconocido → `NULL`.

## Bloque K (Fase 43) — SubRouters por recurso

- **Decisión:** cada `src/docscraper/api/routes/<recurso>.py` crea un `SubRouter(prefix=...)` local, lo puebla con handlers, y lo registra en la app con `app.include_router(sr)`. El helper `make_router(app, prefix=..., tags=...)` garantiza que el include se hace DESPUÉS de todos los `@sr.<método>(...)` (ver caveat #1 de Fase 43 más arriba).
- **Razón:** los SubRouters dan a Robyn el contexto de OpenAPI correcto (cada SubRouter es un grupo lógico) y dejan la puerta abierta a `app.include_router(prefix=...)` en el futuro sin tocar cada handler. Los handlers existentes no cambiaron de comportamiento; sólo se decoraron con kwargs OpenAPI.

## Bloque K (Fase 44) — `/v1/meta/*` y el principio de no-secretos

- **Decisión:** cuatro endpoints (`/v1/meta/{version,config,routes,services}`) sirven identidad, configuración no sensible, inventario de rutas y topología. La función `_safe_extras` redacta cualquier setting cuyo nombre contenga `token` o `secret` al sentinel `***`. `notion_per_tech_parent` siempre se redacta porque puede contener page IDs privados.
- **Razón:** un orquestador externo (o el frontend en Fase 45) necesita descubrir URLs, puertos y versiones sin pedir un token sólo para aprender qué endpoints existen. Mantener secretos fuera del envelope es la regla de oro; cualquier leak se detectaría en el test `test_meta_config_redacts_secrets`.
- **Caveat:** la lista de `_SECRET_SETTINGS_KEYS` es explícita y revisable. Si se añade un setting nuevo con un secreto, hay que añadirlo a esa lista (y al test) explícitamente — confiamos en revisión humana.

## Bloque K (Fase 44) — `just docs` y `just docs-check`

- **Decisión:** `just docs` regenera `docs/openapi.json` (vía `DOCSCRAPER_UPDATE_OPENAPI_SNAPSHOT=1` + `pytest tests/unit/api/test_openapi_snapshot.py`), `docs/api-surface.md` y `docs/api.md`. `just docs-check` corre lo mismo y falla con `git diff --exit-code` si alguno de los archivos cambió. Se documenta como pre-commit opcional.
- **Razón:** sin el check, los snapshots pueden quedar desactualizados y el contract test pasa con un spec divergente. Con el check, un PR que introduce una ruta sin documentarla falla CI.
- **Caveat:** el check depende de `git` y de un árbol limpio; los hooks de pre-commit deben correr `just docs` antes de commitear un cambio en `src/docscraper/api/`. En CI, el check es opt-in (label `docs` o workflow dedicado) porque regenerar y diffear es costoso.

## Bloque L (Fase 47) — `convert_backend=python` por defecto mientras se cierra la paridad Rust

- **Decisión:** el default de `Settings.convert_backend` pasa de `"auto"` a `"python"` de inmediato (también `.env.example`). El conversor Python es el contrato verificado por 33 golden tests; el wheel Rust (`docscraper_html2md`) es opt-in hasta que `tests/integration/convert/test_differential.py` corra con `DOCSCRAPER_DIFFERENTIAL_MAX_DIVERGENT=0` y `docs/rust-parity.md` esté vacío.
- **Trabajo realizado (Fase 47):** se cerraron 16 áreas de divergencia en el conversor Rust (90 → 74 inputs divergentes). Áreas cerradas: espaciado de párrafos, prefijo `> ` en blockquote, separador de tabla (sin espacios), detección de `data-language` en `<code>`, stripping de ruido (line numbers, copy buttons), task lists con checkbox, anchor `<a id="…">`, sintaxis de footnotes `[^N]`, admonitions `> [!KIND]`, bloque de details con summary, markers de tab panels, stripping de `<head>`/`<title>`, listas anidadas con contenido mixto, y padding de `colspan` en tablas. Tests Rust añadidos: 14 nuevos en `crates/docscraper-html2md/tests/convert_smoke.rs` cubriendo cada área.
- **Estado actual:** el default sigue en `python` (no se cumplen las condiciones para volver a `auto`); el test diferencial corre con techo 74 (down from 95) y los residuos están documentados en `docs/rust-parity.md` con síntoma, causa raíz y fix sketch por área. El test de fuzz (`tests/integration/convert/test_fuzz_differential.py`) recorre `bench/fixtures/**/*.html` con el mismo techo.
- **Criterio de retorno a `auto`:** (1) el test diferencial con techo 0 verde; (2) `docs/rust-parity.md` vacío o con cada excepción normalizada; (3) `bench run --stages convert_prop,convert_rust` mantiene speedup ≥ 1.5×. Mientras no se cumplan los tres, el default sigue siendo `python`. Si al cerrar la paridad el speedup cae bajo el umbral, el default se queda en `python` y se abre una nueva fase con la causa.
- **Caveat:** el `TestClient` y los unit tests ya fuerzan `DOCSCRAPER_CONVERT_BACKEND=python` desde Fase 30 (conftest en `tests/unit/convert/conftest.py`), así que cambiar el default no afecta a los tests existentes.


## Bloque L (Fase 48) — Stream tokens con scopes y secreto obligatorio

- **Decisión:** el payload firmado por `StreamTokenSigner` pasa de `run_id.exp` a `scope.exp` (scope ∈ `run:<id>`, `export:<id>`, `audit:<id>`, `errors`). Cada SSE valida el scope contra la URL del endpoint; un token `run:abc` no sirve para `/v1/errors/stream` ni para `/v1/export/notion/abc/events`. La respuesta de `POST /v1/auth/stream-token` ahora incluye el campo `scope` explícito.
- **Razón:** la versión de Fase 38 (sin scope) dejaba la API abierta a confusión: el middleware `_auth` aceptaba `?token=st_…` en cualquier ruta y la validación manual por handler era la única salvaguarda. Con cinco SSE consumidores (`runs`, `export`, `audit`, `errors`, además del helper `events.py` reusado por export), el contrato tenía que ser explícito.
- **Compatibilidad:** `StreamTokenSigner.issue(run_id, ttl)` se conserva como atajo deprecado que delega en `issue_scope(f"run:{run_id}", ttl_seconds=ttl)`. `StreamTokenClaims` gana `scope` y `resource_id`; la propiedad `run_id` se conserva como `resource_id` cuando el scope empieza por `run:` (compat con el handler existente). `POST /v1/auth/stream-token` sigue aceptando `{run_id}` además de `{scope}` (regla exactamente-uno validada con `model_validator`).
- **Secret en arranque:** nuevo módulo `api/security.py` con `check_stream_signing_key(settings)`. Con `api_processes > 1` y ningún `stream_token_secret` ni `api_token`, el CLI sale con exit 1 y mensaje claro (`refusing to start: api_processes>1 requires a stable stream signing key`). Con un proceso y sin secreto, WARNING explícito y arranque permitido (modo dev de un solo proceso).
- **Caveat cerrado:** el "shared-nothing caveat" del módulo original de Fase 38 queda eliminado del docstring de `auth_stream.py` y de los comentarios del middleware: en multi-proc el servidor **no arranca**; en un proceso, la advertencia es explícita y el operador sabe qué hacer.
- **Bug colateral cerrado:** el generador SSE de `routes/audit.py:links-external` tenía un `for r in rows: payload=...` sin yield, un `if not rows: yield keepalive` fuera del bucle, y un `await asyncio.sleep(2.0)` también fuera del `while True`. Lo descubrimos al añadir la validación de scope y lo corregimos en el mismo PR (decisión documentada en el plan `.kilo/plans/1791815337834-fase-48-stream-tokens-scopes.md`).
- **Tests:** 56 nuevos tests unitarios (`test_auth_stream_scopes.py`, `test_security.py`, `test_stream_token_scope_matrix.py`, `test_routes_auth.py`) + 15 nuevos tests de integración (`tests/integration/api/test_stream_token_e2e.py`) que incluyen arranque con `--processes 2`, validación cruzada entre procesos, y la matriz scope × endpoint contra el servidor real. Los 9 ejemplos curl del contrato (`docs/frontend-contract.md`) se ejecutan contra un servidor real y validan cada scope end-to-end.

## Bloque L (Fase 50) — Bash real en `contract-check`

- **Decisión:** el ejecutor de los bloques `bash` del contrato es un subproceso real (`tests/integration/contract/_bash_executor.py::run_curl_block`), no una sustitución de texto en Python como en Fase 45. Cada bloque se envuelve en un script temporal con `set -u`, `export` de las siete vars (`API_BASE_URL`, `TOKEN`, `RUN_ID`, `STREAM_TOKEN`, `EXPORT_TOKEN`, `PAGE_ID`, `ERROR_ID`) y se invoca con `curl -D "$HDR" -o "$BDY" -w '\n%{http_code}'`. El status se lee con `\n%{http_code}'` (no `-w '%{http_code}'`) para que el siguiente `echo` no se pegue al status (curl `-w` no emite newline final).
- **Razón:** la versión de Fase 45 sustituía `$VAR` y `$(uuidgen)` con Python y luego mandaba un `httpx.Request`. Eso aprueba bloques que NO funcionan al pegarlos a una terminal: `$(uuidgen)` dentro de comillas simples no expande, `?` en una URL sin comillas dispara el glob de zsh, `set -u` no se respeta, etc. El nuevo executor es la única forma de garantizar que el doc es la fuente de verdad para el frontend.
- **zsh opcional:** si `shutil.which("zsh")` está disponible, el test `test_curl_block_executes_zsh` re-corre todos los bloques con `zsh` en `emulate -L bash` para cazar sorpresas específicas de zsh (`?` como glob, `<(...)` process substitution, etc.). Sin zsh el test hace `pytest.skip`. Para bloques que mutan estado (`/cancel`, `/promote-fixture`, `/v1/audit/scan`, `/v1/export/notion`) se crea un run fresco vía la API pública antes de la ejecución en zsh, porque el bash ya consumió el fixture.
- **Lint estático (`lint_block` en `_curl_blocks.py`):** zero-network, milisegundos. Detecta `$(…)` o `$VAR` dentro de comillas simples, `-d` con `$` pero body entrecomillado simple, URL con `?` o `&` no envuelta en `"…"`, y `-d` body sin comillas. Parametrizado por bloque: 29 casos. Más `test_next_js_14_is_gone` y `test_at_least_one_block` como canarios de regresión.
- **Status parsing:** curl emite `-w` por intento, así que en reintentos vemos `000\n200`. El parser toma el **último** status 100..599 (no el primero) para reflejar el resultado final. Documentado en `_parse_harness_stdout`.
- **SSE handling:** bloques con `-N` o `expect: stream=true` reciben `--max-time 3` y el timeout del subproceso sube a 15 s. El cuerpo se corta a 4 MiB defensivo (un `-D`/`-o` mal puesto en el harness no puede tirar el test). El `-w '\n%{http_code}'` se inyecta siempre, también en SSE, para que el status esté disponible aunque el body se quede corto.
- **Caveat:** el executor requiere `bash` (siempre), `curl` (casi siempre) y `python3` (para el shim de `uuidgen`). `zsh` es opcional. Sin `bash` el test falla con mensaje claro pidiendo instalar el paquete (`coreutils` + `bash` + `curl` en imágenes mínimas). En las imágenes del proyecto (`python:3.12-slim-bookworm` y `astral-sh/uv:0.5-python3.12-bookworm`) están todos.
- **Stack pin:** el banner del contrato y la sección "entregable de handoff" ahora apuntan a **Next.js 16 App Router** (antes decía "Next.js 14+"). `test_doc_does_not_mention_next_js_14` en `test_contract_completeness.py` y `test_next_js_14_is_gone` en `test_curl_blocks_lint.py` son los canarios que detectan un hand-edit o un revert del template.
- **Tests:** 29 lint + 29 bash + 29 zsh + 3 sanity = **90 tests** en `tests/integration/contract/`. Tiempo total ~10 s contra un `real_server` real con la DB sembrada por `_setup.bootstrap_test_data`. `ruff` y `ruff format --check` limpios en los 9 archivos tocados.

## Bloque L (Fase 62) — Ingesta de enlaces desde .txt, .md y URL directa

- **Decisión:** un único módulo `src/docscraper/discover/file_links.py` implementa el descubridor `FileLinkDiscoverer` y expone funciones desacopladas `parse_txt_links`, `parse_md_links`, `parse_direct_urls`, y `parse_links_source`.
- **Razón:** los tres formatos comparten la misma necesidad de validación RFC 3986 (esquemas `http`/`https` exclusivamente), normalización canónica (vía `normalize_url`), deduplicación preservando el orden de primera aparición y reporte no bloqueante de errores línea por línea.
- **Enmascaramiento de código en Markdown:** para evitar que bloques de código sintáctico o ejemplos con URLs ficticias/irrelevantes sean raspados erróneamente, `parse_md_links` enmascara bloques cercados ````...```` y código en línea ```...``` sustituyendo caracteres por espacios (para mantener el conteo exacto de saltos de línea y numeración de fila).
- **Parámetros inline en .txt:** se soporta la sintaxis `https://url.com [key=val]` permitiendo anotar metadatos ad-hoc (como `tech`, `priority`, `version`) directamente en el archivo de texto.
- **CLI `docscraper parse-links`:** permite explorar, pre-validar (con `--validate` opcional para HEAD check) y formatear el lote de enlaces en modo tabular humano o `--json` antes de encolar trabajo en la base de datos o en los workers.

## Bloque L (Fase 63) — Pipeline ad-hoc de enlaces (CLI y API Robyn) con GenericAdapter

- **Decisión:** `GenericAdapter` (`src/docscraper/extract/generic.py`) implementa extracción fallback multicapa: (1) comprobación de dominio contra configuraciones YAML existentes en `configs/sites/<tech>.yaml` para reusar selectores específicos si coinciden; (2) detección heurística del contenedor principal en orden de prioridad semántica (`main`, `article`, `[role="main"]`, `#content`, `.content`, div de máxima densidad textual); (3) eliminación sistemática de cruft (`DEFAULT_REMOVE_SELECTORS`: scripts, nav, footer, banners, sidebars, modales); (4) fallback integral a `trafilatura` (`extract(include_links=True, include_images=True, include_tables=True)`) si el parseo heurístico no produce contenido sustancial.
- **Ruta determinista ad-hoc:** páginas con `run.tech == "adhoc"` o sin versión canónica se guardan bajo `out/adhoc/<run_id>/<slug>.md`, donde `<slug>` se deriva de forma canónica y limpia a partir del path de la URL (o hash sha256 truncado para raíces/páginas sin path), evitando colisiones y nombres arbitrarios.
- **Frontmatter enriquecido:** `build_frontmatter(..., extra=...)` extiende el bloque YAML inicial inyectando campos de trazabilidad ad-hoc: `source_url`, `source_type` (`"file"` si proviene de ingesta de archivos o `"direct"` si es URL suelta) y `extracted_at` (timestamp UTC ISO 8601).
- **Orquestación en `pipeline.py`:** función `enqueue_adhoc_run` encapsula la creación atómica del `Run`, la inserción de las `Page`s y el encolado de jobs `FETCH_PAGE` en SQLite WAL. `discover_sync` reconoce runs con `tech="adhoc"` y reutiliza las páginas ya encoladas sin buscar un archivo de configuración obligatorio.
- **Robyn API routes (`POST /v1/runs/links` y `POST /v1/runs/upload-links`):**
  - Devuelven código HTTP 202 Accepted con `AdhocRunResponse` estructurado (`run_id`, `total_links`, `valid_links`, `rejected_links`, `tech`, `status`).
  - `/upload-links` procesa subida `multipart/form-data` para archivos `.txt` y `.md` soportando tanto el mapa nativo `request.files` de Robyn como el parseo multipart/boundary de emergencia en `request.body`.
  - Validación 422 Problem Details en caso de lotes vacíos, archivos sin enlaces válidos o formatos no soportados.
- **CLI `docscraper run-links`:** admite archivos locales, URLs directas o lectura desde stdin (`-`), ejecutando el ciclo de fetch y convert mediante drenado de workers de cola SQLite con barras y resúmenes de progreso limpios.

## Bloque L (Fase 64) — Trazabilidad atómica en log.txt, streaming y diagnóstico amigable de fallos

- **Decisión:** `RunLogger` (`src/docscraper/core/run_logger.py`) gestiona la escritura atómica del archivo `log.txt` (por defecto en `out/runs/<run_id>/log.txt` o personalizable vía `--log-file`). En entornos POSIX utiliza `fcntl.flock(fileno, fcntl.LOCK_EX)` con autoflush forzado para asegurar que múltiples workers o procesos concurrentes nunca intercalen ni rompan líneas.
- **Trazabilidad por etapa y marcas visuales:** cada transición registra timestamp ISO 8601 UTC, run ID, numeración de enlace y la etapa (`[DISCOVER]`, `[FETCH]`, `[RENDER]`, `[EXTRACT]`, `[CONVERT]`, `[QUALITY]`, `[EXPORT]`).
- **Bloque explicativo `[FALLO]`:** función `classify_failure` mapea códigos HTTP y excepciones a diagnósticos comprensibles en español:
  - HTTP 404: "Recurso no encontrado (URL inválida o página eliminada)"
  - HTTP 401/403: "Acceso denegado / autenticación requerida o bloqueo anti-bot"
  - HTTP 429/503: "Rate limit excedido por el servidor remoto o servicio no disponible"
  - Timeout: "Tiempo de espera agotado al conectar o recibir respuesta tras N reintentos"
  - Robots: "Ruta bloqueada por robots.txt del sitio"
  - SPA / Vacío: "HTML vacío o sin contenido principal extraíble (requiere renderizado JS)"
  - Selector: "El selector de contenido principal configurado no coincide con el DOM"
  - Calidad: "La página fue marcada como suspicious/failed (ej. exceso de restos de UI o ratio de texto insuficiente)"
  Incluye causa raíz, acción tomada y traza limpia en un bloque visual delimitado por barras de 80 caracteres.
- **Bloque `[RESUMEN FINAL]`:** al concluir el run, resume tiempo total, enlaces totales, procesados, exitosos, omitidos (304), fallidos y desglose por URL y motivo.
- **Streaming y API Robyn:**
  - `GET /v1/runs/:id/log`: sirve el archivo `log.txt` plano como `text/plain; charset=utf-8`.
  - `GET /v1/runs/:id/log/stream`: transmite chunks en tiempo real vía `StreamingResponse` utilizando el generador `stream_run_log` hasta que se detecta `[RESUMEN FINAL]` o el run finaliza en SQLite.
  - `GET /v1/runs/:id/diagnostics`: devuelve `RunDiagnosticsResponse` estructurado con desglose JSON detallado de fallos.
- **CLI `--tail` / `-f`:** permite seguir en vivo el flujo del log en stdout mientras los workers procesan la cola en background.

## Post-auditoría 2026-11-30 — calidad, dedupe y contratos del CLI

- **H1 y fences:** `SingleH1Validator`, `TextHtmlRatioValidator` y `NoUiLeftoversValidator` comparten `_strip_fenced_code_blocks`, que entiende fences de 3+ backticks/tildes, cierre de longitud ≥ apertura y fence sin cerrar hasta EOF. Los `#` de shell/HTTP ya no se cuentan como H1.
- **Suspicious ≠ failed:** el resumen del run cuenta URLs únicas con outcomes mutuamente excluyentes (`ok`, `suspicious`, `skipped`, `duplicate`, `failed`). `SUSPICIOUS` nunca incrementa `Fallidos`; solo `FAILED` hace fallar `validate`.
- **Dedupe por contenido final:** `quality/duplicates.py` compara el Markdown sin frontmatter (SHA-256, `\r\n` normalizado) y conserva la primera página por `(order, id)` (DB) o por orden del plan (crawl). En `run-links` se aplica tras los workers; en `crawl-links`, tras el `gather`. El alias queda `PageStatus.DUPLICATE`, sin `.md`, y sus filas de calidad se borran. `--no-dedupe` conserva todo.
- **HttpClient.head:** devuelve `FetchResult` sin body y sin lanzar por 4xx/5xx; 405/501 hacen un GET de fallback descartando el body. `parse-links --validate` usa `.status`/`.ok`.
- **Versión explícita:** `validate`, `fetch`, `convert` y `run` exigen `--version` y devuelven `{"ok": false, "error": "--version is required"}` si falta. `validate` sin páginas devuelve `no_pages` + `available_versions`.
- **Normalización y robots:** se mantiene `normalize_url` (quita barra final salvo `/`) y robots 404 = permitido; ambos comportamientos se documentan en README/instructions en lugar de cambiar la red.
- **Documentación generada:** `docs/cli.md` se genera desde Typer con `tests/scripts/render_cli_md.py`; `just docs-check` falla si queda desincronizado.

## App de terminal 2026-12-28

- **Procesos hijos, no llamadas:** `docscraper.tui` lanza `python -m docscraper ...` y lee el progreso de SQLite. Convertir es CPU y congelaría la pantalla; además así hay una sola implementación. Cancelar: primero la corrida en SQLite, a los 8 s `SIGINT`, a los 16 s `SIGKILL` al grupo.
- **`crawl-links` registra corridas:** versión `crawl`, `config_ref = source_type=crawl;pid=...;root=...;name=<seed>`. Es *best effort*: sin base de datos el rastreo continúa. Al repetir un rastreo, los archivos pasan a la corrida nueva para no exportarlos dos veces. `reconcile_running_runs` ignora estas corridas (no usan la cola) y la app cancela las que quedaron sin proceso.
- **`--discovered-list`:** reutiliza un descubrimiento previo; evita repetirlo entre "Descubrir" e "Iniciar".
- **`worker` atiende señales:** sin `--max-jobs`, el bucle interno nunca consultaba la señal y no se podía detener con Ctrl+C ni `SIGTERM`.
- **Configuraciones empaquetadas:** `configs/` se instala como datos del wheel (`<entorno>/sites`); `./configs/sites` tiene prioridad (`core/sites.py`).
- **Homebrew:** Robyn solo publica wheels, así que la fórmula usa `uv sync --frozen` en lugar de `resource` por dependencia. Lleva `preserve_rpath` porque Homebrew no puede reescribir los identificadores de esos wheels (sin él, `brew install` falla en `orjson`). Homebrew 7 no carga fórmulas de taps ajenos sin `brew trust`.

## Web a un solo .md 2026-12-28

- **Comando aparte (`web`), no una opción de `crawl-links`:** `crawl-links` está ajustado a documentación (alcances y layouts por tecnología, exportadores). `web` acepta cualquier sitio y su resultado es un archivo. Comparten la descarga y conversión (`execute_crawl_plan`), en una carpeta temporal que desaparece.
- **Un archivo por sitio en `out/web/`, con el host completo en el nombre:** `example.com` y `example.org` no se pisan. Se escribe al final y de forma atómica: cancelar conserva el anterior. El registro va a `.data/web/`, para no dejar nada más junto al `.md`.
- **Descubrimiento:** si hay sitemap, es la lista; si no, se siguen los enlaces. El sitemap tiene 15 s, porque los de sitios enormes (gov.uk) tardan minutos. Lo descargado al buscar enlaces se reutiliza al convertir.
- **Páginas sin `<main>`:** el adaptador genérico cae a trafilatura, que devuelve texto plano, y ante varios `<article>` se queda con el primero. `web` conserva el `<body>` sin menús ni pies. `crawl-links` no cambia.
- **Redirecciones por script:** cualquier página que mencionara `window.location = "..."` se trataba como redirección y perdía su contenido, en todos los modos. Ahora solo cuentan las páginas casi sin texto (`extract/redirects.py`).
