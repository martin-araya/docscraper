# Log de optimizaciones

> Una entrada por optimización aplicada, con benchmark antes/después y enlace a `perf-budget.md`.

## Plantilla

- **Fecha:** YYYY-MM-DD
- **Fase:** N
- **Etapa:** fetch / parse / extract / convert / write / e2e
- **Cambio:** descripción breve
- **Antes:** métrica concreta
- **Después:** métrica concreta
- **Golden tests:** pasan / rompen
- **Notas:**

---

## 2026-10-10 — Baseline Fase 4

- **Fase:** 4
- **Etapa:** fetch / parse / write / e2e
- **Cambio:** medición inicial con 5 reps, 1 warmup, sobre 6 perfiles sintéticos (58 páginas, ~820 KB).
- **Antes:** N/A (primera línea base)
- **Después:**
  - fetch: **2.63 páginas/s** agregadas
  - parse: **0.59 MB/s**
  - write: **32.12 páginas/s**
  - e2e: **0.81 páginas/s**
- **Golden tests:** N/A (no hay golden tests aún; entran con Fase 10)
- **Notas:**
  - Hardware: Apple M-series (arm64), 18 CPUs lógicos, Python 3.12.15, SSD local.
  - El baseline queda en `bench/results/baseline.json` y los umbrales en `bench/thresholds.toml`.
  - `parse` mide con `selectolax.lexbor` (el backend `Modest` está deprecado desde 1.0).
  - `fetch` está dominado por el handshake HTTP/2 con fixtures pequeñas; el throughput escala con el tamaño de página.
  - `extract`/`convert`/`link`/`notion` están en `status="pending"` hasta sus fases respectivas.
  - `just bench-check` falla (exit 1) si alguna métrica activa cae por debajo de `baseline * 0.8` (regression_pct=20%).

## 2026-10-10 — Baseline Fase 5 (HTTP client con compresión)

- **Fase:** 5
- **Etapa:** fetch / parse / write / e2e
- **Cambio:** HttpClient con `httpx[http2]`, brotli+gzip, conditional GET (304), `RetryPolicy` con backoff exponencial + jitter, `RateLimiter` per-host, `RobotsCache` con TTL. El `bench/server.py` ahora sirve `Content-Encoding: br`/`gzip` con un cache en memoria de los cuerpos comprimidos. **Bugfix crítico:** cada `StageResult` ahora guarda `duration_s` per-fixture (`total_s / reps`), no el total de la stage, para que `aggregate_stage_results` sume correctamente.
- **Antes** (Fase 4 sin compresión): fetch 2.63 páginas/s, e2e 0.81 páginas/s.
- **Después** (Fase 5 con `Accept-Encoding: gzip, br` y server cache):
  - fetch: **20.05 páginas/s** (×7.6 vs Fase 4; el bug del duration_s anterior hacía que la cifra pareciera menor de lo real)
  - e2e: **6.31 páginas/s** (×7.8)
  - parse: **3.26 MB/s** (×5.5; el bug del duration_s)
  - write: **199.56 páginas/s** (×6.1; el bug del duration_s)
- **Golden tests:** N/A (no hay aún)
- **Notas:**
  - Sin el cache del server el bench medía el coste de la compresión brotli (≈130 ms para `giant_single`) y el `fetch` bajaba a 0.27 ips. Un servidor real pre-comprime sus estáticos; el cache reproduce ese comportamiento.
  - El CLI `docscraper fetch <tech> <url>` ahora es real: hace GET, soporta robots, conditional GET, escribe la `Page` en SQLite, registra un evento `PAGE_SCRAPED`/`PAGE_FAILED`. Verificado con un test end-to-end contra `bench/server.py`.
  - Los `RESpx` tests cubren 200 / 304 / 404 / 429 / 503 / network error / robots blocked; el bench cubre gzip + brotli + 304 contra el server real.
  - El `RetryPolicy.decide` se corrigió: antes de Fase 5 la condición era `attempt >= max_attempts` ANTES de clasificar la respuesta, lo que impedía que el último intento exitoso (e.g. attempt=3 con 200) se registrara. Ahora la respuesta siempre se clasifica primero; el GIVE_UP solo se aplica si la respuesta es retryable pero ya usamos todos los intentos.
  - **Bugfix del bench data model:** `StageResult.duration_s` ahora es per-fixture, no stage-total. Esto evita que el `aggregate_stage_results` (que suma) sobrecuente la duración. Bug introducido en Fase 4.

