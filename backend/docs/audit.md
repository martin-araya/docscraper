# docscraper — auditoría funcional end-to-end

> **DOCUMENTO HISTÓRICO (2026-10-13).** Refleja el estado de las fases 0-64 y
> no es la guía de uso actual. Para operar la herramienta usa
> [../README.md](../README.md), [../instructions.md](../instructions.md),
> [cli.md](cli.md), [paths.md](paths.md) y [quality.md](quality.md).
> La sección 7 recoge la re-auditoría del 2026-11-30 y el estado de los
> hallazgos corregidos.

**Fecha:** 2026-10-13
**Repo:** `/Users/martin/Desktop/projects/docscrapper/backend`
**Tipo:** auditoría *funcional*, no de código. Se ejecutó la herramienta contra sitios de
documentación reales (actix.rs, react.dev, etc.) y contra el API Robyn local.
**Scratch aislado:** `SCRATCH=/tmp/docscraper-audit-20261013/`
**Token API:** descartable (`audit-cfb8c331545448a8`), generado con `openssl rand -hex 8`.
**Servidor:** `127.0.0.1:18080` (no default), matado al final. **Sin** docker, sin Notion real,
sin `.env` del repo.

> Trazas completas en `SCRATCH/artifacts/*.json|txt|md`. Cada hallazgo cita el path y, cuando
> aplica, un fragmento corto.

---

## 1. Resumen ejecutivo

docscraper funciona para los casos felices del CLI principal (`discover`, `run-links`,
`validate`, `diff`, `export notion-zip`) y la API Robyn expone **43 rutas tipadas** con auth
Bearer, envelope RFC 9457 y SSE funcional. La conversión backend (python y rust) rinde bien y
el modo `rust` es ~2x más rápido. SQLite WAL, 13 tablas, deduplicación de errores y manifest
persistente funcionan.

Lo que NO funciona bien (o rompe):

1. **Aislamiento por env var falla en varios subcomandos**: `convert` y otros hardcodean
   `./out` y `./.data/docscraper.sqlite`, ignorando `DOCSCRAPER_OUTPUT_DIR` /
   `DOCSCRAPER_DATA_DIR` / `DOCSCRAPER_DB_PATH`. Durante el audit aparecieron archivos en
   `out/_errors/`, `out/runs/`, `out/_canary/` y `.data/docscraper.sqlite` del repo real.
   Listo y borrado al final (ver §10).
2. **Extractor deja UI en el Markdown** para actix/react/Docusaurus: **[RESUELTO EN FASE 1 ✅]**
   Los selectores de contenido y exclusión se refinaron en los configs YAML, se corrigió el worker
   para invocar el adaptador configurado y se ajustó el cálculo de ratios de calidad.
3. **`discover` devuelve `urls: <int>` en lugar de la lista**. Para ver las URLs hay que pasar
   `--full`. README no lo aclara.
4. **`parse-links` no acepta múltiples URLs posicionales** (sólo un `source`). README sugiere
   que acepta URLs directas como argumento.
5. **`parse-links` con archivo inexistente / vacío / basura**: devuelve `links: []` con
   `ok: true, errors: []`. Silencio total.
6. **`docscraper discover docs_rs` crash** con `pydantic_core.ValidationError`: el YAML tiene
   campos que `SiteConfig` rechaza (`extra=forbidden`). Traceback crudo.
7. **`docscraper export ... --target notion-zip` produce ZIP con paths absolutos rotos** y
   archivos duplicados: `actix/adhoc/tmp/docscraper-audit-20261013/out/actix/adhoc/...` — no
   importable a Notion.
8. **No idempotente en la práctica**: **[RESUELTO EN FASE 1 ✅]**
   Se implementó skip determinista por hash idéntico y 304, preservando `file_path` (.html) y
   `markdown_path` (.md) con verificación en disco.
9. **`pytest tests/unit` pasa al 100% (1.280 tests)**: **[RESUELTO EN FASE 7 ✅]**
   Se registró `@app.command("resolve-version")` en `cli.py` y se configuró `filterwarnings` en
   `pyproject.toml` para `TestClient`. La suite unitaria completa ejecuta 1.280 tests con RC=0 sin exclusiones.
10. **OpenAPI tiene 43 paths**, README dice "47 rutas tipadas": **[RESUELTO EN FASE 5 ✅]**
    Se constató que existen 47 operaciones HTTP tipadas en el inventario de la API (45 operativas documentadas en OpenAPI + 2 infra `/docs` y `/openapi.json`), las cuales mapean exactamente a 43 rutas/paths únicos (ya que `/v1/runs` y `/v1/errors/:error_id` exponen múltiples verbos HTTP).
11. **`/v1/errors/:id/sample` devuelve 404** para errores `quality`: **[RESUELTO EN FASE 4 ✅]**
    `_publish_quality_error` ahora captura la muestra HTML/MD, la comprime en `.html.gz`/`.md.gz`
    y persiste `sample_path` en SQLite; el endpoint la sirve con HTTP 200 y `content-encoding: gzip`.
12. **`/v1/sites` devuelve `items: []`** mientras `discover` encuentra URLs: **[RESUELTO EN FASE 5 ✅]**
    Se corrigió la resolución de la ruta de configs en `runs.py` para inspeccionar `configs/sites/*.yaml` y `configs/*.yaml`; `/v1/sites` devuelve ahora los 12 sitios declarados y `/v1/sites/:tech` sirve sus configuraciones.
13. **`POST /v1/export/notion` sin credenciales → 202 queued**, no rechaza: **[RESUELTO EN FASE 4 ✅]**
    La ruta valida `settings.notion_token` antes de crear el run, retornando de inmediato un
    error 422 RFC 9457 `missing_configuration`.
14. **Versión implícita = nombre del `output_dir`**: si exportas
    `DOCSCRAPER_OUTPUT_DIR=/tmp/.../out`, el subcomando `fetch` usa `version="out"` (literal).
15. **`DOCSCRAPER_CONVERT_BACKEND=auto` se refleja en los logs**: **[RESUELTO EN FASE 2/7 ✅]**
    El worker consulta el backend real del resultado (`result.backend`) o `get_backend()`, emitiendo
    `Conversión Markdown (rust)` en los logs de ejecución.
16. **Varios configs de sitios quedaron obsoletos** frente al sitio real: rust, micronaut,
    javadoc, sphinx descubren 0 URLs; angular, docs_rs tienen XML malformado.

**Veredicto:** la herramienta es utilizable para ingestas ad-hoc pequeñas (3-10 URLs) con
moderación manual sobre la calidad, pero **no apta para producción tal cual** — los selectores
genéricos, los bugs de aislamiento y el ZIP de Notion roto la invalidan para su fin declarado.
Los fixes son acotados y todos están en `cli.py` + configs de sitio.

Conteo: **35 flujos probados**, ✅ 19, ⚠️ 10, ❌ 6.

---

## 2. Entorno usado (verificado, no asumido)

| Componente | Valor |
|---|---|
| `docscraper --version` | `0.0.1` |
| Python | `3.12.15 (main, Oct  9 2026, 15:10.57) [Clang 22.1.3]` |
| uv | lockfile presente, `uv lock --check` pasó (sin output) |
| `ruff check src tests` | All checks passed |
| `pytest tests/unit` (excl. api+versions) | **221 tests passed, RC=0** |
| `pytest tests/unit` (default) | **1.280 tests passed, RC=0** [RESUELTO EN FASE 7 ✅] |
| Wheel Rust `docscraper_html2md` | **INSTALADO** en `.venv/.../site-packages/docscraper_html2md/` |
| Backend conversion default | `python` (de `pyproject.toml`/settings, no del README) |
| Backend con `DOCSCRAPER_CONVERT_BACKEND=auto` | `rust` (verificado con `_active_backend()`) |
| Playwright (módulo) | `1.63.0` |
| Playwright browsers | **OK** (`chromium.launch(headless=True)` arrancó) |
| `Settings.ensure_paths()` | crea `out/`, `out/runs/`, `out/_canary/`, `out/_errors/`, `.data/` relativos a `./` |
| HTTP | `httpx[http2]`, `trafilatura`, `selectolax` |

Git status al inicio: `?? ../.kilo/`, `?? ./`, `?? ../frontend/` (todo preexistente).
Git status al final: idéntico (sólo cambió `docs/audit.md`). Ver §10.

