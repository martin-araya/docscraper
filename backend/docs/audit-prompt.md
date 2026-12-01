Quiero que pruebes el flujo end-to-end de docscraper contra sitios de documentación reales y produzcas
docs/audit.md evaluando qué tan bien funciona en la práctica. No es una auditoría de código — es correr
la herramienta de verdad (CLI, workers, API Robyn, exportación) y documentar qué pasó.

Repo: /Users/martin/Desktop/projects/docscrapper/backend   (todos los comandos con `uv run` desde ahí)

## Reglas de seguridad — no negociables

- Hay datos reales del usuario en el repo: `out/` (runs, `_canary`, `_errors`), `.data/` y
  `.docscraper/store.sqlite`. NUNCA los escribas, muevas ni borres. Todo el audit corre aislado en:
  `SCRATCH=/tmp/docscraper-audit-$(date +%Y%m%d)/`  (creálo vos).
- Aislamiento obligatorio: en CADA comando y proceso (serve, worker, CLI) exportá antes
  `DOCSCRAPER_DATA_DIR`, `DOCSCRAPER_DB_PATH`, `DOCSCRAPER_OUTPUT_DIR`, `DOCSCRAPER_ERROR_SAMPLES_DIR`
  apuntando a subdirectorios de `$SCRATCH`. Antes de empezar, verificá con un comando inocuo
  (ej. `docscraper list`) que realmente escribe en el scratch y no en `./out` ni `./.data`.
  Tomá checksum/mtime de `out/`, `.data/` y `.docscraper/` antes y después del audit y reportá que no cambiaron.
- Citá SIEMPRE las rutas entre comillas.
- NO configures ni uses `DOCSCRAPER_NOTION_TOKEN`, `DOCSCRAPER_NOTION_PARENT_PAGE_ID`,
  `DOCSCRAPER_NOTION_DATABASE_ID`. Si existe un `.env` real en el repo, no lo leas ni lo imprimas:
  corré con `env -i` + solo las variables que vos definas (PATH, HOME, las DOCSCRAPER_* del scratch)
  y/o desde un cwd sin `.env` (Settings lee `.env` del cwd). Cero llamadas a la API de Notion:
  solo se prueba `notion-zip` (local) y el error esperado de `POST /v1/export/notion` sin credenciales.
- Token de API: generá uno descartable (`DOCSCRAPER_API_TOKEN=audit-$(openssl rand -hex 8)`). Nunca lo
  pegues en audit.md ni uses el token real del usuario.
- Servidor: `serve` solo en `127.0.0.1` y en un puerto no default (ej. 18080, NO 8080). Al terminar,
  matá todos los procesos `serve` y `worker` que lanzaste y confirmalo con `ps`.
- Docker: NO ejecutes `just docker-build/up/down` ni `docker compose up`. Solo lectura
  (`docker compose config`, leer Dockerfile).
- Cortesía de red (esto pega a sitios reales de terceros): máx. ~10 páginas por sitio, `--concurrency` ≤ 2,
  respetar robots.txt, nada de `docscraper run <tech>` completo (React/Rust/Angular son miles de páginas).
  Si un comando no tiene forma de limitarse, usá `discover` (solo sitemap) o `run-links` con pocas URLs.
- Comandos que escriben dentro del repo (`new-adapter` crea `configs/sites/*.yaml` y tests;
  `POST /v1/errors/:id/promote-fixture` escribe fixtures): hacelos SOLO sobre una copia
  (`git worktree add "$SCRATCH/repo-copy"` o `cp -R`), nunca en el repo real. Al final corré `git status`
  en el repo real y confirmá que solo cambió `docs/audit.md`.
- Antes de correr cualquier receta de `just` (bench, contract-check, regression, canary, notion-*),
  leé la receta en el `justfile` y confirmá que no toca datos reales ni Notion. Si no estás seguro,
  pará y preguntame.
- Si un comando pide confirmación interactiva o parece que va a modificar algo fuera del scratch, pará y preguntame.

## Fase 0 — Reconocimiento (determina el resto del plan)

1. Entorno: `uv sync`, `uv lock --check`, `uv run docscraper version`, versión de Python, `uv run ruff check`,
   `uv run pytest tests/unit -q` (baseline de tests, solo reportá resultado). Confirmá si el wheel Rust
   (`docscraper_html2md`) está instalado y cuál es `DOCSCRAPER_CONVERT_BACKEND` efectivo (default `python`).
   Playwright: ¿instalado, con browsers descargados? Confirmá con el comando real, no lo asumas.
