# agent.md: contexto para el agente de IA (v3)

## Objetivo
Construir `docscraper`: un pipeline que descubre, descarga, limpia y convierte la documentación oficial de tecnologías (Rust, Actix, Robyn, React, Angular, Micronaut, etc.) a Markdown parseado y fiel, y la exporta a Notion. Expone una **API Robyn** como plano de control (lanzar runs, ver progreso en vivo, consultar y descargar el corpus). El usuario domina el tema y trabaja rápido: no se asumen plazos conservadores ni se recorta el alcance por prudencia.

## Premisas
1. **El HTML renderizado es la fuente de verdad.** Los atajos (repos con `.md`, `llms.txt`) son descubridores adicionales, no sustitutos del scraper.
2. **Robyn acelera la capa HTTP, no el scraping.** El costo está en red, navegador, parseo y conversión. Por eso: medir primero, trabajo pesado en workers separados, Robyn como API delgada.
3. **Fidelidad antes que velocidad, y velocidad medida.** Ninguna optimización entra sin benchmark antes/después y sin pasar los golden tests.

## Stack
- **Entorno:** Python 3.12 (confirmar contra versiones soportadas por Robyn al instalar), **uv** (gestión de entorno, lockfile, ejecución, build), venv gestionado por uv (`.venv`).
- **API:** **Robyn** + extra `pydantic` (`robyn[pydantic]`, Pydantic v2).
- **Core:** `typer`, `pydantic`, `pydantic-settings`, `PyYAML`, `orjson`.
- **Red:** `httpx` async con HTTP/2; Playwright solo como fallback.
- **Parseo/conversión:** `selectolax`/`lxml`; conversor propio de una pasada (sin BeautifulSoup/markdownify en el hot path); `trafilatura` como respaldo genérico.
- **Estado:** SQLite en WAL (manifest, cola, eventos).
- **Calidad:** `pytest`, `respx`, `ruff`, `mypy`, parser CommonMark.
- **Rust (opcional, Fase 30):** PyO3 + maturin; solo si el perfil lo justifica.
- **Notion:** `notion-client` (oficial `ramnes/notion-sdk-py`); la API actual (`2026-03-11`) soporta el parámetro `markdown` body con `markdown_version: "v2"` (Notion-flavored Markdown), así que la conversión se delega a Notion en vez de traducir bloque a bloque; el módulo `docscraper.notion` mantiene un fallback `markdown → block` (`_markdown_to_blocks`) para páginas que rebasen los límites de la API.

## Flujo de trabajo con uv
```bash
uv init --package docscraper && cd docscraper
uv python pin 3.12
uv venv                              # .venv gestionado por uv
uv add robyn "robyn[pydantic]" httpx selectolax lxml orjson typer pydantic pydantic-settings pyyaml trafilatura playwright
uv add --dev pytest respx ruff mypy pre-commit
uv add --group bench py-spy scalene
uv sync                              # instala según uv.lock
uv run pytest                        # siempre ejecutar vía uv run
uv run docscraper --help
uv lock --check                      # en local: el lock debe estar al día
```
Reglas: `uv.lock` siempre versionado; nada de `pip install` manual; dependencias nuevas solo con `uv add`; grupos separados para `dev`/`bench`/`docs`.

## Estructura del repo
```
docscraper/
  pyproject.toml  uv.lock  .python-version  justfile
  roadmap.md  agent.md  docs/{decisions,perf-budget,perf-log,api-tuning}.md
  configs/sites/<tech>.yaml
  bench/                    # harness + corpus de benchmark
  src/docscraper/
    core/                   # modelos, config, logging, errores (NO importa robyn)
    http/  render/  discover/  versions/
    extract/  convert/      # adaptadores y conversor
    store/                  # sqlite, manifest, cola, eventos
    quality/  notion/
    worker/                 # consumidor de cola (asyncio + ProcessPool)
    api/                    # app Robyn: app.py, routes/, schemas/, deps.py, middleware.py
    adapters/               # subclases Python por tecnología
    cli.py
  tests/{unit,integration,golden,api}/ + fixtures/
  out/{tech}/{version}/...
```

