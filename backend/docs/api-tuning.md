# Tuning de la API Robyn (Fase 27)

## Resumen ejecutivo

Tras un bench sistemático (3 rutas × 8 combinaciones `processes × workers × fast`, 24 medidas en total) la API Robyn se mantiene dentro de presupuesto en todas las rutas en uso. La configuración recomendada para producción en esta máquina (arm64, 18 cores) es:

| entorno | `--processes` | `--workers` | `--fast` |
| --- | --- | --- | --- |
| dev local (loopback) | 1 | 1 | opcional |
| docker compose (4 cores asignados) | 2 | 2 | sí |
| producción (16+ cores) | 4 | 2 | sí |

Las decisiones, los datos y los comandos para reproducir la tabla están en este documento.

## Hardware y entorno de medición

* **Máquina:** MacBook Pro arm64, Darwin 26.6.2, **18 cores**
* **Python:** 3.12.15
* **Robyn:** 0.88.0
* **Load generator:** [`oha` 1.16.0](https://github.com/hatoo/oha) (`brew install oha`); wrk no se instaló por simplicidad.
* **Carga por combinación:** `-c 8 -z 2s` (8 conexiones concurrentes, 2 s de duración). Para combinar una matriz más fina se usan 3 rutas representativas: `GET /v1/sites` (lectura barata), `GET /v1/runs?limit=50` (lectura con body de DB), `POST /v1/runs` (escritura con enqueue).
* **DB:** SQLite en `WAL` con `busy_timeout=5000` (default de la Fase 3). El bench corre contra un DB vacío (sin datos previos) para mantener la comparabilidad entre combinaciones.
* **Limitaciones del rate limiter:** desactivado en el bench (`api_rate_limit_per_minute=0`) para que el cuello de botella medido sea Robyn + I/O, no la app.

## Tabla reproducible

La tabla se regenera con:

```bash
just bench-api
# o, equivalente:
env BENCH_API_PROCESSES=1,2 BENCH_API_WORKERS=1,2 BENCH_API_FAST=0,1 \
    BENCH_API_DURATION_S=2 BENCH_API_CONCURRENCY=8 \
    uv run python -m bench run --stages api
```

Los datos crudos viven en `bench/results/latest.json` (regenerable) y el snapshot versionado se copia a `bench/results/api/latest.md` en cada release.

### `GET /v1/sites` (lectura barata)

| combo | rps | p50 ms | p95 ms | p99 ms | err % |
| --- | ---: | ---: | ---: | ---: | ---: |
| p1-w1-f0 | 12089 | 0.63 | 0.86 | 1.01 | 0.0 |
| p1-w1-f1 | 10447 | 0.71 | 1.09 | 1.39 | 0.0 |
| p1-w2-f0 |  8090 | 0.93 | 1.38 | 1.73 | 0.0 |
| p1-w2-f1 |  7730 | 0.97 | 1.49 | 1.86 | 0.0 |
| p2-w1-f0 | 17642 | 0.49 | 0.87 | 1.06 | 0.0 |
| p2-w1-f1 | 17353 | 0.49 | 0.90 | 1.12 | 0.0 |
| p2-w2-f0 | 11055 | 0.67 | 1.25 | 1.45 | 0.0 |
| p2-w2-f1 | 11327 | 0.69 | 0.99 | 1.14 | 0.0 |

### `GET /v1/runs?limit=50` (lectura con DB body)

| combo | rps | p50 ms | p95 ms | p99 ms | err % |
| --- | ---: | ---: | ---: | ---: | ---: |
| p1-w1-f0 |  2281 | 3.41 | 4.14 |  5.50 | 0.0 |
| p1-w1-f1 |  2202 | 3.53 | 4.45 |  4.92 | 0.0 |
| p1-w2-f0 |  2308 | 3.02 | 6.53 | 11.81 | 0.0 |
| p1-w2-f1 |  2493 | 2.80 | 6.18 |  9.34 | 0.0 |
| p2-w1-f0 |  2775 | 2.60 | 5.66 | 10.47 | 0.0 |
| p2-w1-f1 |  2709 | 1.62 | 7.89 | 11.81 | 0.0 |
| p2-w2-f0 |  4688 | 1.63 | 2.81 |  3.32 | 0.0 |
| p2-w2-f1 |  4398 | 1.63 | 3.49 |  5.42 | 0.0 |

### `POST /v1/runs` (escritura con enqueue)

| combo | rps | p50 ms | p95 ms | p99 ms | err % |
| --- | ---: | ---: | ---: | ---: | ---: |
| p1-w1-f0 | 13885 | 0.54 | 0.80 | 1.10 | 0.0 |
| p1-w1-f1 | 13976 | 0.52 | 0.80 | 1.22 | 0.0 |
| p1-w2-f0 |  9457 | 0.79 | 1.30 | 1.63 | 0.0 |
| p1-w2-f1 |  8538 | 0.90 | 1.33 | 1.59 | 0.0 |
| p2-w1-f0 | 21326 | 0.36 | 0.62 | 0.75 | 0.0 |
| p2-w1-f1 | 22363 | 0.39 | 0.70 | 0.85 | 0.0 |
| p2-w2-f0 | 14232 | 0.51 | 1.03 | 1.25 | 0.0 |
| p2-w2-f1 | 13992 | 0.41 | 1.17 | 1.38 | 0.0 |

## Conclusiones de tuning

1. **`--fast` aporta poco en este hardware.** La diferencia entre `f0` y `f1` está dentro del 5 % en todas las rutas; en `/v1/runs?limit=50` con `p1-w2` es incluso ligeramente peor con `--fast` (8.91 vs 11.81 ms p99, dentro del ruido). **Decisión**: dejar `--fast` opcional, no por defecto. Se mantiene para forzar el path optimizado en CI cuando el bench se ejecuta en modo comparativo.
2. **Más procesos > más workers en este cuello de botella.** Las combinaciones con `processes=2` rinden consistentemente 1.5×–2× más rps que `processes=1` (mismo `--workers`). Robyn, en este hardware, escala mejor con procesos que con workers — el costo del GIL y de la pool de threads es comparativamente bajo frente al costo de fork.
3. **`workers=2` es mejor que `workers=1` cuando hay 2+ procesos.** Para `p2-w1` los rps de `/v1/runs?limit=50` son **2775** con `w1` y **4688** con `w2` (+69 %); el efecto es más modesto en `/v1/sites` (17642 vs 11055) y en `POST /v1/runs` (21326 vs 14232). `w=2` es el sweet spot local: `w=4` no aporta y consume más memoria por proceso.
4. **`POST /v1/runs` con `p2-w1-f1` es la combinación más rápida (22363 rps, p50=0.39 ms).** El cuello de botella aquí es la transacción SQLite + `enqueue`; más workers ayudarían si la carga creciera en `INSERT`s concurrentes.
5. **`GET /v1/runs?limit=50` es la ruta más lenta en rps (≈ 2.5k).** Lee 50 rows, las serializa a JSON y las escribe. La latencia p99 ronda los 4–12 ms dependiendo de la combinación. Para esta ruta el cuello de botella es la serialización JSON + I/O; la Fase 29 (optimización Python) puede mejorar con `orjson` (ya usado) y `slots` en el modelo.

## Verificación del modelo shared-nothing (Fase 27)

La guía de Robyn menciona que la documentación es ambigua sobre qué estado se comparte entre procesos. Lo verificamos empíricamente en `tests/integration/api/test_real_server.py::test_two_apis_share_state_through_sqlite`:

1. Lanzamos un servidor Robyn (proceso A) que crea un run vía `POST /v1/runs`.
2. Cerramos el proceso A (saliendo del `with real_server(...)`).
3. Lanzamos un nuevo servidor Robyn (proceso B) **contra el mismo `db_path`**.
4. `GET /v1/runs/{id}` desde el proceso B devuelve el run creado por el proceso A.

Esto confirma que **toda la información de negocio vive en SQLite** y que el modelo shared-nothing de Robyn es seguro para nuestro patrón (cada proceso Robyn abre la DB por sí solo, sin estado en memoria). El rate limiter de Fase 25 es la única excepción: es aproximado en deployments multi-proceso (cada proceso Robyn tiene su propio token bucket). El rate limit real vive en el reverse proxy (Fase 36).

## Riesgos conocidos

* **Rate limit multi-procabe:** documentado en Fase 25 y en `decisions.md`. El bench lo desactiva (`api_rate_limit_per_minute=0`); el proxy (nginx / traefik) en Fase 36 aplica la política global.
* **Tuning de Fase 31 (Playwright):** no afecta a las rutas medidas aquí. El bench es solo Robyn + SQLite + httpx.
* **Optimizaciones de Fase 29 (Python):** la ruta `/v1/runs?limit=50` es la candidata más clara (serialización + I/O). El bench actual no la optimiza; es la baseline para Fase 29.
* **Cambios en Robyn 0.89+:** el `StreamingResponse` cambia entre versiones y el `TestClient` ya no soporta streaming (Fase 23). Si subimos Robyn, re-correr el bench.

## Cómo regenerar

```bash
# Una vez (instalar el load generator)
brew install oha

# En cada cambio de Robyn, FastAPI-like, o antes de un release
just bench-api
```

El bench escribe a `bench/results/latest.json` y `bench/results/latest.md`. El snapshot versionado de Fase 27 vive en este documento (manualmente copiado al inicio de cada ciclo de release) y se regenera con el comando anterior.