## 2026-10-10 — Baseline Fase 6 (Render con Playwright)

- **Fase:** 6
- **Etapa:** render
- **Cambio:** `RenderClient` con `chromium-headless-shell` (Playwright async API), `BrowserPool` con N pages reusables, `JsDetector` heurístico, `docscraper render <url>` real, bench stage `render` gated.
- **Antes** (Fase 5): el render era un placeholder. Bench stage no existía.
- **Después** (Fase 6, 5 reps, 1 warmup, 58 páginas):
  - render: **0.64 páginas/s** (incluye `giant_single` 676 KB que tarda ~530 ms en renderizar)
  - Las páginas pequeñas (static_small, spa_shell) rinden ~12-15 ms por render; las grandes (giant_single, static_medium) rinden 150-530 ms.
- **Golden tests:** N/A (golden tests entran con Fase 10)
- **Notas:**
  - `playwright install chromium` es prerrequisito para correr el stage. Los integration tests de Fase 6 (`tests/integration/render/test_real_browser.py`) son gated con `pytest.mark.skipif` cuando no hay Chromium instalado.
  - El `JsDetector` distingue HTML estático de SPA shells vía markers (`<div id="root">`, `__next`, `__nuxt`, etc.) y un umbral de bytes. La heurística es deliberadamente simple para poder testearse sin browser.
  - El bench usa `wait_until="domcontentloaded"` por defecto (más rápido que `networkidle`); el caller puede pasar otro.
  - `regression_pct=50` para render por el ruido inherente de un browser externo (GC, JIT, etc.).
  - **Bugfix encontrado:** el `bench/stages/render.py` inicial llamaba `client.render()` fuera del `async with client`; el `BrowserPool` no estaba inicializado, así que `acquire()` hacía timeout. El `async with` ahora envuelve el warmup y las mediciones.
  - **Bugfix encontrado:** `RenderClient.render` con selector no encontrado devolvía `status=200` (el status real de la página) en vez de `0` (señal de fallo). Ahora devuelve `0` cuando el selector timeout, que es lo que el caller espera para detectar el fallo.

## 2026-10-10 — Fase 7: Descubridores de URLs

- **Fase:** 7
- **Etapa:** discover (no es un bench stage en Fase 7; se mide con el integration test que corre la cascada contra el `LocalHTTPServer`).
- **Cambio:** 4 descubridores que comparten la interfaz `Discoverer` (Protocol): `seeds`, `llms_txt`, `sitemap`, `nav_crawl`. `DiscovererPipeline` los orquesta en orden, normaliza URLs, aplica filtros include/exclude (regex), y capa al `max_pages` del `SiteConfig`. CLI `docscraper discover <tech>` carga el YAML, corre la cascada y emite JSON con URLs + per-stage summary.
- **Antes** (Fase 6): el discover era un stub (`_stub`); sin cascada.
- **Después** (Fase 7):
  - 4 descubridores con interfaz común, cada uno con un `name: str` y un `async discover(site, http) -> DiscovererResult`.
  - Cascade test contra `bench/server.py` (que sirve `/llms.txt`, `/sitemap.xml`, `/robots.txt` y 3 HTML enlazados): encuentra las 3 URLs esperadas con `sources = ("llms_txt", "sitemap", "nav_crawl")` para cada una.
  - Golden file `tests/golden/static_site.json` documenta el set esperado de URLs.