## Arquitectura
```
cliente ──HTTP/SSE──▶ [Robyn API (N procesos)] ──enqueue/consulta──▶ [SQLite WAL: jobs, events, pages]
                                                                         ▲
                                              [Workers (M procesos)] ────┘
                                    asyncio (red) + ProcessPool (parseo/conversión) → out/*.md → Notion
```
- La API **solo** encola, consulta y transmite; nunca scrapea ni convierte dentro de un handler.
- Workers independientes de Robyn; el CLI usa la misma librería.
- Todo estado de negocio vive en SQLite, **no** en memoria de proceso.

## Guía de Robyn (hechos de la documentación oficial)
- App: `from robyn import Robyn, Request`; `app = Robyn(__file__)`; `app.start(host=..., port=...)`.
- Handlers **sync** (se ejecutan en threads, sujetos al GIL) y **async** (I/O). Nunca bloquear dentro de un handler async; nada de CPU pesada en handlers.
- Parámetros se inyectan por **nombre reservado** (`request`, `query_params`, `path_params`, `body`, `headers`, `global_dependencies`, `router_dependencies`, etc.) o por **anotación de tipo** (`PathParams`, `QueryParams`, …); la anotación tiene precedencia. `global_dependencies`/`router_dependencies` deben ir después de `request`.
- DI: `app.inject_global(NAME=obj)` (toda la app) y `app.inject(NAME=obj)` (router).
- Eventos: `app.startup_handler(fn)` y `@app.shutdown_handler` (sync o async). Abrir recursos aquí, **por proceso**.
- Middlewares: `@app.before_request("/ruta")` (recibe y devuelve `Request`; si devuelve un `Response` corta la cadena) y `@app.after_request("/ruta")` (recibe y devuelve `Response`; puede recibir `request` como primer parámetro); corren en orden de registro; los `after_request` corren siempre.
- Respuestas: dict/list → JSON automático; tupla `(body, status)`; objeto `Response`; `SSEResponse` + `SSEMessage` (generadores sync o async); `StreamingResponse` para bytes en streaming.
- `const=True` precomputa la respuesta en Rust: **solo** para rutas realmente estáticas (no para health checks que deban reflejar estado real).
- Pydantic: validación opt-in por handler al anotar un parámetro con `BaseModel`; 422 automático con detalle; **un solo modelo body por handler**; las respuestas no se validan.
- Ejecución: `--dev` (reload), `--fast` (valores óptimos), `--processes N`, `--workers N`, `--log-level`; la guía de escalado sugiere más procesos para CPU y más workers por proceso para I/O. Variables de entorno `ROBYN_*` para host/puerto/log-level/procesos/workers (verificar nombres exactos al implementar).
- Testing: `from robyn.testing import TestClient`; ejecuta la app in-process (sin puertos); soporta `json_data`, `headers`, `query_params`, `form_data`, `files`; replica el pipeline de middlewares.
- Rust: `python -m robyn --create-rust-file <nombre>` y `--compile-rust-path`; útil para prototipar. Para un crate serio usar PyO3 + maturin.
- **Alerta documental:** la guía de escalado habla de modelo *shared-nothing* (memoria separada por proceso) y otra página sugiere variables compartidas. No asumir: verificar empíricamente (Fase 27) y mantener el estado fuera de memoria.

## CORS, errores y documentación (Bloque K, Fases 38-46)
Propósito: pasar URLs y puertos a otras herramientas o al frontend, escanear rutas y enlaces, y usar los errores reales para mejorar el scraper.