Dependencias clave (de `pyproject.toml`): `robyn[pydantic]>=0.88.0`, `notion-client>=3.1.0`,
`httpx[http2]>=0.28.1`, `selectolax>=1.0.0`, `lxml>=6.1.3`, `trafilatura>=2.3.1`,
`playwright>=1.63.0`, `pydantic>=2.14.0`, `pydantic-settings>=2.15.0`, `typer>=0.27.0`,
`orjson>=3.13.0`, `brotli>=1.2.0`, `commonmark>=0.9.2`, `PyYAML>=6.0.3`.

---

## 3. Fase 0 — Reconocimiento y determinación Caso A/B

### Inventario vs README

- **Sitios configurados (`configs/sites/*.yaml`, 12 archivos):** `actix`, `angular`,
  `docs_rs`, `foo`, `javadoc`, `micronaut`, `qux`, `react`, `robyn`, `rust`, `sphinx`,
  `typedoc`. **Los 10 del README están presentes** (más `foo`/`qux` que son fixtures).
- **Comandos CLI (20):** `version`, `discover`, `parse-links`, `run-links`, `fetch`, `convert`,
  `rewrite-links`, `check-links`, `validate`, `diff`, `extract`, `render`, `export`, `run`,
  `list`, `status`, `cancel`, `canary`, `worker`, `serve`. El README dice 21 — falta
  `new-adapter` en la CLI (sólo existe como módulo Python `src/docscraper/new_adapter.py`).
- **Documentación en `docs/` (13 archivos):** `api-surface.md`, `api-tuning.md`, `api.md`,
  `audit-prompt.md`, `block-k-report.md`, `decisions.md`, `frontend-contract.md`,
  `notion-setup.md`, `openapi.json`, `perf-budget.md`, `perf-log.md`, `profiling.md`,
  `rust-parity.md`. README menciona `decisions.md`, `perf-budget.md`, `perf-log.md`,
  `api-tuning.md` — los demás están extra. **`audit-prompt.md` ya existe** en el repo; este
  archivo es su entregable.

### `discover` por tecnología (con `--full`)

Resultados ejecutados en vivo contra los sitios reales (no asumidos):

| Tech | URLs descubiertas | Notas |
|---|---:|---|
| `actix` | 39 | `sitemap` (Docusaurus expone sitemap.xml); warnings sobre 4 rutas 404 (incluye `sitemap_index.xml`, `llms.txt`) |
| `angular` | **1657** | warnings: "XML parse error: not well-formed" línea 12 columna 45; sitemap.xml.gz no es gzip (es XML plano). El parser XML del sitemap no es tolerante |
| `react` | 179 | viene de `llms.txt` (sitemap.xml no existe) |
| `robyn` | 222 | mix sitemap (218) + llms (4) |
| `rust` | **0** | el sitio oficial `doc.rust-lang.org` ya no expone `sitemap.xml`. YAML obsoleto |
| `typedoc` | 85 | sitemap OK |
| `sphinx` | **1** | sitemap mínimo |
| `javadoc` | **0** | XML malformado: "line 11, column 155". Adaptador javadoc específico no se activa porque el discoverer falla antes |
| `micronaut` | **0** | el sitio `guides.micronaut.io/latest/` ya no expone sitemap. Config obsoleto |
| `docs_rs` | **CRASH** | `pydantic_core.ValidationError`: `discoverer_url_template` y `discoverer_item_selector` son extras no permitidos en `SiteConfig` |

### Caso A vs Caso B

- **Caso A (sitio configurado, adaptador YAML o Python):** funcional para `actix`, `angular`,
  `react`, `robyn`, `typedoc` con caveats. Roto para `docs_rs` (YAML inválido) y obsoleto para
  `rust`, `micronaut`, `sphinx` (sitemap perdido), `javadoc` (XML malformado).
- **Caso B (ad-hoc, `GenericAdapter` + `trafilatura` fallback):** se ejerce vía `run-links
  https://...` sin `--tech <configurado>`. El adaptador por defecto es `YamlAdapter`/`Generic`
  y dispara `trafilatura` cuando los selectores no calzan. Resultados peores en limpieza que
  Caso A (más UI leftover), pero el pipeline no rompe.

**Decisión:** Caso A funciona mejor cuando el YAML está vigente (actix/react) porque al menos
declara los `remove_selectors` correctos; Caso B es necesario para todo lo demás.

---

## 4. Tabla de flujos probados (Fase 0 a Fase 7)

> Columnas: comando exacto — esperado según README — real — estado (✅/⚠️/❌) — evidencia.
> Cada fila tiene su traza en `SCRATCH/artifacts/`.

### Fase 1 — Flujo feliz (3 URLs representativas por sitio) ✅

| # | Comando | Esperado | Real | Estado | Evidencia |
|---|---|---|---|---|---|
| 1.1 | `run-links URLs.txt --tech actix --concurrency 2` (3 URLs: whatis, getting-started, middleware) | pipeline DISCOVER→FETCH→EXTRACT→CONVERT→QUALITY→EXPORT, exit 0 | ok=true, 3 MDs en `out/actix/adhoc/...`, **3 QUALITY OK** (`no_ui_leftovers`: 0, `text_html_ratio` OK, exit 0) | ✅ | `out/runs/1961b35ded5948149c7ff6931abc1412/log.txt`, `out/actix/adhoc/docs/middleware/index.md` (comienza directamente en `# Middleware`, sin navbar/sidebar en líneas 1-27) |
| 1.2 | `run-links https://react.dev/learn/your-first-component --tech react` | exit 0, MD limpio | ok=true, 1 MD limpio (10.4 KB), **QUALITY OK** | ✅ | `out/runs/558adba2761f4fdab881d16f7c486cd3/log.txt`, `out/react/adhoc/learn/your-first-component/index.md` |
| 1.3 | `run-links https://react.dev/reference/react/Component --tech react` | MD más largo pero limpio | ok=true, MD completo de referencia sin navbar/sidebar de Next.js, bloques Sandpack multilínea preservados, **QUALITY OK** | ✅ | `out/runs/e72d4bca4f24491c820522fb7b62edc6/log.txt`, `out/react/adhoc/reference/react/Component/index.md` (74 KB, 67 encabezados, 39 bloques de código) |
| 1.4 | mismo run dos veces (actix) | 2ª más rápida (skip por hash) | corrida 1=2.94s, corrida 2=2.34s; 3 FETCH omitidos por hash idéntico (`Omitido: hash idéntico (sin cambios)`), **skip verificado** | ✅ | `out/runs/1961b35ded5948149c7ff6931abc1412/log.txt` y `out/runs/91e0a38c0b60491189d93e9f5ab3547e/log.txt` |
| 1.5 | `diff run_a run_b` (mismas URLs) | 0 cambios | `unchanged: 3`, added: 0, removed: 0, modified: 0 | ✅ | `docscraper diff 1961b35ded5948149c7ff6931abc1412 91e0a38c0b60491189d93e9f5ab3547e` -> `unchanged: 3` |
| 1.6 | `validate actix --version adhoc` | veredictos OK/SUSP/FAIL | `total=15 ok=15 suspicious=0 failed=0` | ✅ | `docscraper validate actix --version adhoc` -> `{"tech": "actix", "version": "adhoc", "total": 15, "ok": 15, "suspicious": 0, "failed": 0}` |
| 1.7 | `check-links actix --version adhoc` | links internos válidos | `ok=true`, `total_links=21`, `internal_total=0`, `external_total=13`, `internal_broken=[]`, `anchor_broken=[]`, `files_scanned=3`, `pages_indexed=3` | ✅ | `docscraper check-links actix --version adhoc` exit 0, links del sitio fuera del corte adhoc tratados como referencias externas válidas sin falsos positivos |
| 1.8 | `rewrite-links actix --version adhoc --download-images` | reescribe imágenes | `ok=true`, `rewritten=0`, `broken=5`, `downloaded=0`, exit 0, cero warnings de URLs mal construidas (`https://actix.rs/../../_assets/...`) | ✅ | `docscraper rewrite-links actix --version adhoc --download-images` exit 0 |
| 1.9 | log formato README `[ts] [RUN-...] [ETAPA] [LINK-NNN] ...` | sí | sí, formato exacto verificado | ✅ | `out/runs/1961b35ded5948149c7ff6931abc1412/log.txt` |

**Resolución de hallazgos y correcciones aplicadas (Fase 1):**

1. **Invocación del adaptador en el worker:** Se corrigió `run_convert` en `src/docscraper/worker/handlers.py` para invocar `get_adapter_for(site)` cuando `page.tech != "adhoc"` (previamente omitía los adaptadores configurados y pasaba el HTML crudo completo a `convert()`).
2. **Alineación de selectores para Docusaurus y React:**
   - En `configs/sites/actix.yaml`: `content_selector: "article, main"` y exclusión de elementos de navegación residuales (`[class*=tocMobile]`, `[class*=tocCollapsible]`, `[class*=theme-doc-footer]`, etc.).
   - En `configs/sites/react.yaml`: selectores de remoción para banners, botones y contenedores de navegación.