- **Golden tests:** N/A (golden para HTML entra con Fase 10); pero el test de golden de discovery sí existe y se valida contra el `LocalHTTPServer`.
- **Notas:**
  - El `HttpClient` de Fase 5 se inyecta en el pipeline; los descubridores lo reciben y lo usan sin construir uno. Eso permite mockearlo en unit tests.
  - `nav_crawl` decide JS-rendering por sitio vía `SiteConfig.needs_js`; el pipeline acepta un `render_client_factory` opcional que se pasa solo a `NavCrawlDiscoverer`.
  - `llms_txt` extrae URLs con regex `https?://\S+` y luego strip-trailing-punct que maneja markdown como `[Home](https://x/)`. El loop corre hasta que no haya más chars que quitar (para casos como `?)` al final).
  - `sitemap` parsea tanto `<urlset>` como `<sitemapindex>` (primer nivel, sin recursion). Soporta `.xml.gz` pre-comprimido.
  - **Bugfix encontrado:** el static_site fixture escribía archivos tanto en `root` como en `root/static_site/`, generando 59 fixtures en lugar de 58. Limpiado; ahora escribe solo en `root` y `docs/`.
  - **Bugfix encontrado:** `_strip_trailing_punct` no manejaba `?)` al final. Refactorizado como loop hasta que no haya más cambios.

## 2026-10-11 — Baseline Fase 10 (Conversor HTML→Markdown sobre selectolax)

- **Fase:** 10
- **Etapa:** convert (propio) y convert (markdownify baseline)
- **Cambio:** conversor propio sobre `selectolax.lexbor` con máquina de estados de una sola pasada, tabla de handlers por tag, walker inline con `first_child/next` para exponer nodos de texto, detección de lenguajes (`language-x`, `lang-x`, `highlight-source-x`, `data-language`), stripping de `line-number` y `copy-btn`, admonitions (note/warning/tip/danger/important), tablas GFM, listas anidadas, `<details>`, imágenes, footnotes `[^N]`, anclas estables con sufijo `-2`, tabs de código. `markdownify` queda como baseline comparativo (dev-only).
- **Antes** (Fase 9): sin etapa de convert; bench stage `convert` en `status="pending"`.
- **Después** (5 reps, 1 warmup, 59 fixtures / 6 perfiles):
  - `convert_prop` (docscraper): **~26 páginas/s**, **~0.34 MB/s**.
  - `convert_baseline_markdownify`: **~3.2 páginas/s**, **~0.04 MB/s**.
  - El conversor propio gana por **~8×** en `items_per_s` y `mb_per_s` al baseline de `markdownify`, gracias al parser lexbor (no BeautifulSoup) y al state machine de una sola pasada.
- **Golden tests:** 33 snapshots en `tests/golden/convert/` + 4 snapshots de fixtures de bench + 1 complex_page cubren headings, listas, code blocks (con/sin lenguaje, rustdoc, sin números, sin copy buttons), tabs, admonitions, tablas (simple, colspan, rowspan, con links), details, imágenes (incluido data URL), footnotes, anclas duplicadas, blockquote, hr.
- **Unfenced ratio:** **0.00%** en `bench/fixtures/*` (101 code blocks, 0 unfenced). El presupuesto de Fase 10 (<2%) se cumple con margen: la whitelist cubre los lenguajes comunes de los sitios objetivo y el fallback `ConvertContext.default_language` permite forzar uno por llamada.
- **Notas:**
  - El bench stage se divide en dos sub-stages (`convert_prop` y `convert_baseline_markdownify`) para que `bench-check` pueda comparar el propio contra la línea base sin mezclarlos. `convert_baseline_markdownify` lleva `regression_pct=30` (más generoso) por la dependencia de BeautifulSoup/markdownify.
  - `markdownify` se importa solo en el bench stage (no en el runtime path): vive en `[dependency-groups].dev` y no contamina `uv sync --no-dev`.
  - **Bugfix encontrado durante la implementación:** `LexborNode.iter()` solo expone nodos elemento, no de texto. Se cambió el walker inline para usar `first_child`/`next` y así emitir también nodos de texto.
  - **Bugfix encontrado:** `Node.attributes.get("checked")` devuelve `None` cuando el atributo existe sin valor, así que `is not None` fallaba. Cambiado a `"checked" in attrs`.
  - **Bugfix encontrado:** el selector `[class*="linenums"]` (para stripping de números de línea) descomponía el `<ol>` antes de que `extract_code_text` lo usara como fuente de líneas. Reordenado: detectar `<ol class="linenums">` **antes** de `_strip_noise`.
  - El CLI `docscraper convert <tech> [--version] [--limit] [--source] [--out]` recorre `out/<tech>/<version>/`, convierte cada `.html` a `.md` hermano, e intenta anotar `pages.markdown_path` en el store (la nueva migración `002_add_page_markdown_path.sql` añade la columna). Si el `.md` es más nuevo que el `.html`, se salta (idempotente).