**Hechos de Robyn verificados en su documentación**
- CORS: `from robyn import Robyn, ALLOW_CORS` y `ALLOW_CORS(app, origins=["http://localhost:<PORT>/"])`. La doc solo describe `origins` y lo muestra con barra final; el header `Origin` del navegador no la lleva. Verificar empíricamente y normalizar. Orígenes siempre desde configuración, nunca `*` con credenciales.
- Excepciones: `@app.exception` sobre una función que recibe `error: Exception` y devuelve un `Response(status_code=..., description=..., headers=...)`.
- OpenAPI: Swagger UI en `/docs` y spec en `/openapi.json`; `Robyn(__file__, openapi=OpenAPI(info=OpenAPIInfo(...)))` con `Contact`, `License`, `ExternalDocumentation`, `Components` (de `robyn.openapi`); flags por ruta: `openapi_name`, `openapi_tags`, `status_code`, `response_model`, `responses`, `deprecated`, `include_in_schema`; `--disable-openapi` lo apaga. Robyn documenta **solo lo que infiere de las anotaciones de tipo** (`QueryParams`, `Body`, Pydantic); parámetros leídos dinámicamente no aparecen. SubRouter: `SubRouter(prefix="/x")` + `app.include_router(...)`.
- Seguridad: `app.configure_authentication(...)` y `auth_required=True` registran el esquema Bearer y el botón "Authorize" de Swagger.
- SSE: `EventSource` no permite cabecera `Authorization`; ofrecer `fetch` en streaming o token efímero (Fase 38).

**Reglas**
1. Todo error, sea del pipeline, de la API o reportado por el frontend, se captura con fingerprint y se deduplica (tabla `errors`); nunca se descarta en silencio.
2. Toda respuesta de error de la API usa el mismo envelope `application/problem+json`; sin stack traces con `debug=false`.
3. Las muestras HTML de errores se guardan comprimidas, con redacción de tokens y cookies, tope de tamaño y retención; `promote-fixture` convierte un error real en un caso de prueba.
4. Toda ruta no interna debe estar documentada (tag, summary, modelos, respuestas de error, parámetros tipados); un test lo hace cumplir.
5. `/v1/meta/*` expone rutas, servicios, URLs y puertos **sin secretos**; `docs/api-surface.md`, `docs/openapi.json` y `docs/cli.md` se regeneran con `just docs` y no deben quedar desactualizados. `docs/cli.md` sale de `tests/scripts/render_cli_md.py`; no se edita a mano.
6. La API de auditoría (`/v1/audit/*`) existe para mejorar el scraper: cobertura, aciertos de selectores, uso del fallback, enlaces rotos. Cada hallazgo accionable debe poder terminar como fixture + arreglo de adaptador.
7. `docs/frontend-contract.md` es el entregable de handoff para planificar el frontend (Next.js + Tailwind 4 + shadcn + Docker multi-stage); el frontend **no** se construye hasta tenerlo.

## Principios de diseño
1. Adaptador por sitio, núcleo compartido; YAML primero, subclase solo si hace falta.
2. Idempotente y reanudable en todo; mismo input → mismo output.
3. Rutas y nombres deterministas; `latest` siempre resuelto a versión concreta.
4. Cortesía de red: `robots.txt`, rate limit por host, UA identificable, backoff; respetar términos de uso; no eludir captchas.
5. Fixtures congeladas; los tests no tocan la red.
6. Fallar ruidosamente: páginas sospechosas se reportan, nunca se descartan en silencio.
7. API: contrato primero (modelos Pydantic + OpenAPI), versionada en `/v1`, 202 para trabajo asíncrono, errores estructurados.

## Reglas de performance
- **Medir antes de tocar.** Baseline en `bench/` y metas en `docs/perf-budget.md` (Fase 4). Toda optimización se registra en `docs/perf-log.md` con antes/después.
- Perfilar con `py-spy`/`scalene`/`cProfile`/`tracemalloc`; optimizar solo lo que el perfil señale.
- CPU-bound (parseo/conversión) → procesos; I/O-bound → asyncio. No mezclar en el event loop.
- Backpressure en todas las colas internas; sin colas sin límite.
- SQLite: WAL, transacciones por lote, `executemany`, índices justificados.
- Rust solo con **test diferencial** contra el conversor Python y fallback automático si falta el wheel nativo.
- El benchmark corre en local con umbrales; una regresión bloquea.

