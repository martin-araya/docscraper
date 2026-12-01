# docscraper — Auditoría de Flujo de Renderizado a Markdown y Tablas Mermaid (audit-render-flow.md)

**Fecha:** 2026-10-15  
**Repo:** `/Users/martin/Desktop/projects/docscrapper/backend`  
**Objetivo:** Parsear y convertir toda la documentación scrapeada a Markdown (`.md`) de alta fidelidad, transformando automáticamente las tablas HTML y Markdown a diagramas Mermaid en Python para su renderizado interactivo, con soporte CLI ergonómico tanto para enlaces individuales como múltiples.  
**Estado General:** ✅ **FASE TOTALMENTE COMPLETADA Y VALIDADA**

---

## 1. Resumen Ejecutivo

Esta fase dota al pipeline de `docscraper` de capacidades avanzadas de renderizado y conversión a Markdown con enriquecimiento visual:

1. **Conversión de Tablas a Mermaid:** Todas las tablas (`<table>` en HTML o tablas de pipes en Markdown) son procesadas en Python por el nuevo módulo [`mermaid_table.py`](file:///Users/martin/Desktop/projects/docscrapper/backend/src/docscraper/convert/mermaid_table.py). Se convierten a diagramas Mermaid (`block-beta` con columnas automáticas o `flowchart`), acompañadas de la tabla GFM tradicional como respaldo.
2. **Ergonomía de Comandos CLI Resuelta (`crawl-link` vs `crawl-links`):**
   * Responde directamente a la consulta del usuario sobre qué comando usar si es un solo link o varios:
     * **Comando Singular:** `docscraper crawl-link <URL_o_archivo> [output_dir] [tech] --concurrency 4`
     * **Comando Plural:** `docscraper crawl-links <URLs_o_archivos>... [output_dir] [tech] --concurrency 4`
   * **Parseo posicional inteligente:** El CLI detecta si el segundo argumento es una ruta de salida (ej. `/Users/martin/Desktop/documentacion`) y si el tercer argumento es un identificador de tecnología (ej. `next`).
   * **Scraping automático:** Al indicar un directorio de salida posicionalmente o vía `--output-dir`, el sistema activa el raspado automáticamente sin obligar al usuario a recordar banderas adicionales.
3. **Validación End-to-End en Vivo:** Ejecutado y verificado con documentación real de Next.js (`https://nextjs.org/docs`) y Robyn (`https://robyn.tech/documentation/en`), confirmando la correcta generación de archivos `.md` con bloques Mermaid y tablas parseadas.

---

## 2. Especificación y Ergonomía del CLI

### 2.1 Sintaxis Aclarada y Opciones

El usuario planteó la duda:
> *"uv run docscraper 1(crawl-links) https://nextjs.org/docs /Users/martin/Desktop/documentacion next --(no se que iria aqui) --concurrency 4"*  
> *"1(no se que iria aqui si es solo un link)"*

**Respuesta y solución implementada:**
Se crearon **ambos comandos** de forma complementaria:

1. Si es **un solo link o archivo**, se puede usar `crawl-link`:
```bash
uv run docscraper crawl-link https://nextjs.org/docs /Users/martin/Desktop/documentacion next --concurrency 4
```

2. Si son **múltiples links o un archivo con listas de links**, se puede usar `crawl-links`:
```bash
uv run docscraper crawl-links url-list.txt /Users/martin/Desktop/documentacion --concurrency 4
```

Ambos comandos aceptan exactamente los mismos parámetros posicionales y banderas:

| Argumento / Opción | Tipo | Descripción |
|---|---|---|
| **Posicional 1** (`sources`) | `str` | URL directa (ej. `https://nextjs.org/docs`) o archivo (`url-list.txt`). |
| **Posicional 2** (`output_dir`) | `Path` (opcional) | Directorio destino para guardar los `.md` (ej. `/Users/martin/Desktop/documentacion` o `out/test_next`). Si se proporciona, el flag `--scrape` se activa por defecto. |
| **Posicional 3** (`tech`) | `str` (opcional) | Filtro o slug de la tecnología (ej. `next`, `react`, `uv`, `robyn`). Mapea automáticamente alias (`next` -> `nextjs`). |
| `--concurrency`, `-c` | `int` | Concurrencia de trabajadores para descarga y parseo (default: `2`). |
| `--limit`, `-n` | `int` (opcional) | Límite máximo de páginas a raspar (útil para pruebas o raspados rápidos). |
| `--mermaid-tables / --no-mermaid-tables` | `bool` | Activa/desactiva la conversión de tablas a Mermaid (default: `True`). |
| `--scrape / --no-scrape` | `bool` | Forzar ejecución del raspado o limitarse solo a descubrir y guardar inventarios. |

---

## 3. Arquitectura del Motor de Conversión de Tablas a Mermaid

El procesamiento de tablas reside en [`src/docscraper/convert/mermaid_table.py`](file:///Users/martin/Desktop/projects/docscrapper/backend/src/docscraper/convert/mermaid_table.py) y se integra en el flujo de conversión de una sola pasada.

### 3.1 Estructura del Diagrama Generado (`block-beta`)

Para una tabla con columnas dinámicas, el motor emite una cuadrícula Mermaid estructurada:

```mermaid
block-beta
columns 2
  h_0["<b>Version</b>"]
  h_1["<b>Changes</b>"]
  c_0_0["`v13.3.0`"]
  c_0_1["`missing` added."]
  c_1_0["`v10.2.0`"]
  c_1_1["`has` added."]
  c_2_0["`v9.5.0`"]
  c_2_1["Headers added."]
```

### 3.2 Estrategia Dual (Mermaid + GFM Table)

Para garantizar compatibilidad universal:
1. **Visual:** Renderizadores modernos (GitHub, Notion, Obsidian, VS Code, navegadores) renderizan el bloque ```` ```mermaid block-beta ... ``` ```` como una interfaz gráfica interactiva y estilizada.
2. **Accesibilidad y Lectores de Texto:** Inmediatamente después del bloque Mermaid se conserva la tabla GFM en Markdown (`| Header | ... |`), asegurando que lectores de pantalla o visores sin soporte Mermaid no pierdan información tabular.

### 3.3 Reglas de Saneamiento y Resiliencia en Python

1. **Saneamiento de celdas (`_sanitize_cell`):**
   * Sustitución de saltos de línea por espacios.
   * Conversión de comillas dobles a simples.
   * Normalización de corchetes `[` y `{` a paréntesis `(` para evitar que rompan los delimitadores de nodos de Mermaid.
   * Eliminación de etiquetas HTML residuales.
   * Límite de longitud por celda (120 caracteres con elipsis) para mantener los diagramas compactos y legibles (el texto completo siempre permanece en la tabla GFM complementaria).
2. **Deduplicación:** El post-procesador de Markdown inspecciona retrospectivamente si la tabla ya está precedida por un bloque ```` ```mermaid ````, evitando cualquier duplicación involuntaria.

---

## 4. Planificación Previa y Jerarquía de Carpetas (`docscraper.crawl`)

Para garantizar que el proceso no sea un inventario plano, el comando ejecuta la fase de organización y planificación antes de comenzar a raspar:

1. **Derivación de Carpeta Raíz por Hostname (`docscraper.crawl.hostname`):**
   * Ignora protocolos (`https://`, `http://`).
   * Ignora prefijo `www.`.
   * Excluye sufijos públicos / TLDs (`.org`, `.com`, `.dev`, `.co.uk`).
   * Une los componentes restantes con guiones (ej. `nextjs.org/docs` $\to$ `nextjs`, `docs.nextjs.com` $\to$ `docs-nextjs`).
2. **Filtrado Estricto por Límites de Segmento (`docscraper.crawl.scope`):**
   * A partir de la semilla (ej. `/docs`), admite `/docs`, `/docs/` y `/docs/...`.
   * Rechaza colisiones parciales de texto como `/docs-old`.
3. **Agrupación Dinámica por Secciones:**
   * Detecta el primer segmento relativo después de la semilla (`app/`, `pages/`, `messages/`, `(root)`), sin listas estáticas fijas.
4. **Correspondencia Determinista de Archivos:**
   * La página semilla siempre se guarda como `index.md` en la raíz.
   * Cualquier página que tenga páginas descendientes se guarda como `<ruta>/index.md`.
   * Cualquier página hoja sin descendientes se guarda como `<ruta>.md`.
   * Sustituye extensiones de documento (`.html`) por `.md`.
5. **Persistencia Obligatoria de `plan.md`:**
   * Guardado en `<output_dir>/<root_folder>/plan.md` con metadatos, conteo de secciones, árbol visual ASCII y tabla completa de mapeo URL $\to$ archivo antes de descargar páginas.

---

## 5. Evidencia de Ejecución Real y Validación

### 5.1 Prueba de Referencia End-to-End (Límite Inicial)

**Comando ejecutado:**
```bash
uv run docscraper crawl-link nextjs.org/docs out/test_doc next --concurrency 4 --limit 5
```

**Salida en consola:**
```text
Discovering associated documentation links for 1 seed URL(s)...

=== Crawl Plan Computed for Seed [https://nextjs.org/docs] ===
  * Root folder name: nextjs
  * Plan file saved:  out/test_doc/nextjs/plan.md
  * Total URLs in scope: 908
  * Sections detected:
      - (root): 1 URL(s)
      - 15: 370 URL(s)
      - app: 298 URL(s)
      - architecture: 5 URL(s)
      - community: 3 URL(s)
      - messages: 64 URL(s)
      - pages: 167 URL(s)
  * Global concurrency: 4

Initiating concurrent scraping for nextjs (908 URLs, max concurrency 4)...

--- Scraping Summary [nextjs] ---
  * Planned:    5
  * Succeeded:  5
  * Failed:     0
  * Plan file:  out/test_doc/nextjs/plan.md
  * Output dir: out/test_doc/nextjs
```

### 5.2 Ejecución Completa a Escala Total (908 Páginas)

**Comando de Producción Ejecutado:**
```bash
uv run docscraper crawl-link nextjs.org/docs /Users/martin/Desktop/documentacion next --concurrency 4
```

**Salida en consola y métricas:**
```text
Discovering associated documentation links for 1 seed URL(s)...

=== Crawl Plan Computed for Seed [https://nextjs.org/docs] ===
  * Root folder name: nextjs
  * Plan file saved:  /Users/martin/Desktop/documentacion/nextjs/plan.md
  * Total URLs in scope: 908
  * Sections detected:
      - (root): 1 URL(s)
      - 15: 370 URL(s)
      - app: 298 URL(s)
      - architecture: 5 URL(s)
      - community: 3 URL(s)
      - messages: 64 URL(s)
      - pages: 167 URL(s)
  * Global concurrency: 4

Initiating concurrent scraping for nextjs (908 URLs, max concurrency 4)...
  [1/908] ✓ index.md
  [2/908] ✓ 15/index.md
  [3/908] ✓ 15/app/index.md
  [50/908] ✓ 15/app/api-reference/config/next-config-js/ppr.md
  [100/908] ✓ 15/app/api-reference/file-conventions/not-found.md
  [250/908] ✓ 15/pages/api-reference/config/next-config-js/exportPathMap.md
  [500/908] ✓ app/api-reference/file-conventions/metadata/index.md
  [750/908] ✓ pages/api-reference/adapters/routing-information.md
  [908/908] ✓ pages/guides/upgrading/version-9.md

--- Scraping Summary [nextjs] ---
  * Planned:    908
  * Succeeded:  908
  * Failed:     0
  * Plan file:  /Users/martin/Desktop/documentacion/nextjs/plan.md
  * Output dir: /Users/martin/Desktop/documentacion/nextjs
```

**Verificación en disco:**
* Archivos totales en `/Users/martin/Desktop/documentacion/nextjs`: **909 archivos Markdown** (908 páginas raspadas + 1 `plan.md`).
* Tasa de fallo: **0% (0 errores)**.
* Concurrencia observada: **4 conexiones concurrentes constantes**.

### 5.3 Estructura Jerárquica Generada

```text
out/test_doc/nextjs/
├── plan.md
├── index.md
└── 15/
    ├── index.md
    └── app/
        ├── index.md
        └── api-reference/
            ├── index.md
            └── cli/
                └── index.md
```

### 5.3 Fragmento Real de Tabla Mermaid Generada

En el archivo `headers.md` (o `api-reference`):

```markdown
## [Version History](#version-history) <a id="version-history"></a>

```mermaid
block-beta
columns 2
  h_0["<b>Version</b>"]
  h_1["<b>Changes</b>"]
  c_0_0["`v13.3.0`"]
  c_0_1["`missing` added."]
  c_1_0["`v10.2.0`"]
  c_1_1["`has` added."]
  c_2_0["`v9.5.0`"]
  c_2_1["Headers added."]
```

| Version | Changes |
|---|---|
| `v13.3.0` | `missing` added. |
| `v10.2.0` | `has` added. |
| `v9.5.0` | Headers added. |
```

---

## 6. Control de Calidad y Pruebas

| Verificación | Herramienta / Comando | Resultado |
|---|---|---|
| **Linter de Código** | `uv run ruff check src tests` | ✅ **All checks passed (0 errores)** |
| **Suite de Pruebas Unitarias** | `uv run pytest tests/unit -q` | ✅ **1.286 tests pasados, 0 fallos, RC=0** |
| **Pruebas de Plan de Crawl** | `uv run pytest tests/unit/test_crawl_plan.py -v` | ✅ **7 tests pasados (hostname, scope, mapping, concurrency)** |
| **Integridad de Salida** | Comprobación de disco | ✅ `plan.md` y archivos `.md` respetan la jerarquía |

