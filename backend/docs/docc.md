# Sitios DocC (Swift, Apple)

Los archivos de documentación construidos con [DocC](https://www.swift.org/documentation/docc/)
(por ejemplo `https://docs.swift.org/latest/documentation`) no se sirven como HTML
estático: la página inicial es un *shell* de una SPA y el contenido real se carga
por JavaScript desde un árbol de payloads JSON.

`docscraper` detecta esa familia con `adapter: docc` en
`configs/sites/<tech>.yaml` y usa una estrategia específica:

| | Ruta HTML (por defecto) | Ruta DocC (`adapter: docc`) |
|---|---|---|
| Descubrimiento | sitemap / `llms.txt` / navegación | topicSections del JSON (BFS recursivo) |
| Descarga | 1 GET + Playwright | 1 GET del JSON de la página |
| Contenido | HTML renderizado | JSON → HTML → Markdown |
| Coste por página | ~6-10 requests (navegador) | 1 request |
| Reanudable | sí (cola SQLite) | sí (`docc-index.ndjson`) |

## Mapeo de URLs

Cada página tiene un payload JSON equivalente:

```
https://docs.swift.org/latest/documentation/swift/array
  -> https://docs.swift.org/latest/data/documentation/swift/array.json
```

El prefijo de versión (`/latest`) se conserva, por lo que un archivo concreto
(`/swift-6.2.1-release/documentation`) se puede fijar para obtener un corpus
reproducible.

## Uso

```bash
uv run docscraper crawl-links https://docs.swift.org/latest/documentation \
  -o ./out/swift -t swift --layout hierarchical
```

Salida en `out/swift/`:

| Artefacto | Contenido |
|---|---|
| `<seccion>/<pagina>.md` | Una página por fichero, con sus enlaces internos |
| `docc-index.ndjson` | Índice de reanudación (url, destino, hijos) |
| `crawl.log` / `crawl.ndjson` | Log del rastreo (mismo formato que la ruta HTML) |
| `plan.md` | Plan final URL → fichero |
| `summary.md` / `summary.json` | Resumen de la ejecución |

El rastreo se puede **detener y reanudar**: al relanzar el mismo comando se
saltan las páginas ya escritas y se retoma desde el índice.

## Convertidor JSON → Markdown

`docscraper.extract.docc` traduce el payload a HTML y luego al Markdown que
produce el conversor habitual del proyecto:

* `declarations` → bloque de código con el lenguaje de la firma.
* `content` → párrafos, listas, tablas, blockquotes, *asides* y listados de código.
* `parameters` / `mentions` → listas de definición.
* `relationshipsSections` / `seeAlsoSections` → enlaces.
* `abstract` → resumen bajo el H1.

Los enlaces entre páginas se resuelven contra el prefijo de versión, de modo que
el corpus conserva la navegación interna del sitio.

## Notas de cortesía

* `docs.swift.org` no publica `robots.txt` (404), así que no hay `Crawl-delay`
  explícito; el ritmo lo marca `DOCSCRAPER_CRAWL_DELAY_DEFAULT_SECONDS`
  (por defecto 1 s por host).
* Cada página es 1 request: un archivo completo del sitio son decenas de miles
  de peticiones, así que conviene empezar con `--limit` y ampliar después.
* El rastreo DocC ignora `max_pages` de la config del sitio (10 000 por
  defecto): el archivo completo de Swift supera ese limite. Usa `--limit` para
  acotar una ejecución concreta.