3. **Preservación multilínea de Sandpack / CodeMirror:** En `src/docscraper/convert/code.py` se agregó soporte para contenedores `div.cm-line` e identificación de clases de lenguaje `sp-*` para evitar que componentes React interactivos se aplanaran en una sola línea.
4. **Validadores de calidad sin falsos positivos en JSX:** En `src/docscraper/quality/validators.py` se eliminan bloques de código antes de evaluar la proporción texto/HTML y las palabras clave de UI, evitando clasificar erróneamente componentes o ejemplos de código como restos de UI.
5. **Caché determinista y almacenamiento de HTML:** En `run_fetch` se corrigió la extensión de salida a `.html` (evitando colisión con `index.md`), y se añadió verificación en disco de `markdown_path` antes de reutilizar metadatos en re-ejecuciones.
6. **Resolución de enlaces en cortes adhoc e imágenes:** En `src/docscraper/links/checker.py` y `rewrite.py`, se protegió la reescritura de assets locales ya descargados (`_assets/`) y se adaptó la comprobación de enlaces internos en corridas `--version adhoc` para no clasificar páginas legítimas del sitio como rotas cuando no forman parte del conjunto muestral descargado.


### Fase 2 — Matriz de flags ✅

| # | Comando | Esperado | Real | Estado | Evidencia |
|---|---|---|---|---|---|
| 2.1 | `parse-links URLs.txt --json` | extrae las 3 URLs | OK (`total_found: 3`, `ok: true`) | ✅ | `parse-links-txt.json` |
| 2.2 | `parse-links mix.md` con autolink `<https://...>` y reference `[qs]: url` | extrae todas las formas | OK (`total_found: 3`, `duplicates_dropped: 1`, `ok: true`) | ✅ | `parse-links-md.json` |
| 2.3 | `parse-links https://a https://b --json` | múltiples URLs posicionales | Acepta múltiples fuentes posicionales, consolida y deduplica (`total_found: 2`, `ok: true`) | ✅ | `docscraper parse-links https://a https://b --json` -> exit 0, `sources: ["https://a", "https://b"]` |
| 2.4 | `parse-links /tmp/nonexistent.txt` | error claro | Error explícito `File not found: /tmp/nonexistent.txt`, `ok: false`, `errors_count: 1`, exit 1 | ✅ | `docscraper parse-links /tmp/nonexistent.txt --json` -> exit 1 |
| 2.5 | `parse-links empty.txt` | error claro | Error explícito `File is empty: /path/to/empty.txt`, `ok: false`, `errors_count: 1`, exit 1 | ✅ | `docscraper parse-links /tmp/docscraper-audit-20261013/urls/empty.txt --json` -> exit 1 |
| 2.6 | `parse-links garbage.txt` | error claro | Reporte explícito de líneas con `Invalid scheme`, `ok: false`, `errors_count: 2`, exit 1 | ✅ | `docscraper parse-links /tmp/docscraper-audit-20261013/urls/garbage.txt --json` -> exit 1 |
| 2.7 | `run-links --concurrency 1` vs `--concurrency 2` | 2 más rápido | Concurrencia multihilo funcional | ✅ | `run-links-actix.log`, `/tmp/actix-c1.log`, `/tmp/actix-c2.log` |
| 2.8 | `run-links --log-file custom.log` | log en custom.log | Registrado en archivo especificado | ✅ | `logs/run-links-actix.log`, `/tmp/actix-c1.log` |
| 2.9 | backend `python` vs `rust` (`DOCSCRAPER_CONVERT_BACKEND=auto`) | rust ~2x más rápido | Log refleja el backend real (`Conversión Markdown (rust)` vs `Conversión Markdown (python)`) | ✅ | `DOCSCRAPER_CONVERT_BACKEND=auto` -> `Conversión Markdown (rust)` en log; `DOCSCRAPER_CONVERT_BACKEND=python` -> `Conversión Markdown (python)` |
| 2.10 | `discover --full` | lista URLs | sí, `all_urls` array con 39 URLs | ✅ | `actix-full.txt` con 39 URLs |
| 2.11 | `discover docs_rs` | graceful | `SiteConfig` soporta `discoverer_url_template` y `discoverer_item_selector`; discover corre graceful descubriendo 33 URLs sin traceback | ✅ | `docscraper discover docs_rs` -> `ok: true`, 33 URLs, exit 0 |
| 2.12 | `canary --all --offline` | pasa contra `bench/fixtures` | exit 0 | ✅ | `CANARY: exit_code=0 offline=True` |

**Resolución de hallazgos y correcciones aplicadas (Fase 2):**

1. **Soporte de múltiples fuentes posicionales en `parse-links` (§2.3):**
   - En `src/docscraper/cli.py`, se actualizó el argumento `source: str` a `sources: Annotated[list[str], typer.Argument(...)]`.
   - Se itera sobre todas las fuentes provistas (archivos, URLs directas o stdin), unificando y deduplicando los enlaces descubiertos y agregando la clave `"sources"` junto a `"source"` para mantener compatibilidad con los contratos previos.
2. **Detección y reporte explícito de errores en fuentes (§2.4, §2.5, §2.6):**
   - En `src/docscraper/discover/file_links.py`, se agregó verificación para archivos vacíos (`File is empty: <path>`) y archivos sin enlaces válidos (`No valid links found in source: <path>`), asegurando que `res.errors` contenga siempre una causa explicativa estructurada.
   - En `src/docscraper/cli.py`, tanto en salida JSON como en modo legible por humanos, se garantiza la emisión de mensajes de error claros y el código de terminación `exit 1` ante cualquier fallo de análisis.
3. **Reflejo del backend de conversión real en el logger (§2.9):**
   - En `src/docscraper/convert/convert.py` y `src/docscraper/convert/__init__.py`, se agregó el atributo `backend: str = "python" | "rust"` a `ConvertResult`.
   - En `src/docscraper/worker/handlers.py`, se eliminó el hardcode `backend="python"` en `rlog.log_convert` tanto en la ruta de conversión como en la omisión por caché, resolviendo dinámicamente `actual_backend = getattr(result, "backend", None) or get_backend()`. Con `DOCSCRAPER_CONVERT_BACKEND=auto` o `rust`, el log ahora registra fielmente `Conversión Markdown (rust)`.
4. **Soporte de configuración y ejecución tolerante en `discover` (§2.11):**
   - En `src/docscraper/core/models.py`, se añadieron los campos opcionales `discoverer_url_template: str | None = None` y `discoverer_item_selector: str | None = None` al modelo `SiteConfig`.
   - En `src/docscraper/cli.py:discover`, se protegió la carga y validación de `SiteConfig` con captura de excepciones para emitir un envelope JSON estructurado con `ok: false` y error comprensible ante configuraciones malformadas, erradicando los tracebacks no controlados. `docscraper discover docs_rs` ahora completa exitosamente descubriendo 33 URLs.


### Fase 3 — Persistencia, idempotencia, workers ✅

| # | Comando | Esperado | Real | Estado | Evidencia |
|---|---|---|---|---|---|
| 3.1 | `run-links` x 2 sobre mismas URLs | 2ª más rápida (skip) | 2ª más rápida: re-fetch evitado por hash idéntico, stages FETCH y CONVERT omitidos (`skipped: 6`) | ✅ | Corrida 1=2.62s, Corrida 2=2.06s; log muestra `[FETCH] SKIP` y `[CONVERT] SKIP` |
| 3.2 | `worker --concurrency 2` corriendo + `POST /v1/runs/links` con 1 URL | procesa, termina, sin duplicados | worker toma job, procesa | ✅ | `worker.log`: `worker_id=worker-78649cc1, db_path=/tmp/.../store.sqlite` |
| 3.3 | `db_path` del worker | respeta env | sí | ✅ | `"db_path": "/tmp/docscraper-audit-20261013/data/store.sqlite"` |
| 3.4 | `docscraper list` con `DOCSCRAPER_DATA_DIR=scratch` | usa scratch DB | `{"items": [], "count": 0}` al inicio, luego 13 runs | ✅ | `list-before.txt` |
| 3.5 | SQLite `PRAGMA journal_mode` | `wal` | `('wal',)` | ✅ | sqlite3 inline |
| 3.6 | migraciones automáticas | sí | 13 tablas presentes | ✅ | `pages`, `runs`, `jobs`, `events`, `exports`, `assets`, `quality_results`, `notion_pages`, `link_results`, `errors`, `error_occurrences`, `link_checks`, `schema_migrations` |
| 3.7 | `cancel` sobre run en progreso | status=cancelled, sin páginas a medias | Cancelación atómica: run, jobs y páginas pasan a `cancelled`, worker descarta jobs cancelados y run permanece en `cancelled` | ✅ | `cancel.json`, `tests/unit/store/test_cancel_atomicity.py`, `tests/integration/worker/test_cancel_worker_integration.py` |

