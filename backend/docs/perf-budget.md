# Presupuesto de rendimiento

> Medido en macOS arm64 (Apple M-series) con Python 3.12.15 sobre SSD local. Baseline calculado con `uv run python -m bench baseline` tras un run de 5 reps / 1 warmup. Las cifras son **agregadas sobre los 6 perfiles sintéticos** (58 páginas, ~820 KB en total).

| Etapa | Métrica canónica | Baseline | Meta | Notas |
|---|---|---|---|---|
| fetch (mock local, HTTP/2, brotli+gzip) | páginas/s | 20.05 | ≥ 16.04 (baseline × 0.8) | httpx async HTTP/2, server `http.server` en thread con cache de compresión |
| parse (lexbor) | MB/s | 3.26 | ≥ 2.61 | selectolax/lexbor, conteo de anchors |
| write (bulk_upsert) | páginas/s | 199.56 | ≥ 159.65 | `executemany` + transaction |
| e2e (fetch+parse+write) | páginas/s | 6.31 | ≥ 5.05 | pipeline completo, store por fixture |
| render (Playwright) | páginas/s | 0.64 | ≥ 0.32 (baseline × 0.5) | `chromium-headless-shell` con `wait_until=domcontentloaded`; `regression_pct=50` por el ruido del browser. **Gated:** requiere `playwright install chromium`; sin browser el stage devuelve `[]` y se omite. |
| convert_prop (docscraper.convert) | páginas/s | ~26 | ≥ 20 (baseline × 0.8) | state machine sobre lexbor, sin BeautifulSoup. `regression_pct=20`. |
| convert_baseline_markdownify | páginas/s | ~3.2 | ≥ 2.24 (baseline × 0.7) | `markdownify` con `heading_style=ATX`, dev-only. `regression_pct=30` por la dependencia de BeautifulSoup. |
| discover (cascada llms.txt + sitemap + nav_crawl) | URLs/run | TBD | TBD | `docscraper discover <tech>` corre la cascada sobre el `HttpClient` de Fase 5. Bench stage opcional. **No es un stage de bench en Fase 7**; se documenta aquí para Fase 28. |
| extract | — | pendiente Fase 9 | — | adapter pipeline |
| convert (meta) | — | cubierto arriba | — | split en `convert_prop` y `convert_baseline_markdownify` |
| link rewrite | — | pendiente Fase 12 | — | reescritura de enlaces/imágenes |
| notion export | — | pendiente Fase 33 | — | export idempotente a Notion |
| **Bloques sin lenguaje (unfenced ratio)** | ratio | 0 % | < 2 % | 101 code blocks sobre `bench/fixtures/*` con la whitelist de `docscraper.convert.language`; ratio medido por el bench stage `convert_prop`. |
| **API download streaming (Fase 49)** | RSS peak delta | < 64 MiB (medido) | < 64 MiB (presupuesto) | corpus sintético 256 MB sembrado en `bench/stages/streaming.py`; mide `psutil.Process(server.pid).memory_info().rss` durante `httpx.stream("GET", /v1/corpus/...)` (más rápido que ir contra `1 GB`). El peak RSS incluye el ZipFile interno (~4-8 MiB), el pipe kernel buffer (64 KiB) y la chunk actual en vuelo. El bench es **opt-in** (no corre en `bench-check`); ejecutar `just bench-streaming` para medir. Los tres endpoints reportados: `corpus`, `notion_zip`, `errors_ndjson`. |

## Detalles del baseline

- **Plataforma:** Darwin arm64 (Apple Silicon, 18 CPUs lógicos).
- **Python:** 3.12.15.
- **Reps:** 5 (warmup=1).
- **Fixtures:** 6 perfiles (`static_small`, `static_medium`, `spa_shell`, `multi_version` con 3 versiones, `api_reference` con 51 páginas, `giant_single` con 676 KB). Total: 58 páginas, ~820 KB.
- **Compresión:** el bench server sirve `Content-Encoding: br` o `gzip` cuando el cliente lo pide, con un cache en memoria de los cuerpos comprimidos (un servidor real pre-comprime sus estáticos). Sin cache la compresión de `giant_single` (676 KB) en cada request dominaba el coste del bench y medía el compresor, no el cliente.
- **Modelo de `duration_s`:** cada `StageResult` guarda el tiempo por-fixture (`total_s / reps`), no el total de la stage. Esto permite que `aggregate_stage_results` sume los `duration_s` y divida `items` entre el total reconstruido.
- **Per-file results:** ver `bench/results/latest.md` (regenerado en cada `python -m bench run`).
- **Cómo correr:** `just bench` (run), `just bench-baseline` (promover), `just bench-check` (regression gate, exit 1 si hay regresión > `regression_pct=20%`).

## Cómo interpretar las cifras

- **fetch** está dominado por el handshake HTTP/2 con fixtures pequeñas; el throughput escala con el tamaño de página. La compresión brotli (cuando se pide) reduce ~3x los bytes transferidos; en el bench, el coste de la compresión se paga una vez (cache) y se mide el coste del round-trip.
- **parse** corre contra el árbol lexbor; 3.26 MB/s refleja que el árbol es muy rápido en fixtures pequeñas (un microsegundo por página).
- **write** mide `bulk_upsert` en una DB nueva por rep; el costo de abrir/cerrar el `Store` domina en este baseline. Fase 17 (workers reales) abrirá la DB una vez por proceso.
- **e2e** = fetch + parse + write por fixture, secuencial. Es el techo inferior del sistema.

## Cómo regenerar

```bash
# 1. Generar fixtures (solo si cambian; ya commiteadas)
uv run python -m bench fixtures

# 2. Medir
uv run python -m bench run --reps 5 --warmup 1

# 3. Promover a baseline y actualizar thresholds.toml
uv run python -m bench baseline

# 4. Comprobar regresiones en CI
uv run python -m bench check   # exit 1 si alguna métrica cae > 20%
```