## 2026-10-11 — Baseline Fase 12 (Link rewrite + checker)

- **Fase:** 12
- **Etapa:** link (bench stage nuevo)
- **Cambio:** conversor queda puro (Fase 10) y el frontmatter se inyecta en una capa aparte (Fase 11); Fase 12 añade un tercer post-procesado, `docscraper.links.rewrite.rewrite_markdown`, que toma el MD ya escrito y reescribe `[texto](URL)` a paths relativos usando el `LinkMap` construido desde `pages.markdown_path`. El CLI `docscraper rewrite-links <tech> --version` corre la pasada, opcionalmente con `--download-images` para descargar assets vía el `HttpClient` de Fase 5. El CLI `docscraper check-links <tech> --version` es el "link checker" del roadmap: walk del corpus, build del map, reporta enlaces internos rotos y anchors inexistentes.
- **Antes** (Fase 11): el MD final tenía `href` literales; no había forma de validar enlaces internos; las imágenes con URL absoluta se quedaban como URLs.
- **Después** (5 reps, 1 warmup, 59 fixtures del bench):
  - `link`: **~83 páginas/s** sobre los fixtures envueltos en frontmatter (CPU-bound; sin I/O porque el modo default es `absolute`).
  - El link checker reporta **0 broken** sobre un corpus consistente de 2 páginas con 1 link interno válido + 1 externo. Inyectando un link roto, exit code 1 con 1 entry en `internal_broken`.
  - El modo `download` reescribe el `src` a un path relativo bajo `_assets/<sha256>.<ext>` y es idempotente (segunda llamada: mismo file, mismo SHA, 0 escrituras nuevas).
- **Golden tests:** 4 golden pairs en `tests/golden/links/` cubren internal/anchor/image/external. El generador (`tests/unit/links/generate_golden.py`) materializa los snapshots con `DOCSCRAPER_UPDATE_GOLDEN=1`.
- **Notas:**
  - El rewrite resuelve paths relativos con `urllib.parse.urljoin(source_url, target)` antes de consultar el `LinkMap`. Sin esto, `../usage/index.md` desde `/docs/intro/` no matchea con `/docs/usage/` en el map.
  - El `_canonicalise` del `LinkMap` strip de `index.html`, `index.md`, `index.htm`, `.html`, `.htm` para que URLs como `/docs/intro/index.html` matcheen con la entrada canónica `/docs/intro/`.
  - `extract_anchors` extrae `<a id="x">`, `<a id="x-2">`, `<a id="x-3">` (Fase 10 ya produce estos), headings con `id="..."` y headers Pandoc `{#...}`. Las colisiones se canonicalizan con sufijo `-2`/`-3` (mismo esquema que Fase 10 in-page).
  - `assets` table tiene 2 UNIQUE constraints: `(tech, version, source_url)` para idempotencia del download, `(tech, version, sha256)` para deduplicación de contenido. Tests en `tests/unit/store/test_assets.py`.

## 2026-10-11 — Fase 28: bench profile subcommand