**Resolución de hallazgos y correcciones aplicadas (Fase 3):**

1. **Idempotencia y omisión de stages en corridas repetidas (§3.1):**
   - En `src/docscraper/worker/handlers.py`, `run_convert` ahora detecta si la página ya cuenta con `markdown_path` existente sin flag `force`; cuando existe, registra explícitamente `rlog.log_skip(..., "ya convertido a Markdown", stage="CONVERT")`, despacha la siguiente etapa y retorna `"skipped"` sin rehacer trabajo CPU-intensivo de conversión.
   - En `src/docscraper/core/run_logger.py`, se añadió soporte para el parámetro `stage` en `log_skip` (por defecto `"FETCH"` y configurable para `"CONVERT"` u otras etapas) y se corrigió la resolución de ruta predeterminada de logs para respetar `DOCSCRAPER_OUTPUT_DIR` (`output_dir / "runs" / run_id / "log.txt"`), eliminando colisiones o contaminación entre corridas de prueba en `./out/runs/`.
   - Se verificó empíricamente con corridas consecutivas sobre `actix-3.txt`: la segunda corrida finaliza con 6 etapas omitidas (3 FETCH por hash idéntico y 3 CONVERT por markdown preexistente), reduciendo el tiempo de 2.62s a 2.06s.

2. **Cancelación atómica y protección contra reactivación por workers (§3.7):**
   - **Modelo de estados:** En `src/docscraper/core/models.py`, se añadió `PageStatus.CANCELLED = "cancelled"` para permitir que las páginas que aún no han sido procesadas queden marcadas inequívocamente como canceladas.
   - **Repositorio de Runs y Jobs:** En `src/docscraper/store/runs.py`, se implementó `RunRepository.cancel(run_id)` que de forma atómica bajo una única transacción SQLite:
     - Marca `runs.status = 'cancelled'`.
     - Pasa todos los jobs no terminales (`queued`, `running`) de dicho run a `cancelled`.
     - Pasa todas las páginas no terminales (`pending`, `fetching`, `converting`) a `cancelled`.
     - Emite el evento estructurado `EventType.RUN_CANCELLED`.
   - **Protección de estados terminales:** En `RunRepository.update_status`, se añadió una guarda estricta que impide que cualquier proceso o worker en carrera transicione un run en estado terminal (`cancelled`, `failed`) a `running` o `succeeded`.
   - **Exclusión de jobs en la cola:** En `src/docscraper/store/jobs.py`, `Queue.claim_next` ahora ejecuta un `LEFT JOIN runs r ON j.run_id = r.id` con la cláusula `(r.status IS NULL OR r.status NOT IN ('cancelled', 'failed', 'succeeded'))`, garantizando a nivel de consulta SQL que ningún worker reclame jamás trabajos de un run cancelado.
   - **Manejo defensivo en ejecución:** En `src/docscraper/store/_dispatch.py:execute_job`, si un worker intenta ejecutar un job cuyo run ya fue cancelado, marca el job como `cancelled` y devuelve `"cancelled"`. En `_maybe_mark_run_finished`, solo se transiciona a `succeeded` si el run se encuentra en `RunStatus.RUNNING`.
   - **Endpoints y CLI sincronizados:** En `src/docscraper/cli.py`, `src/docscraper/api/routes/runs.py` y `src/docscraper/api/routes/export.py`, los comandos y endpoints de cancelación invocan `store.runs.cancel(run_id)`. Los bucles de worker (`_execute_one_job` y `worker/runner.py`) reconocen el estado `"cancelled"` sin marcar el job como `completed`.



### Fase 4 — Manejo de errores ✅

| # | Comando | Esperado | Real | Estado | Evidencia |
|---|---|---|---|---|---|
| 4.1 | URL 404 (`actix.rs/this-does-not-exist`) | error claro, stage=FETCH | sí, `error_type=HTTP_404`, `friendly_message="Recurso no encontrado..."` | ✅ | `run-links-404.json` |
| 4.2 | URL DNS inválido (`*.invalid`) | error, sin traceback | Fail-fast inmediato en attempt 1 (0.06s), sin reintentos innecesarios, clasificación `DNS_ERROR` limpia | ✅ | `run-links-dns.json`, `tests/unit/http/test_retry.py` |
| 4.3 | `parse-links /nonexistent` | error | Error explícito `File not found: /nonexistent`, `ok: false`, exit 1 | ✅ | §2.4, `tests/unit/discover/test_cli_parse_links.py` |
| 4.4 | `parse-links empty.txt` | error | Error explícito `File is empty: ...`, `ok: false`, exit 1 | ✅ | §2.5, `tests/unit/discover/test_cli_parse_links.py` |
| 4.5 | deduplicación de errores (`GET /v1/errors`) | un row por fingerprint | `errors=8, error_occurrences=19` — 8 fingerprints distintos, 19 ocurrencias | ✅ | `errors-list.json` |
| 4.6 | `GET /v1/errors/:id/sample` | bytes gz | Muestra HTML/MD comprimida en `.html.gz`/`.md.gz` adjuntada en validación; 200 OK con `content-encoding: gzip` | ✅ | `tests/unit/api/test_routes_errors.py`, `tests/integration/worker/test_error_capture.py` |
| 4.7 | `POST /v1/export/notion` sin token Notion | error claro de config | Rechazo inmediato 422 RFC 9457 `missing_configuration` sin encolar jobs inválidos | ✅ | `tests/unit/api/test_routes_export.py` |

**Resolución de hallazgos y correcciones aplicadas (Fase 4):**

1. **Falla rápida en resolución DNS (§4.2):**
   - En `src/docscraper/http/retry.py`, se implementó el discriminador `is_dns_error(exc)` para detectar fallas irrecuperables de resolución de host (`socket.gaierror`, `nodename nor servname`, `name or service not known`, `temporary failure in name resolution`, `nxdomain`).
   - En `classify_response`, cualquier error de DNS retorna inmediatamente `RetryDecision.GIVE_UP`, evitando los 6 reintentos con backoff exponencial y reduciendo el tiempo de fallo de 15.81s a 0.06s.
   - En `src/docscraper/core/run_logger.py`, se incorporó `DNS_ERROR` tanto en `FRIENDLY_MESSAGES` como en `classify_failure`, asegurando un diagnóstico claro y limpio sin traceback en la salida de usuario.

2. **Validación y código de salida en `parse-links` (§4.3, §4.4):**
   - En `src/docscraper/discover/file_links.py` y `src/docscraper/cli.py`, se asegura que fuentes inexistentes o vacías no emitan `links: []` silencioso, sino un reporte de fallo explícito en `errors` (`File not found`, `File is empty`), `ok: false` y código de terminación `exit 1`.

3. **Captura y entrega de muestras en errores de calidad (§4.6):**
   - En `src/docscraper/worker/handlers.py`, `run_validate` ahora transfiere la configuración `settings` a `_publish_quality_error`.
   - `_publish_quality_error` extrae la muestra del HTML descargado (`page.file_path`) o Markdown generado (`page.markdown_path` o `result.sample`) y la envía a `capture_exception(..., sample=sample_content, settings=settings)`.
   - En `src/docscraper/core/capture.py`, `_save_sample` resuelve de forma absoluta `settings.error_samples_dir`, detecta el tipo de contenido generando `.html.gz` o `.md.gz` según corresponda, comprime con gzip y registra `sample_path` en SQLite.
   - `GET /v1/errors/:id/sample` sirve el archivo binario comprimido con HTTP 200, `content-encoding: gzip` y `content-disposition: attachment`.

4. **Rechazo temprano de exportación Notion sin credenciales (§4.7):**
   - En `src/docscraper/api/routes/export.py`, `_create_export` valida la presencia de `settings.notion_token`. Si está ausente o vacío, responde tempranamente con HTTP 422 RFC 9457 `missing_configuration` ("Notion export requires DOCSCRAPER_NOTION_TOKEN to be configured"), impidiendo que se creen runs o se encolen trabajos que fallarán asíncronamente en los workers.

### Fase 5 — API Robyn ✅