2. Inventario: listá `configs/sites/*.yaml` y compará con las 10 tecnologías que el README dice soportar
   (`actix, angular, docs_rs, javadoc, micronaut, react, robyn, rust, sphinx, typedoc`). Compará los comandos de
   `docscraper --help` contra los 21 del README, y los docs listados en "Estructura del Proyecto" contra
   los que existen en `docs/`. Cualquier diferencia ya es un hallazgo.
3. Revisá `docscraper --help` de `run`, `run-links`, `discover`, `fetch`, `extract`, `convert`, `render`,
   `export`, `canary` para ver qué flags existen realmente (límite de páginas, `--dry-run`, `--log-file`, etc.)
   y decidí cómo acotar la carga de red según las reglas de cortesía.
4. DETERMINÁ explícitamente y documentalo en el audit ANTES de seguir:
   - Caso A: tecnología configurada (YAML + adaptador específico). Elegí 2-3 representativas
     (una sitemap-based tipo `actix`, una con adaptador Python complejo tipo `docs_rs` o `javadoc`, y una SPA
     tipo `react`) y confirmá con `discover` + `extract` sobre 1-2 URLs que el config sigue calzando con el
     sitio real (selectores vigentes).
   - Caso B: ingesta ad-hoc (`.txt`, `.md`, URLs directas) con `GenericAdapter` y fallback `trafilatura`.
   - Ambos casos se prueban, pero documentá cuál de los dos funciona mejor en la práctica y por qué.
   No asumas de entrada — basate en lo que devuelven los comandos.

## Fase 1 — Flujo feliz (scraping + conversión core)

Elegí 3 URLs representativas (página corta, mediana, larga/con muchos bloques de código y tablas) y
corré `run-links` con flags default hacia el scratch. Para cada una:
- Comando exacto, exit code, tiempo real total y por etapa (sacalo del `log.txt`: DISCOVER/FETCH/EXTRACT/CONVERT/QUALITY).
- Verificá que la estructura de salida coincide con lo documentado: corpus Markdown en `out/`, frontmatter YAML,
  `out/runs/<run_id>/log.txt`, y que el formato del log sigue el formato de traza del README
  (`[ts] [RUN-...] [ETAPA] [LINK-NNN] ...`).
- ABRÍ el .md generado y leelo de verdad, no solo confirmes que existe. Verificá contra la página original
  (curl del HTML o `docscraper fetch` + navegador): ¿se fueron nav/footer/sidebar? ¿los bloques de código se
  preservaron íntegros (indentación, lenguaje del fence)? ¿los tabs multivariante se conservaron? ¿las tablas
  son válidas? ¿la jerarquía de headings tiene sentido? ¿los enlaces internos se reescribieron de forma
  determinista y no apuntan a `https://` del sitio original cuando deberían ser relativos? ¿las imágenes
  se descargaron y los paths funcionan? ¿el frontmatter trae los campos útiles (título, url fuente, tech, versión)?
  Pegá 2-3 líneas de before/after como evidencia de cada punto — no reproduzcas la página entera.
- Corré el pipeline por etapas manualmente sobre una URL (`fetch` → `extract` → `convert` → `rewrite-links` →
  `check-links` → `validate`) y confirmá que el resultado coincide con el de `run-links`.
- Caso A: corré lo mismo sobre 1 URL de cada tecnología elegida en Fase 0 con `--tech` (o equivalente) y compará
  la calidad contra el `GenericAdapter` sobre la misma URL.

## Fase 2 — Matriz de flags y modos de entrada

Todo hacia el scratch, sin pisar runs anteriores.
- Formatos de entrada: `parse-links` (el dry-run documentado) sobre: un `.txt` con comentarios `#` y `[tech=rust]`
  inline, un `.md` con enlaces estándar + autolink `<https://...>` + reference links `[x][1]` + definición `[1]: ...`,
  URLs directas como argumento, y un archivo mixto con duplicados y URLs inválidas. Verificá que extrae
  exactamente lo que el README promete (incluido el título sugerido desde el texto visible del link) y que
  deduplica.
- `run-links`: `--concurrency 1` vs `2`, `--log-file` a ruta custom (¿el log aparece ahí y no en el default?),
  mismos links desde `.txt` vs `.md` vs argumentos (¿mismo resultado?).