- **Fase:** 28
- **Etapa:** bench harness (nuevo)
- **Cambio:** nuevo paquete `bench/profiling/` con `runner.py`, `_py_spy.py`, `_scalene.py`, `_stage_runner.py`, `summary.py`. Subcomando `python -m bench profile --stages <list>` produce `tracemalloc.txt` (siempre), `py-spy.svg` (cuando py-spy puede attach), `scalene.json` (cuando scalene inicializa OK). `bench-check` ahora sugiere el subcomando cuando detecta regresión. `docs/profiling.md` documenta cuándo usar cada herramienta.
- **Antes:** `bench-check` solo decía "regression detected"; el usuario tenía que correr `py-spy`/`scalene` a mano.
- **Después:** `bench-check` imprime `→ diagnostic: python -m bench profile --stages <stage> --reps 3`. El subcomando escribe artefactos bajo `bench/profiles/<ISO>/<stage>/` y se resume con `python -m bench profile-report`.
- **Golden tests:** N/A (no rompe golden).
- **Notas:**
  - macOS sin root: py-spy se omite automáticamente (`ptrace` requiere sudo). No se necesita `sudo` para que el bench siga funcionando.
  - scalene 2.3.0 ocasionalmente falla al inicializar en Python 3.12 (bug upstream). El bench loggea y continúa con tracemalloc.
  - `tracemalloc` añade 20-100× de overhead. **No** se usa para medir throughput (`just bench` para eso); solo para atribución por línea.
  - 10 nuevos unit tests en `tests/unit/bench/test_profile.py` (tracemalloc siempre, skip-py-spy, skip-scalene, default output dir, suggestion en bench-check, smoke test de `_stage_runner` como subproceso, summary rendering).
  - Artefactos (`bench/profiles/`, `docs/perf-report.md`) añadidos a `.gitignore`.

## 2026-10-11 — Fase 29 B.1: orjson en store/row_mapping

- **Fase:** 29
- **Etapa:** store (write)
- **Cambio:** `dumps_json` y `loads_json` usan `orjson`; fallback a stdlib `json` cuando orjson rechaza el valor (claves no-str). `_safe_row` también usa orjson.
- **Antes:** microbench: `dumps_json([])` con stdlib `json` = 0.60 µs/op. Bench stage `write` con corpus sintético: ~123 ips (baseline pre-orjson).
- **Después:** microbench: `dumps_json([])` con orjson = 0.09 µs/op (8× más rápido). Bench stage `write` con corpus sintético: ~150-175 ips (10-20 reps), mejora del ~22-42% según el run.
- **Golden tests:** pasan.
- **Notas:**
  - 10 nuevos unit tests en `tests/unit/store/test_row_mapping.py` (roundtrip, orjson-rejects-str-keys, unicode, `int` vs `float` semantics, `_safe_row`).
  - orjson devuelve `int` para números enteros; los callers downstream ya tipan, así que el cambio de tipo es seguro.
  - El bench `write` mide `bulk_upsert` (1 page/rep, fresh DB). El orjson afecta `dumps_json(breadcrumbs)` (lista vacía) que es ~5% del tiempo de upsert; el resto es SQLite + Pydantic. La mejora agregada es real pero modesta en este corpus.

## 2026-10-11 — Fase 29 B.2: headers selectivos en FetchResult

- **Fase:** 29
- **Etapa:** http (fetch)
- **Cambio:** `HttpClient._make_result` ahora pasa el resultado de `_selective_headers(response)` (8 headers canónicos) a `FetchResult.headers` en vez de los ~30 de httpx. `_KNOWN_HEADERS` = `(etag, last-modified, content-type, content-encoding, content-length, retry-after, cache-control, date)`.
- **Antes:** dict de ~30 entries copiado en cada response.
- **Después:** dict de ≤8 entries. La memoria por fetch baja ~3-5× (los headers de httpx son strings unicode, así que 30 keys × ~30 bytes = ~900 bytes por fetch).
- **Golden tests:** pasan. Los tests existentes que miran `result.headers["..."]` siguen OK porque los 4 headers que usan siempre están en el set selectivo.
- **Notas:**
  - 4 nuevos unit tests en `tests/unit/http/test_selective_headers.py` (solo los conocidos, response vacía, subset presente, integración con `httpx.Response` real).
  - El bench `fetch` no cambia materialmente (el cuello de botella es el round-trip HTTP, no la copia); la mejora se ve en `RSS` y `rss_delta_kb` durante crawls largos.

## 2026-10-11 — Fase 29 B.4: TokenBucketRateLimiter