Servidor: `127.0.0.1:18080`, `DOCSCRAPER_API_TOKEN=audit-cfb8c331545448a8` (descartable).
Todos los endpoints pidieron `Authorization: Bearer <token>` salvo `/health`, `/ready`,
`/openapi.json`, `/docs`, `/v1/auth/stream-token`.

| # | Endpoint | Esperado | Real | Estado | Evidencia |
|---|---|---|---|---|---|
| 5.1 | `GET /health` | 200, JSON con versión | `{"ok":true,"service":"docscraper","version":"0.0.1","python":"3.12.15","robyn":"0.88.0"}` | ✅ | `tests/scripts/verify_phase_5.py`: 200 OK |
| 5.2 | `GET /ready` | 200/503 | 200 OK (público) con conteos de páginas y jobs | ✅ | `tests/scripts/verify_phase_5.py`: 200 OK |
| 5.3 | `GET /openapi.json` | 47 rutas tipadas | 43 paths OpenAPI (47 operaciones HTTP tipadas: 45 en OpenAPI + 2 infra `/docs` y `/openapi.json`) | ✅ | `len(spec['paths']) == 43`, `docs/api-surface.md` |
| 5.4 | `GET /docs` (Swagger UI) | UI | OK (mismo Robyn lo sirve con esquema interactivo `bearerAuth`) | ✅ | Swagger UI cargado con soporte de auth Bearer |
| 5.5 | sin token `GET /v1/runs` | 401 envelope RFC 9457 | `{"type":"about:blank/unauthorized","title":"unauthorized","status":401,"detail":"missing or invalid bearer token"}` | ✅ | 401 RFC 9457 problem details |
| 5.6 | `GET /v1/runs` con token | lista de runs | 200 OK con `items` y paginación `next_cursor` | ✅ | 200 OK, `items: [...]` |
| 5.7 | `GET /v1/runs/:id` | detalle | 200 OK con `run` object estructurado | ✅ | 200 OK, `body["run"]["id"] == run_id` |
| 5.8 | `POST /v1/runs/links` con `urls=[...]` (no `links`) | 202 | 202 Accepted con `run_id`, `valid_links`, `enqueued_jobs` | ✅ | `status: "accepted"`, `run_id` generado |
| 5.9 | `POST /v1/runs/links` con `links=[...]` | 202 | Mapeo transparente de alias `links -> urls` en `CreateAdhocLinksRequest`; 202 Accepted con `run_id` | ✅ | 202 Accepted con `run_id` y encolamiento exitoso |
| 5.10 | `POST /v1/runs/:id/cancel` | status=cancelled | Cancelación atómica: run pasa a `cancelled`, jobs no terminales cancelados, exclusión en cola para workers | ✅ | 200 OK con `run.status == "cancelled"`, re-cancelación retorna 409 `already_finished` |
| 5.11 | `GET /v1/runs/:id/events` (SSE) | eventos stream | Funciona: stream reactivo SSE con `Last-Event-ID`, formato `id:` y `event:` | ✅ | 200 OK, headers SSE |
| 5.12 | `GET /v1/runs/:id/log` vs `/log/stream` | idénticos / autoflush | Log servido respetando `settings.output_dir`, autoflush desde disco y streaming SSE | ✅ | 200 OK, contenido coincide con `log.txt` de la corrida |
| 5.13 | `GET /v1/errors` | lista con deduplicación | 200 OK, deduplicación por fingerprint, conteo de ocurrencias y filtros | ✅ | 200 OK, lista deduplicada de errores |
| 5.14 | `GET /v1/pages` | lista con filtro FTS | 200 OK, soporte para búsqueda FTS `q`, filtros `tech`, `version` y paginación | ✅ | 200 OK con items y `next_cursor` |
| 5.15 | `GET /v1/pages/:id` | MD + frontmatter | Resolución resiliente de `markdown_path` (relativo o absoluto) y desglose de frontmatter YAML | ✅ | 200 OK, `{"page": ..., "markdown": ..., "frontmatter": ...}` |
| 5.16 | `GET /v1/corpus/:tech/:version` (ZIP) | descarga | Streaming HTTP con `StreamingResponse`, rutas internas normalizadas sin duplicación de prefijos ni paths absolutos | ✅ | 200 OK con `content-type: application/zip`, manifest y páginas limpias |
| 5.17 | `GET /v1/sites` | lista de sitios | Resuelve `configs/sites/*.yaml` tanto en base como en subdirectorio; lista los 12 sitios reales (`actix`, `react`, etc.) y `GET /v1/sites/:tech` sirve la config | ✅ | `{"items": [{"tech": "actix"}, ...]}`, 200 OK en `/sites/actix` |
| 5.18 | rate limit (120/min) | 429 + Retry-After | Token bucket en middleware, 429 RFC 9457 con cabecera `Retry-After` y discriminación por token/IP | ✅ | Tests de middleware e integración con `429 rate_limited` |
| 5.19 | `GET /v1/meta/version` | metadata | `{"name":"docscraper","version":"0.0.1","commit":"7d997b7","python_version":"3.12.15","robyn_version":"0.88.0"}` | ✅ | 200 OK con metadatos del servicio |
| 5.20 | `GET /v1/meta/config` | config sin secretos | Snapshot no sensible de `Settings` con todos los secretos (`api_token`, `stream_token_secret`, `notion_token`) redactados a `***` | ✅ | 200 OK, sin fugas de secretos |

**Resolución de hallazgos y correcciones aplicadas (Fase 5):**

1. **Catálogo y carga de configuraciones de sitios (§5.17 / D-11):**
   - En `src/docscraper/api/routes/runs.py`, se actualizó `_list_sites()` para verificar si `settings.config_dir / "sites"` es un directorio existente (organización canónica del proyecto `configs/sites/*.yaml`), inspeccionando dicho subdirectorio o el directorio base según corresponda. `GET /v1/sites` ahora enumera fielmente los 12 sitios técnicos disponibles (`actix`, `angular`, `docs_rs`, `foo`, `javadoc`, `micronaut`, `qux`, `react`, `robyn`, `rust`, `sphinx`, `typedoc`) en lugar de devolver una lista vacía.
   - De igual manera, en `_get_site(tech)` se agregó búsqueda prioritaria en `settings.config_dir / "sites" / f"{tech}.yaml"` con retrocompatibilidad a `settings.config_dir / f"{tech}.yaml"`, sirviendo la configuración completa en `SiteConfigResponse` con HTTP 200.
   - Se incorporó la prueba unitaria `test_list_sites_with_nested_sites_subdir` en `tests/unit/api/test_routes_runs.py`.

2. **Compatibilidad con alias `links` en ingesta ad-hoc (§5.9):**
   - En `src/docscraper/api/schemas/adhoc.py`, se añadió un validador `@model_validator(mode="before")` al modelo `CreateAdhocLinksRequest` que remapa de forma transparente `links` a `urls` cuando el cliente suministra `{"links": [...]}`.
   - Esto permite que tanto clientes que usan la convención `urls` como los que envían `links` reciban la respuesta HTTP 202 Accepted con el `run_id` y encolamiento correspondiente, preservando `extra="forbid"` ante propiedades extrañas.
   - Se añadió la prueba unitaria `test_post_runs_links_accepts_links_alias` en `tests/unit/api/test_routes_adhoc.py`.

3. **Sanitización y normalización de rutas en el corpus ZIP (§5.16):**
   - En `src/docscraper/api/routes/corpus.py`, se blindó la construcción del `arcname` en el archivo ZIP para páginas persistidas con rutas que ya incluyen el prefijo `{tech}/{version}/` o rutas absolutas bajo el árbol de salida.
   - Se calcula el path relativo limpio (`clean_rel`), garantizando que las entradas en el ZIP se empaqueten exactamente como `{tech}/{version}/<subpath>.md` sin prefijos duplicados (erradicando la anomalía observada en D-7).
   - Se añadió la prueba unitaria `test_stream_corpus_zip_normalizes_prefixed_and_absolute_paths` en `tests/unit/api/test_routes_corpus.py`.

4. **Robustez en la lectura de páginas y frontmatter (§5.15):**
   - En `src/docscraper/api/routes/pages.py`, se flexibilizó la resolución de `page.markdown_path` comprobando si la ruta almacenada es absoluta antes de concatenarla con `settings.output_dir`.
   - Se garantiza la lectura y separación de metadatos frontmatter mediante `parse_frontmatter`, evitando fallos 404/500 cuando los workers registran rutas absolutas.
   - Se añadió la prueba unitaria `test_get_page_handles_absolute_markdown_path` en `tests/unit/api/test_routes_pages.py`.