- `render`: sobre una SPA real, comparado con `fetch`+`extract` (¿el fallback a Playwright se dispara solo
  y devuelve más contenido? ¿se loguea la razón?).
- Backend de conversión: repetí la misma URL con `DOCSCRAPER_CONVERT_BACKEND=python`, y con `rust`/`auto`
  si el wheel está instalado; diff del Markdown resultante y tiempo de CONVERT. Si el wheel no está instalado,
  documentá el error real de `rust` (¿claro o traceback?).
- `check-links`, `validate`, `diff` (comparar dos runs de las mismas URLs: debería reportar 0 cambios; luego
  alterar una página en una copia del corpus y confirmar que `diff` detecta modificada/agregada/eliminada).
- `new-adapter mitech` — SOLO en la copia del repo. Confirmá qué archivos genera y que el esqueleto de tests pasa/falla como se espera.

## Fase 3 — Persistencia, idempotencia y workers (reemplaza la caché)

El README promete estado persistente e idempotente en SQLite WAL. Verificalo:
1. Corré el mismo `run-links` dos veces: ¿se duplican páginas en la DB y en `out/`, o se actualizan?
   Medí tiempos de ambas corridas (delta 1ª vs 2ª) y reportá si hay algún mecanismo de skip/reuso.
2. `serve` + 2 workers (`worker --concurrency 2`) en paralelo, encolar un run con ~8 URLs: confirmá que no hay
   páginas procesadas dos veces (claim atómico), que el heartbeat se actualiza y que el run termina en estado final correcto.
3. Matá un worker con `kill -9` a mitad de un run: ¿otro worker o el reinicio recupera el job huérfano? ¿en cuánto tiempo?
4. `docscraper cancel <run_id>` sobre un run en progreso: ¿termina limpio, sin dejar `.tmp` ni páginas a medias?
5. Inspeccioná la DB del scratch (`sqlite3` solo lectura) y confirmá modo WAL (`PRAGMA journal_mode`) y que las migraciones automáticas corrieron.

## Fase 4 — Manejo de errores

Probá casos inválidos y documentá comportamiento real vs esperado (mensaje claro y accionable, exit code ≠ 0,
sin output parcial corrupto, sin traceback crudo):
- URL que da 404, URL con DNS inexistente (`.invalid`), URL que hace timeout, URL no-HTML (PDF/imagen), URL
  bloqueada por robots.txt (¿se respeta y se loguea?).
- `parse-links` / `run-links` con archivo inexistente, vacío, con extensión no soportada, y `.txt` con líneas basura.
- `run` con tecnología inexistente; `status` / `cancel` con run_id inexistente; `cancel` sobre un run ya terminado.
- `--log-file` o `DOCSCRAPER_OUTPUT_DIR` apuntando a un directorio sin permisos de escritura.
- Captura de errores (README): provocá el mismo fallo 3 veces y confirmá deduplicación por fingerprint en
  `GET /v1/errors`, que la muestra HTML se comprime y que los datos sensibles se redactan (probá con una
  URL que lleve un `?token=...` falso). `POST /v1/errors/:id/promote-fixture` SOLO en la copia del repo.
- `GET /v1/runs/:id/diagnostics` sobre un run con fallos mezclados: ¿el desglose por etapa y las recomendaciones son correctos y útiles?

Para cada uno: ¿el mensaje explica qué pasó y cómo corregirlo, o es un traceback? Eso también es un hallazgo.

## Fase 5 — API Robyn y plano de control

Con `serve` en el puerto del scratch y token descartable:
- `/health`, `/ready`, `/docs`, `/openapi.json`. Compará `/openapi.json` en vivo contra `docs/openapi.json` versionado
  (¿sincronizados?) y contá las rutas reales vs las "47 rutas tipadas" del README.
- Auth: request sin token, con token inválido, con token válido → códigos y forma del error (envelope RFC 9457).
- `POST /v1/runs/links` y `POST /v1/runs/upload-links` (.txt y .md; y un archivo de tipo inválido y uno que excede
  `api_max_body_bytes`); `GET /v1/runs` (paginación por cursor), `GET /v1/runs/:id`, `POST` cancel.