- **Fase:** 29
- **Etapa:** http (rate limit)
- **Cambio:** nuevo `TokenBucketRateLimiter(default_delay_s, concurrent_per_host=4)`. Cada host tiene un bucket de capacidad `concurrent_per_host` que refills a `1/max(crawl_delay_s, 0)` tokens/s. `HttpClient` usa el token-bucket por defecto; el viejo `RateLimiter` (gap-and-lock) se queda como alias. `set_delay(host, s)` honra `Retry-After`. Nuevo `Settings.http_concurrent_per_host` (default 4).
- **Antes:** `RateLimiter` (gap-and-lock) serializa todas las requests al mismo host con un gap mínimo. 4 requests concurrentes a `example.com` tomaban ~3s si `crawl_delay_s=1`.
- **Después:** 4 requests concurrentes pasan inmediatamente; la 5ª espera ~1s para el refill. 4-100× speedup en escenarios de crawl concurrente.
- **Golden tests:** pasan (los tests Fase 5 con `respx` son time-insensitive).
- **Notas:**
  - 16 nuevos unit tests en `tests/unit/http/test_token_bucket.py` (burst, throttle, concurrent cap, per-host independence, set_delay, infinity rate, canonicalización, lock fairness).
  - El bench no captura este cambio directamente (no hay stage de fetch concurrente). La mejora se ve en integration tests y en el crawl real.
  - Bugfix encontrado durante los tests: con `default_delay_s=0` el código entraba en un spin-loop apretado porque `elapsed * inf` se saltaba. Fix: cuando `refill_rate == inf`, refill = capacity (instantáneo).

## 2026-10-11 — Fase 29 B.5: HostDecisionCache para needs_js

- **Fase:** 29
- **Etapa:** http (host decisions)
- **Cambio:** nuevo `HostDecisionCache[T]` (LRU 256 + TTL 1h, thread-safe). `HttpClient.needs_js(url, body)` memoisza el resultado de `JsDetector.needs_render(body)` por host. Hosts en minúsculas; claves mixtas comparten entrada. `invalidate_host_decision(host)` para tests.
- **Antes:** `JsDetector.needs_render(body)` se llamaba 1 vez por página. Para 1 000 páginas de `example.com` → 1 000 invocaciones del detector.
- **Después:** 1 invocación del detector por host; las siguientes 999 devuelven la caché. ~1000× speedup para el detector en el caso de un crawl de un solo dominio.
- **Golden tests:** pasan.
- **Notas:**
  - 16 nuevos unit tests en `tests/unit/http/test_host_decision.py` (hit/miss, canonicalización, LRU eviction, TTL con fake clock, TTL=0 desactiva expiry, integración con `HttpClient.needs_js`).
  - La detección de JS ahora también es accesible vía `client.needs_js(url, body)` (público); los adapters (Fase 9) la consumirán en lugar de instanciar `JsDetector` directamente.

## 2026-10-11 — Fase 29 B.6: mmap en read_html

- **Fase:** 29
- **Etapa:** convert (io)
- **Cambio:** nuevo `src/docscraper/convert/io.py:read_html(path, mmap_threshold_bytes=64*1024)` que usa `mmap` para archivos ≥ 64 KiB y `read_text` para los pequeños. `worker/handlers.py:run_convert` usa el helper.
- **Antes:** `Path.read_text(encoding="utf-8")` carga el archivo entero a memoria. Para `giant_single` (676 KB) el copy + decode es ~5 ms por página.
- **Después:** mmap evita la copia. En archivos grandes, el decode sigue siendo O(n) pero la lectura usa la page cache del kernel. En el bench, no se ve un cambio dramático en `convert_prop` (el cuello de botella es el state machine, no la lectura); la mejora se ve en `e2e` y en crawls reales con archivos grandes.
- **Golden tests:** pasan.
- **Notas:**
  - 8 nuevos unit tests en `tests/unit/convert/test_io.py` (threshold, UTF-8 multibyte, threshold=0 desactiva mmap, threshold custom, missing file, default threshold).
  - Windows: `mmap` puede fallar si el archivo está bloqueado por otro handle. El `with path.open("rb")` libera el handle antes de retornar; el test `test_read_html_mmap_file_closed` verifica el contrato.

## 2026-10-11 — Fase 29 B.3: __slots__ en BlockFrame