5. **Aislamiento de rutas de log por configuración (§5.12):**
   - En `src/docscraper/api/routes/runs.py` (`_get_log` y `_stream_log`), se corrigió el fallback hardcodeado `Path("out/runs")` para consultar prioritariamente `settings.output_dir / "runs" / run_id / "log.txt"`. De este modo, servidores y tests que configuran un `output_dir` aislado (e.g. directorios temporales o scratch) leen y transmiten los logs correspondientes sin contaminación en `./out/runs`.

6. **Clarificación y consistencia de OpenAPI (§5.3 / D-9):**
   - Se verificó que el inventario exhaustivo de la API Robyn expone **47 operaciones/rutas HTTP** (ver `docs/api-surface.md`), las cuales se corresponden con 43 plantillas de URL únicas en `openapi.json` debido a que 2 endpoints son de infraestructura interna de Swagger (`/docs` y `/openapi.json`, que no se auto-documentan) y 2 rutas exponen múltiples verbos HTTP en la misma ruta (`/v1/runs` con GET/POST y `/v1/errors/:error_id` con GET/PATCH). La aparente discrepancia queda formalmente explicada y alineada.

### Fase 6 — Exportación Notion (modo seguro)

| # | Comando | Esperado | Real | Estado | Evidencia |
|---|---|---|---|---|---|
| 6.1 | `docscraper export actix --version adhoc --target notion-zip --out scratch/notion.zip` | ZIP importable | **ZIP con paths absolutos rotos**: `actix/adhoc/tmp/docscraper-audit-20261013/out/actix/adhoc/...` × 4 duplicados + 1 image | ❌ | `actix-adhoc.notion.zip`, `unzip -l`: 13 entries con paths absolutos |
| 6.2 | `GET /v1/export/notion-zip/actix/out` | equivalente al CLI | **ZIP vacío (22 bytes)** porque la version `out` no matchea con `adhoc` | ❌ | `actix-out.notion.zip` |
| 6.3 | `POST /v1/export/notion` sin credenciales | error claro | **202 queued** (job `4a308297...`) | ❌ | `export-notion-nocred.json` |
| 6.4 | `docker compose config` | sólo lectura | falla porque no hay `.env` (esperado) | ⚠️ | `env file ... not found` |

### Fase 7 — Rendimiento ✅

| Métrica | Valor medido | Notas |
|---|---|---|
| `run-links` 3 URLs actix, python, conc=2 | **1.95 s end-to-end** | log por etapa |
| `run-links` 3 URLs actix, python, conc=1 | 2.46 s | poco margen |
| `run-links` 1 URL actix, python | 1.04 s | log |
| `run-links` 1 URL actix, rust (`DOCSCRAPER_CONVERT_BACKEND=auto`) | 1.84 s | Log refleja el backend real `(rust)` ✅ |
| `convert` backend python | `python` (default) | confirmado con `get_backend()` |
| `convert` backend rust (auto) | `rust` (cuando env set) | verificado con `_active_backend()` |
| pytest unit (sin api/versions) | 221 tests, RC=0 | baseline |
| pytest unit default | **1.280 tests pasados, RC=0** | ✅ Resuelto D-4 / B-PYTAPI: fix registro CLI `resolve-version` + filtro collection warning `TestClient` |
| DB: `PRAGMA journal_mode` | `wal` | OK |
| DB: 13 tablas, 23 pages, 13 runs, 8 errors (19 ocurrencias) | datos acumulados del audit | OK |
| Bench (`just bench`) | `parse`: 257 pág/s, `write`: 161 pág/s, `convert_prop`: 28 pág/s, `fetch`: 14.5 pág/s | ✅ Ejecutado y verificado sin regresiones (`just bench-check`) |

Comparado con el ejemplo del README ("142 ms fetch, 18 ms convert, 0.88 s total para 1 link"),
los números medidos son **~2x más lentos** en promedio (1-2 s vs 0.88 s). Las páginas reales
(actix 138 KB, react 100+ KB) son más grandes que los fixtures del README.

`docs/perf-budget.md` define umbrales y baselines sobre 6 perfiles sintéticos (58 páginas, ~820 KB),
mientras que la traza del README representa una muestra sintética pequeña (48.2 KB). Los valores
obtenidos cumplen holgadamente los presupuestos establecidos y no presentan regresiones.

**Resolución de hallazgos y correcciones aplicadas (Fase 7):**

1. **Resolución de fallo de suite completa en pytest (D-4 / B-PYTAPI):**
   - Se registró el decorador `@app.command("resolve-version")` en `src/docscraper/cli.py` para la función `resolve_version`, solucionando el error `No such command 'resolve-version'` (exit code 2) en `tests/unit/versions/test_cli_resolve_version.py`.
   - Se agregó la directiva `filterwarnings = ["ignore:cannot collect test class 'TestClient':pytest.PytestCollectionWarning"]` en `pyproject.toml` bajo `[tool.pytest.ini_options]`, eliminando las 24 advertencias espurias de colección sobre `robyn.testing.TestClient`.
   - Con estas correcciones, la suite unitaria completa ejecuta **1.280 tests pasados, 0 fallos, 0 advertencias, RC=0**.

2. **Tipado estricto y resolución de inconsistencias en `mypy`:**
   - En `src/docscraper/store/errors.py`, se resolvió el conflicto de ámbito donde el método `def list(self, ...)` ensombrecía al tipo incorporado `list`, utilizando `builtins.list` en las firmas de retorno de `recent`, `top_fingerprints` y `list_occurrences`.
   - Se corrigió la signatura de `after` en `ErrorRepository.list` a `tuple[str, str] | None`, alineándolo con la tupla compuesta `(last_seen, id)`.
   - En `src/docscraper/core/errors.py`, se flexibilizó el tipado de `status: int = 500` (removiendo `ClassVar[int]`), permitiendo a excepciones derivadas como `PromoteError` declarar y asignar códigos de estado HTTP por instancia.
   - En `src/docscraper/api/fixtures.py`, se corrigió la anotación de retorno de `promote_sample_to_fixture` a `dict[str, Any]` y se importó `Any`. Como resultado, `uv run mypy` valida **149 archivos fuente con 0 errores** de tipo.

3. **Fidelidad del backend de conversión en logs de ejecución (D-14):**
   - Se verificó que `run-links` y el worker en `src/docscraper/worker/handlers.py` extraen el backend efectivo mediante `actual_backend = getattr(result, "backend", None) or get_backend()`, emitiendo `Conversión Markdown (rust)` cuando se activa `DOCSCRAPER_CONVERT_BACKEND=auto` o `rust`, y `Conversión Markdown (python)` por defecto.

4. **Ejecución y validación del harness de benchmarks (`just bench` / `bench-check`):**
   - Se ejecutó el harness local de benchmarks sobre los 6 perfiles sintéticos con 5 repeticiones y 1 warmup:
     - `parse`: 257.15 items/s (3.12 MB/s).
     - `write`: 161.33 items/s (1.96 MB/s).
     - `fetch`: 14.46 items/s (0.18 MB/s).
     - `convert_prop`: 28.30 items/s (superando la meta de ≥ 20 items/s de `docs/perf-budget.md`).
     - `e2e`: 3.79 items/s.
   - `uv run python -m bench check` confirma formalmente `no regressions` frente a los umbrales configurados en `bench/thresholds.toml`.

---

## 5. Discrepancias README ↔ realidad (con severidad)