- SSE `GET /v1/runs/:id/events`: recibí eventos, cortá la conexión y reconectá con `Last-Event-ID` — ¿retoma sin
  duplicar ni perder? `GET /log` vs `log.txt` en disco (¿idénticos?), `GET /log/stream` en vivo (¿autoflush real, latencia?).
- Token efímero firmado para SSE de navegador (stream token): ¿se obtiene, funciona, expira a los 60s?
- `GET /v1/pages` (búsqueda FTS y filtros, `limit` sobre el máximo), `GET /v1/pages/:id` (Markdown + frontmatter),
  `GET /v1/corpus/:tech/:v` (descargá el ZIP en streaming y validalo con `unzip -t`).
- Rate limit (`api_rate_limit_per_minute`=120): confirmá el 429 y el header `Retry-After`.
- `/v1/meta/*` y `/v1/audit/*`: que respondan y devuelvan datos coherentes.
- Receta `just contract-check`: leela primero; correla solo si apunta al puerto/DB del scratch o la podés
  parametrizar. Si no, reproducí sus curls a mano contra tu servidor y decilo en el audit.

## Fase 6 — Exportación a Notion y Docker, en modo seguro

- `docscraper export <tech> --version <v> --target notion-zip --out "$SCRATCH/notion.zip"` y
  `GET /v1/export/notion-zip/:tech/:version`: ¿los dos ZIP son equivalentes? Abrilos (`unzip -l`), revisá que
  los `.md` sean importables (frontmatter, links, nombres de archivo seguros), `unzip -t`, y que correrlo dos veces
  sea determinista (checksum) o documentá por qué no.
- `POST /v1/export/notion` SIN credenciales de Notion: confirmá que responde un error claro (config faltante),
  no un 500 ni un intento de llamar a la API.
- Docker: solo `docker compose config` (si hay docker) y lectura del `Dockerfile`/`docker-compose.yml`:
  que los volúmenes (`out/`, SQLite) y env vars coincidan con lo que el README describe. NO construir ni levantar.

## Fase 7 — Rendimiento vs presupuesto

Leé `docs/perf-budget.md` y la receta `bench`/`bench-fast`/`bench-check`. Corré solo las que sean locales y seguras
(fixtures, sin red, sin tocar datos reales) y compará contra el presupuesto. Además reportá los tiempos reales
medidos en Fase 1 (fetch, extract, convert por página) contra los del ejemplo del README
(142 ms fetch, 18 ms convert, 0.88 s total para 1 link) y contra el presupuesto.

## Entregable: docs/audit.md

Estructura:
1. Resumen ejecutivo: cuántos flujos probados, cuántos ✅/⚠️/❌, veredicto general en 2-3 líneas.
2. Entorno usado: versión de docscraper, Python, uv, backend de conversión efectivo (python/rust), estado de
   Playwright y sus browsers, versiones de las dependencias clave (httpx, selectolax, trafilatura, robyn) tal cual
   las reportó el entorno — no asumidas. Confirmación de aislamiento (checksums de `out/`, `.data/`,
   `.docscraper/` antes/después, `git status` limpio salvo audit.md, procesos cerrados).
3. Determinación de la Fase 0 (Caso A / Caso B / ambos) con la evidencia que la sostiene.
4. Tabla por flujo probado: comando exacto — resultado esperado según el README — resultado real — estado
   (✅/⚠️/❌) — evidencia (path en el scratch, o snippet corto de stdout/stderr/log).
5. Hallazgos de contenido (Fase 1-2): fragmentos cortos de before/after de cada URL real, calidad por tipo de
   sitio, adaptador configurado vs `GenericAdapter`, python vs rust.
6. Tabla de performance: valores del README/perf-budget vs medidos, y el delta primera corrida vs repetida
   (idempotencia), y secuencial vs concurrente.
7. Discrepancias entre lo que el README promete y lo que realmente pasó (comandos, rutas, techs soportadas,
   flags, docs faltantes), cada una con severidad: crítico si rompe el flujo principal, alto si algo documentado
   no hace lo que dice, medio/bajo para detalles menores.
8. Limitaciones del audit: qué NO se probó y por qué (Notion real, Docker real, sitios no cubiertos, etc.).

Antes de entregar: confirmá que cada fase (0 a 7) tiene al menos una entrada en la tabla del punto 4 — si te
saltaste una por lo que sea, decilo explícitamente en el audit en vez de omitirla en silencio. No incluyas
tokens, secretos ni el contenido completo de páginas en audit.md.