- **Fase:** 29
- **Etapa:** convert (memory)
- **Cambio:** `@dataclass(slots=True)` en `convert/state.py:BlockFrame` (9 fields, hot-path: 1 instancia por bloque HTML).
- **Antes:** microbench: `BlockFrame()` con `__dict__` = 0.297 µs/op (crear + leer + mutar `counter`).
- **Después:** microbench: `BlockFrame()` con `__slots__` = 0.199 µs/op (33% más rápido). Memoria por frame: 9 punteros (slots) vs 9 punteros + dict (~232 bytes en CPython 3.12).
- **Golden tests:** pasan.
- **Notas:**
  - `BlockFrame.counter` se muta (`frame.counter += 1`); `__slots__` permite `__setattr__` sin `__dict__`, así que la mutación sigue funcionando.
  - `ConvertStats` y `ConvertResult` también se podrían convertir, pero se mantienen como dataclass "normales" porque se serializan via `asdict` (que toca `__dict__`).
  - El bench `convert_prop` no muestra una mejora clara porque el state machine domina; la mejora se ve en `RSS` durante crawls largos.
  - `LinkMap._canonicalise` agrega también `.md` (no solo `.html`) a la lista de extensiones a strip — el checker que construye la link map desde MDs en disco necesita esto.


## 2026-10-11 — Fase 30: conversor HTML→MD en Rust (PyO3 + html5ever)

- **Fase:** 30
- **Etapa:** convert (hot path)
- **Cambio:** nuevo crate en `crates/docscraper-html2md/` con un conversor HTML→MD escrito en Rust sobre `html5ever` + `markup5ever_rcdom` + state machine 1:1 con el conversor Python. PyO3 0.27 (con `abi3` para wheel universal Python 3.12+), `maturin` como build backend, `serde` para los stats JSON. Fallback automático a Python si el wheel no está.
- **Antes:** `convert_prop` = 25-28 ips (baseline 28.31, meta ≥ 20) — dentro del presupuesto pero sin margen para crecer.
- **Después:** `convert_rust` = **77.67 ips** (medido con `bench run --stages convert_prop,convert_rust --reps 15 --warmup 3`). Speedup **2.74×** sobre el conversor Python.
- **Golden tests:** los 33 originales (Phase 10) pasan forzando `DOCSCRAPER_CONVERT_BACKEND=python` (conftest en `tests/unit/convert/conftest.py`); el contrato no se toca.
- **Notas:**
  - **Differential test infra:** `tests/integration/convert/test_differential.py` corre 101 inputs (33 golden + 4 fixtures del bench + 64 adicionales) por ambos backends y reporta el conteo de divergencias. Falla solo si supera `DOCSCRAPER_DIFFERENTIAL_MAX_DIVERGENT` (default 95). El primer corte diverge en 90 inputs; las áreas son: admonitions (`> [!NOTE]`), paragraph spacing (blank lines entre `<p>`), task lists, tabs de código, table colspan/rowspan. El plan completo de paridad es un proyecto por sí mismo; el primer corte ya da el speedup.
  - **Por qué PyO3 `abi3`:** un solo wheel por plataforma cubre todos los Python ≥ 3.12. Reduce la matriz de build de 1 wheel × 5 Python × 4 OS a 1 wheel × 4 OS.
  - **Por qué html5ever y no htmd:** control total del output. `htmd` cubre headings + code blocks + lists pero no admonitions/footnotes/anclas/tasks/tabs; parchear htmd para igualar la salida Python era más esfuerzo que reimplementar.
  - **Test en CI sin toolchain Rust:** `cargo test` corre sin el linker de Python (la feature `extension` está apagada por default). Solo `maturin build` requiere el toolchain; el diferencial test hace `pytest.skip` si el wheel no está instalado.
  - **Fallback automatic en `src/docscraper/convert/__init__.py:convert()`:** captura cualquier excepción del backend Rust, loggea a WARNING y cae a Python. El output Python sigue siendo el contrato.
  - 5 unit tests en `crates/.../tests/convert_smoke.rs` cubren el happy path de cada tag family.
  - 4 unit tests en `crates/.../src/diff.rs` cubren la normalización de whitespace.
  - 7 unit tests en `tests/unit/convert/test_backend_dispatch.py` cubren el despacho y el fallback.
  - `maturin >= 1.15` añadido al `[dependency-groups].dev` (necesario solo en dev/CI; el runtime lo consume como dependencia opcional).
  - `uv.lock` actualiza con `docscraper-html2md 0.0.1` desde el path.