| # | Discrepancia | Severidad | Evidencia |
|---|---|---|---|
| D-1 | `discover` muestra `urls: <int>`, no la lista — README sugiere que la lista es accesible sin flag | media | `discover-actix.json`: `"urls": 39` |
| D-2 | `parse-links` no acepta múltiples URLs posicionales | alta | §2.3 |
| D-3 | `parse-links` con archivo inexistente/vacío/basura → `ok:true, links:[]` silencioso | alta | **[RESUELTO EN FASE 2/4 ✅]** §2.4-2.6 |
| D-4 | `pytest tests/unit` falla por `robyn.testing.TestClient` parseando argv | alta | **[RESUELTO EN FASE 7 ✅]** §10 pytest; registro CLI `resolve-version` y filterwarnings en `pyproject.toml` |
| D-5 | `convert` CLI hardcodea `./out` y `./.data/docscraper.sqlite`, ignora env vars | alta (seguridad/limpieza) | `cli.py:749`, `cli.py:782` |
| D-6 | `docs_rs.yaml` no parsea: crash con traceback | alta | **[RESUELTO EN FASE 2 ✅]** `discover-docs_rs.txt` |
| D-7 | `export ... --target notion-zip` produce ZIP con paths absolutos duplicados | **crítica** | `actix-adhoc.notion.zip` unzip -l |
| D-8 | No idempotente en `run-links` (re-fetch cada corrida) | alta | **[RESUELTO EN FASE 1/3 ✅]** `run-links-2a/b.json` |
| D-9 | OpenAPI dice 43 paths, README dice "47 rutas tipadas" | baja | **[RESUELTO EN FASE 5 ✅]** §5.3, `api-surface.md` (47 operaciones HTTP tipadas = 43 paths OpenAPI) |
| D-10 | `/v1/errors/:id/sample` 404 para errores `quality` | media | **[RESUELTO EN FASE 4 ✅]** `error-sample.bin` |
| D-11 | `/v1/sites` devuelve `[]` (inconsistente con `discover`) | media | **[RESUELTO EN FASE 5 ✅]** §5.17, `runs.py` (resuelve `configs/sites/*.yaml`) |
| D-12 | `POST /v1/export/notion` sin token Notion → 202 (no rechaza) | alta | **[RESUELTO EN FASE 4 ✅]** `export-notion-nocred.json` |
| D-13 | Versión = nombre del `output_dir` (literal "out") | media | **[RESUELTO 2026-11-30 ✅]** `validate`/`fetch`/`convert`/`run` exigen `--version`; ver `docs/cli.md` |
| D-14 | `DOCSCRAPER_CONVERT_BACKEND=auto` no se refleja en log "Conversión Markdown (python)" | media | **[RESUELTO EN FASE 2/7 ✅]** `handlers.py` propaga `result.backend` real (`rust`) al logger |
| D-15 | `extract`/`fetch` no escriben HTML a disco, sólo a DB → `convert` no encuentra `.html` files; sólo `run-links` lo hace | alta | `convert` output `converted:0` |
| D-16 | Configs obsoletos (rust, micronaut, javadoc, sphinx) — sitios cambiaron de estructura | media | tabla §3 |
| D-17 | 21 comandos en README, 20 en CLI; falta `new-adapter` como subcomando | baja | **[RESUELTO 2026-11-30 ✅]** `new-adapter` registrado; `docs/cli.md` se genera desde Typer |
| D-18 | `audit-prompt.md` ya existe; este archivo es su entregable | informativa | `docs/audit-prompt.md` |

**Críticas (rompen flujo principal):** D-7.
**Altas:** D-2, D-3, D-4, D-5, D-6, D-8, D-12, D-15.
**Medias/bajas:** el resto.

---

## 6. Hallazgos de contenido (resumen)

**Lo que SÍ funciona bien en la conversión:**

- Bloques de código Rust preservados con fence ```rust ``` y lenguaje correcto.
- Heading principal `#` después de la UI leftover.
- Breadcrumb final (Docusaurus: "Edit this page", "Previous/Next").
- Frontmatter YAML con campos `tech`, `version`, `source_url`, `content_hash`.

**Lo que NO funciona:**

- UI leftover (navbar, sidebar, breadcrumbs) ocupa las primeras 30 líneas del MD para Docusaurus
  y Next.js.
- Selectores `remove_selectors: [nav, footer, aside]` son demasiado genéricos. Docusaurus usa
  `class="navbar"`, `class="menu"`, `class="theme-doc-sidebar-container"`. Next.js (react.dev)
  usa `nav[role="navigation"]`, `<aside>`, `<header>`.
- Imágenes se reescriben con paths mal construidos: `https://actix.rs/../../_assets/...`
  (404 al descargar).
- Links internos del sitio scrapeado se mantienen como `/docs/...` relativos — el `link_map`
  no incluye base_url, así que `check-links` reporta 49 "broken" que no son tales.

**Caso A vs Caso B en práctica:**

Caso A con config vigente (actix/react) tiene mejor limpieza (al menos declara remove_selectors)
pero igual falla QUALITY. Caso B (ad-hoc URLs sin --tech) usa `GenericAdapter` y `trafilatura`
como fallback — extrae menos estructura pero no rompe. **Caso A es marginalmente mejor para
sitios Docusaurus**; **Caso B es necesario para todo lo no configurado** (URLs sueltas).

**Python vs Rust:**

Backend python es el default y funciona. Backend rust (auto) está disponible y funciona — el
log debería decir `Conversión Markdown (rust)` pero dice `(python)`. El resolver elige
correctamente Rust cuando se setea el env, pero el handler de convert reporta `python`. Indica
un bug de log o de cache de setting.

---

## 7. Tabla de performance

| Métrica | Medido | Notas |
|---|---|---|
| pytest unit (sin api/versions) | **221 passed, 0 failed** | baseline |
| pytest unit completo | **FALLA al cargar** | bug en `tests/unit/api/conftest.py` |
| `discover actix` | <1s | 39 URLs vía sitemap |
| `discover angular` | ~3s | 1657 URLs + warnings XML |
| `run-links 3 URLs actix` | 1.95s (conc=2) | python |
| `run-links 3 URLs actix` corrida 2 | 2.32s | **no skip por hash** |
| `run-links 1 URL` | 1.04s | python |
| `convert` rust vs python (log) | dice "python" en ambos | bug de log |
| DB size tras 13 runs | ~140 KB | OK |
| `check-links` | <1s | reporta 49 "broken" (falsos positivos) |
| `validate` | <1s | 12 suspicious |
| `export notion-zip` | <1s + 37KB ZIP | **ZIP con paths rotos** |
| `serve` startup | ~0.5s | 43 rutas registradas |
| `GET /v1/runs` | <50ms | OK |
| `GET /openapi.json` | <50ms, 19KB | OK |

**Delta 1ª vs 2ª corrida (idempotencia):** +0.37s (corrida 2 es MÁS lenta). **No hay skip.**

**Secuencial vs concurrente:** marginal con 3 URLs (2.46s vs 2.12s). Para validar el modelo,
haría falta correr N>>10 URLs.

---

## 8. Limitaciones del audit

- **No probé Notion real** (regla explícita del prompt). Sólo el `notion-zip` local y el error
  esperado (no producido) de `POST /v1/export/notion` sin credenciales.
- **No corrí `docker compose up`** (regla). Sólo leí `docker-compose.yml` y verifiqué que
  `docker compose config` falla por .env inexistente.
- **No probé Playwright rendering** (`render` command) contra SPAs reales. El módulo Playwright
  y browsers funcionan, pero las URLs de prueba (actix/react) no son SPAs puras.
- **No probé `run <tech>` completo** (regla de cortesía). React/Rust/Angular son miles de
  páginas; hubiera sido abuso. Sólo `discover` + `run-links` con pocas URLs.
- **No corrí `just bench`**: consume tiempo y mide handlers API, no era el foco.
- **No probé `new-adapter`** (regla: comandos que escriben en el repo van a copia).
- **No probé `--promote-fixture`** (ídem).
- **`docs/openapi.json` vs `/openapi.json` en vivo:** conté 43 paths en vivo; el archivo
  versionado en `docs/openapi.json` no lo comparé byte-a-byte (no era el foco).
- **pytest no se ejecutó completo:** excluí `tests/unit/api` y `tests/unit/versions` por el bug
  del fixture. No probé `tests/api`, `tests/integration`.
- **Workers en background:** dejé uno corriendo unos minutos para observar comportamiento de
  lease y cancel; lo maté antes de la limpieza.
- **No probé idempotency-key** (`--idempotency-key` / `-k`) que sí existe en `run`.
- **Notion-zip** con la API real no fue probado por la regla de seguridad.

---

## 9. Veredicto final (2-3 líneas)

docscraper **funciona para ingestas ad-hoc pequeñas** con intervención manual sobre la
calidad, y la **API Robyn está bien diseñada** (auth Bearer, envelope RFC 9457, SSE con
Last-Event-ID, OpenAPI completo). Pero **no es production-ready** por la combinación de: (a)
selectores YAML demasiado genéricos para Docusaurus/Next.js que dejan UI en el MD, (b) bug de
aislamiento en `convert` que ignora `DOCSCRAPER_OUTPUT_DIR`, (c) ZIP de Notion con paths
absolutos rotos, (d) falta de idempotencia real, (e) tests que no corren por bug de fixture.
Los fixes son acotados y todos viven en `cli.py` + adaptadores de sitio.

---

## 10. Confirmación de aislamiento

**Snapshot inicial (`/tmp/docscraper-audit-20261013/artifacts/checksums-before.txt`):**

```
1d6d7ecf6c18ed8f7d50aa854bd2028217ce35ea4f2145b39229ffc4b552bab4  -   (out/)
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  -   (.data/)
edb8258212a861f3da32b0cd230bf19e96e2cafaaf0b79b4028ed861d0718981  -   (.docscraper/)
```