## Buenas prácticas de ingeniería
- Tipado estricto en `core/`; `ruff` + `mypy` limpios; funciones pequeñas; sin estado global mutable.
- Configuración por entorno con `pydantic-settings`; secretos solo por variables de entorno.
- Logging estructurado con `run_id`, `job_id`, `request_id`.
- Commits por fase (`fase-N: descripción`); decisiones no triviales en `docs/decisions.md`.
- La API no expone rutas de depuración en producción; bind a `127.0.0.1` por defecto; token de acceso; CORS explícito; límites de body y timeouts.

## Uso de subagentes
Paralelizar siempre que haya trabajo independiente:
- **Un subagente por tecnología** (Bloque E): explorar, afinar selectores, golden tests, reporte de calidad y métricas de benchmark. Cada uno en su adaptador y fixtures para no pisarse.
- **Subagente explorador** al inicio de cada adaptador: informe de estructura real del sitio (sitemap, nav, selector de contenido, tabs, versionado).
- **Subagente de benchmarks/perfilado** (Bloques A y H): corre baselines, perfila, propone y valida optimizaciones con antes/después.
- **Subagente de API** (Bloque G): contrato, endpoints y tests con `TestClient` en paralelo con el equipo del pipeline, usando fixtures de DB.
- **Subagente Rust** (Fase 30): prototipo y test diferencial, aislado hasta demostrar ganancia.
- **Subagente de errores y auditoría** (Fases 40-42): modelo de errores, fingerprint, muestras, API y reportes de cobertura/enlaces.
- **Subagente de documentación** (Fases 43-45): OpenAPI completa, catálogo `/v1/meta/*`, `docs/api-surface.md` y `docs/frontend-contract.md`, con tests de consistencia.
- **Subagente verificador independiente**: toma muestras aleatorias y compara `.md` contra el original renderizado; también revisa que la API cumpla su `openapi.json`.
- **Subagente de revisión** de calidad de salida (enlaces rotos, bloques sin lenguaje, restos de UI) y de seguridad de la API.
El agente principal coordina, integra y resuelve conflictos. No hay límite de etapas: si una fase se queda grande, se divide.

## Definición de terminado (por fase)
- Entregable implementado y criterios de aceptación del `roadmap.md` pasando.
- `ruff`, `mypy` y `uv lock --check` limpios; `just bench` sin regresiones.
- Verificación independiente cuando la fase toca la calidad de la salida o el contrato de la API.
- Registro en `docs/decisions.md` si hubo decisiones de diseño.

## Casos difíciles conocidos
- **Docs de API generadas (rustdoc, docs.rs, Javadoc):** volumen enorme; una página por item; cola persistente y reanudable.
- **Micronaut:** guía muy larga y multi-módulo; dividir por encabezados con índice; resolver latest.
- **React/Angular:** sidebar y sandboxes interactivos; extraer el código y descartar iframes.
- **Tabs de código:** emitir todas las variantes etiquetadas.
- **SSE y streaming sobre Robyn:** generadores async corren en el mismo event loop; no hacer trabajo bloqueante dentro; reconexión con `Last-Event-ID`.
- **Notion:** 100 bloques/request, 2000 caracteres por rich text, ~3 req/s, bloques no soportados, jerarquía grande; mapa persistente de IDs para updates idempotentes.

## Seguridad y legalidad
- Respetar términos de uso y licencias del contenido; guardar la licencia en el frontmatter cuando exista.
- Credenciales de Notion y tokens de API solo por entorno; nunca en el repo ni en logs.

## Primer paso sugerido
Fases 1 → 4 en secuencia (proyecto con uv, core desacoplado, manifest/cola, baseline de benchmark). Luego en paralelo: Fases 5-6 (red), un subagente explorador por tecnología (insumo de las Fases 7-10 y 13-15) y el subagente de API con el esqueleto de la Fase 20 sobre una DB de fixtures.