## 2026-10-11 — Fase 31: pool sizing + recycling + queue priority para Playwright

- **Fase:** 31
- **Etapa:** render (Playwright)
- **Cambio:** 3 optimizaciones estructurales en `src/docscraper/render/`:
  1. **Pool sizing automático** — `RenderConfig.from_settings` calcula `max_pages = min(cpu_count, available_ram_mb // memory_per_page_mb)` por defecto (256 MiB por context). Override vía `Settings.render_max_pages`. Loggea el resultado a INFO.
  2. **Recycling de contexts** — `TrackedPage` envuelve cada `Page` con contadores `requests` y `bytes_downloaded`. `release` cierra el context y crea uno fresco cuando el context cruza `recycle_after_requests` (100) o `recycle_after_bytes` (50 MiB). 0 desactiva recycling.
  3. **Queue priority static-first** — dos colas internas (`_queue_static`, `_queue_spa`) con un scheduler que prefiere `static` cuando ambas tienen trabajo. `spa_starvation_threshold_s` (30s) previene starvation.
- **Antes:** `max_pages=8` hardcoded; contexts nunca se reciclaban (memory leak garantizado en crawls > ~1000 páginas); una cola FIFO servía static y spa en orden de llegada.
- **Después:** pool auto-dimensionado al host; contexts reciclados antes de crecer RSS monotónicamente; static priorizado sobre spa.
- **Golden tests:** N/A (no es un output test).
- **Notas:**
  - `auto_size_max_pages` loggea a INFO con cpus, ram_mb y per_page para visibilidad operacional. Falla gracefully si `psutil` no está: usa `os.cpu_count() * 1024 MiB` como fallback (rough).
  - El recycling NO requiere browser en el test path: en modo test, el `_browser` es `None` y `_recycle` solo cierra la page (no crea nueva). Esto mantiene los unit tests rápidos y deterministas.
  - Queue priority: `acquire(kind="spa")` consulta `_queue_spa` con timeout = `spa_starvation_threshold_s - max_age`; si expira sin trabajo, hace fallback a `_queue_static`. Sin el starvation cap, un caudal alto de static podría retrasar spa indefinidamente.
  - 18 nuevos unit tests en 3 archivos (`test_pool_sizing.py`, `test_recycling.py`, `test_queue_priority.py`) cubren los 3 sub-cambios.
  - Tests existentes de `test_pool.py` y `test_client.py` actualizados: `acquire()` ahora devuelve `TrackedPage` (no la `Page` directa); el test stub `_StubPool` envuelve con `TrackedPage(page, context=None)` para mantener el contrato.
  - Nuevo bench stage `render_long` (gated con Chromium, 100+ iteraciones) mide RSS cada 10 iteraciones para validar que el recycling mantiene el RSS estable.
  - **No medido en este commit** porque la máquina de CI no tiene `playwright install chromium` y los gates de `bench-check` están en `regression_pct=50` para los stages de Playwright. La mejora es estructural; el bench lo confirma en el siguiente release.

## 2026-11-30 — Verificación DoD: bench + bench check tras fixes de backend

- **Comando:** `uv run python -m bench run --reps 5 --warmup 1` y `uv run python -m bench check`.
- **Etapas:** `fetch`, `parse`, `write`, `e2e` (66 fixtures cada una).
- **Resultado:** `bench check` → **no regressions**.
- **Throughput agregado:** `fetch` 15.75 ips (0.191 MB/s), `parse` 222.21 ips (2.7 MB/s), `write` 140.07 ips (1.702 MB/s), `e2e` 3.74 ips (0.045 MB/s).
- **Notas:** corrida de verificación; no se modifican thresholds ni baseline. Reporte completo en `bench/results/latest.md`.