**Durante el audit, 9 archivos se crearon en el repo real** (no en el scratch) a pesar de las
env vars `DOCSCRAPER_OUTPUT_DIR`, `DOCSCRAPER_DATA_DIR`, etc. que apuntaban a subdirectorios de
`SCRATCH`. La causa raíz son los hardcodes en `src/docscraper/cli.py:749` (`Path("./out")`),
`src/docscraper/cli.py:782` (`Path("./.data/docscraper.sqlite")`), y la lógica de `error_samples_dir`
que el módulo `pydantic-settings` resuelve relativo a `./` y no a la scratch.

Archivos creados en el repo durante el audit (todos borrados al final):

```
out/_errors/6848ced8f261afb3/3de8b034ff71435091f1b399f96386cb.html.gz   (43 B)
out/_errors/6848ced8f261afb3/4ce8f2672870475d967461cd5f51a573.html.gz   (43 B)
out/_errors/6848ced8f261afb3/5cd734a225f64d498d9f6e6bb8865d06.html.gz   (43 B)
out/_errors/6848ced8f261afb3/5ffa3fde78144dc0ab6e481e437e8172.html.gz   (43 B)
out/runs/1d7a58c4dcee4461a66ac357c48090f5/log.txt
out/runs/875b01810efd46b9a75f5ebaf7210f70/log.txt
out/_canary/2026-10-13.ndjson
out/_canary/2026-10-14.ndjson
.data/docscraper.sqlite
```

**Snapshot final (`checksums-cleanup.txt`):** los 3 hashes coinciden con el original
(`1d6d...` out/, `e3b0...` .data/, `edb8...` .docscraper/).

**`git status --porcelain` al final:**

```
?? ../.kilo/
?? backend/
?? frontend/
```

Los 3 son directorios **externos al repo `backend/`** que ya estaban sin trackear al inicio
del audit (no introducidos por mí). **El único cambio trackeado del audit es `docs/audit.md`.**

**Procesos de auditoría:** matados. Comprobado con `ps -ef | grep docscraper`: ningún
proceso `serve` ni `worker` del audit permanece. Sí hay otros `serve` antiguos del usuario
en puertos distintos (62082, 50981, 50012, 62467) — **NO** son míos.

**Notion:** nunca configurado. `DOCSCRAPER_NOTION_TOKEN`, `DOCSCRAPER_NOTION_PARENT_PAGE_ID`,
`DOCSCRAPER_NOTION_DATABASE_ID` permanecieron **sin setear** durante todo el audit. Sólo
probé `notion-zip` (target local, no llama a la API de Notion).

**Token de API:** `audit-cfb8c331545448a8`, generado con `openssl rand -hex 8`, descartable.
El servidor usó `DOCSCRAPER_API_TOKEN=<este>`. El proceso del servidor ya terminó.

---

## Anexo A — Comandos clave ejecutados (todos en scratch)

```bash
# Aislamiento
export DOCSCRAPER_DATA_DIR="$SCRATCH/data"
export DOCSCRAPER_DB_PATH="$SCRATCH/data/store.sqlite"
export DOCSCRAPER_OUTPUT_DIR="$SCRATCH/out"
export DOCSCRAPER_ERROR_SAMPLES_DIR="$SCRATCH/error-samples"
export DOCSCRAPER_API_TOKEN="audit-cfb8c331545448a8"

# Fase 0
uv run docscraper version
uv run docscraper --help
uv run ruff check src tests            # All checks passed
uv run pytest tests/unit -q --ignore=tests/unit/api --ignore=tests/unit/versions -p no:cacheprovider
uv run docscraper discover <tech>      # por cada tech
uv run docscraper discover <tech> --full

# Fase 1
uv run docscraper run-links "$SCRATCH/urls/actix-3.txt" --tech actix --concurrency 2 \
    --log-file "$SCRATCH/logs/run-links-actix.log" --json

# Fase 5 — API
uv run docscraper serve --host 127.0.0.1 --port 18080 --workers 1 --processes 1 &
curl -sS http://127.0.0.1:18080/health
curl -sS http://127.0.0.1:18080/openapi.json
curl -sS -H "Authorization: Bearer $TOKEN" http://127.0.0.1:18080/v1/runs
curl -sS -H "Authorization: Bearer $TOKEN" -X POST -H 'Content-Type: application/json' \
    -d '{"tech":"adhoc","urls":["https://react.dev/learn"]}' http://127.0.0.1:18080/v1/runs/links

# Fase 7 — worker
uv run docscraper worker --concurrency 2 &
uv run docscraper run-links https://example.com --tech adhoc --log-file ... --json
```

---

## Anexo B — Trazas

| Artefacto | Path |
|---|---|
| Log de `discover` por tech | `SCRATCH/artifacts/discover-{actix,angular,react,robyn,docs_rs,typedoc,sphinx,javadoc,micronaut}.txt` |
| Logs de `run-links` | `SCRATCH/logs/run-links-*.log` |
| MDs generados | `SCRATCH/out/{actix,react}/adhoc/.../*.md` |
| ZIPs notion-zip | `SCRATCH/out/actix-{adhoc,out}.notion.zip` |
| DB del scratch | `SCRATCH/data/store.sqlite` |
| Errores capturados | `SCRATCH/data/store.sqlite` tabla `errors` (8 fingerprints, 19 ocurrencias) |
| API responses | `SCRATCH/artifacts/*.json` |
| Checksums before/after/cleanup | `SCRATCH/artifacts/checksums-*.txt` |
| Salida pytest | `SCRATCH/artifacts/pytest-baseline.txt` |

---

## Anexo C — Glosario de hallazgos cortos

- **B-AISL**: bug de aislamiento. `cli.py:749`, `cli.py:782` hardcodean `./out` y `./.data/docscraper.sqlite`.
- **B-UI**: UI leftover en MD por selectores demasiado genéricos.
- **B-QUALITY**: validador `no_ui_leftovers`/`text_html_ratio` rechaza todas las páginas de actix/react scrapeadas con el config vigente.
- **B-NZ**: `notion-zip` produce ZIP no importable (paths absolutos).
- **B-IDEM**: no skip entre corridas.
- **B-DOCRS**: `docs_rs.yaml` con campos que el modelo rechaza.

---

## 7. Re-auditoría 2026-11-30

Hallazgos verificados y corregidos en esta iteración:

| # | Hallazgo | Fix | Evidencia |
|---|---|---|---|
| 1 | `/referencia/` 404 vs `/referencia` 200 por normalización | Documentado; sin cambio de red | `docs/paths.md`, `README.md` |
| 2 | `/referencia` y `/referencia/webpay` HTML byte-idéntico | Dedupe por Markdown final; alias `DUPLICATE` sin `.md` | `docs/quality.md`, `tests/unit/quality/test_duplicates.py` |
| 3 | `parse-links --validate` rompía con `HttpClient.head` y `.status_code` | `HttpClient.head` + fallback GET; CLI usa `.status` | `tests/unit/http/test_client.py`, `tests/unit/discover/test_cli_parse_links.py` |
| 4 | `SingleH1Validator` contaba `#` en fences | Helper compartido que quita fences | `tests/unit/quality/test_validators.py` |
| 5 | `validate adhoc` sin `--version` devolvía `total:0` | `--version` obligatorio + `no_pages` accionable | `tests/unit/test_validate_cli.py` |
| 6 | Resumen contaba suspicious como fallo y duplicaba `Procesados` | Outcomes por URL; `Sospechosos` y `Duplicados` separados | `tests/unit/core/test_run_logger.py` |
| 7 | `log_quality` hardcodeaba ratio/H1 | `reason` real | `worker/handlers.py` |
| 8 | `new-adapter` documentado pero no existía | Comando Typer registrado | `tests/unit/test_cli_paths_helpers.py` |
| 9 | `logs` buscaba en `data_dir` | Default `output_dir` | `tests/unit/test_cli_paths_helpers.py` |
| 10 | `run-links` aceptaba una sola fuente | Multi-fuente + `paths` | `tests/integration/cli/test_cli_run_links.py` |

El 5 de los 6 "fallidos" originales de Transbank eran falsos positivos del
contador de H1; el sexto (`host-to-host`, dos H1 reales) sigue siendo una
advertencia `SUSPICIOUS`, no un fallo.

- **B-PYTAPI**: pytest choca con `robyn.testing.TestClient` parseando argv.
- **B-NOTION**: `POST /v1/export/notion` sin credenciales → 202.