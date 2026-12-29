# docscraper CLI

<!-- GENERATED FILE: edit the Typer app, then run `just docs`. -->

Referencia completa de comandos, argumentos y opciones. Para las rutas de
salida y artefactos, ver [`paths.md`](paths.md). Para la semántica de los
veredictos de calidad, ver [`quality.md`](quality.md).

## Índice


## 🚀 Scraping & Rastreo Principal

- [`docscraper crawl-link`](#docscraper-crawl-link)
- [`docscraper crawl-links`](#docscraper-crawl-links)
- [`docscraper run-links`](#docscraper-run-links)
- [`docscraper web`](#docscraper-web)

## ⚙️ Pipeline & Conversión

- [`docscraper check-links`](#docscraper-check-links)
- [`docscraper convert`](#docscraper-convert)
- [`docscraper discover`](#docscraper-discover)
- [`docscraper export`](#docscraper-export)
- [`docscraper extract`](#docscraper-extract)
- [`docscraper fetch`](#docscraper-fetch)
- [`docscraper render`](#docscraper-render)
- [`docscraper rewrite-links`](#docscraper-rewrite-links)
- [`docscraper validate`](#docscraper-validate)

## 📊 Gestión de Corridas

- [`docscraper canary`](#docscraper-canary)
- [`docscraper cancel`](#docscraper-cancel)
- [`docscraper diff`](#docscraper-diff)
- [`docscraper list`](#docscraper-list)
- [`docscraper run`](#docscraper-run)
- [`docscraper status`](#docscraper-status)
- [`docscraper top`](#docscraper-top)

## 🌐 API & Infraestructura

- [`docscraper resolve-version`](#docscraper-resolve-version)
- [`docscraper serve`](#docscraper-serve)
- [`docscraper version`](#docscraper-version)
- [`docscraper worker`](#docscraper-worker)

## 💻 Interactivo & Utilidades

- [`docscraper init`](#docscraper-init)
- [`docscraper logs`](#docscraper-logs)
- [`docscraper menu`](#docscraper-menu)
- [`docscraper new-adapter`](#docscraper-new-adapter)
- [`docscraper parse-links`](#docscraper-parse-links)
- [`docscraper paths`](#docscraper-paths)

## 🩺 Mantenimiento

- [`docscraper prune-errors`](#docscraper-prune-errors)


## 🚀 Scraping & Rastreo Principal

### `docscraper crawl-link`

Discover all associated links for a single documentation URL and scrape to markdown with Mermaid tables.

**Argumentos**

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `sources` | `str…` | sí | Documentation URL or file path, optionally followed by [output_dir] and [tech]. |

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--scrape, --no-scrape` | `boolean` | `—` | no | Immediately scrape all discovered associated links. |
| `--concurrency, -c` | `int range` | `2` | no | Worker concurrency for scraping. |
| `--output-dir, -o` | `path` | `—` | no | Output directory for scraped markdown files. |
| `--tech, -t` | `str` | `—` | no | Technology slug filter (e.g. 'next', 'react', 'uv'). |
| `--limit, -n` | `int range` | `—` | no | Max links to process per technology. |
| `--save-lists` | `boolean` | `true` | no | Save discovered link lists to disk in out/discovered/. |
| `--mermaid-tables, --no-mermaid-tables` | `boolean` | `true` | no | Convert HTML/Markdown tables to Mermaid diagrams in output files. |
| `--json` | `boolean` | `false` | no | Output JSON summary. |
| `--layout, -l` | `str` | `hierarchical` | no | File layout mode: hierarchical, flat, by-section, numbered, nested. |
| `--flat` | `boolean` | `false` | no | Shortcut for --layout flat (all files in one single folder without subfolders). |
| `--bundle, --no-bundle` | `boolean` | `false` | no | Generate a consolidated single Markdown file (combined.md) with Table of Contents. |

### `docscraper crawl-links`

Discover all associated links for documentation URLs, save inventories and optionally scrape all (Fase Crawl).

**Argumentos**

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `sources` | `str…` | sí | Path(s) to .txt/.md file or direct documentation URLs, optionally followed by [output_dir] and [tech]. |

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--scrape, --no-scrape` | `boolean` | `—` | no | Immediately scrape all discovered associated links. |
| `--concurrency, -c` | `int range` | `2` | no | Worker concurrency for scraping. |
| `--output-dir, -o` | `path` | `—` | no | Output directory for scraped markdown files. |
| `--tech, -t` | `str` | `—` | no | Technology slug filter (e.g. 'next', 'react', 'uv'). |
| `--limit, -n` | `int range` | `—` | no | Max links to process per technology. |
| `--save-lists` | `boolean` | `true` | no | Save discovered link lists to disk in out/discovered/. |
| `--mermaid-tables, --no-mermaid-tables` | `boolean` | `true` | no | Convert HTML/Markdown tables to Mermaid diagrams in output files. |
| `--json` | `boolean` | `false` | no | Output JSON summary. |
| `--layout, -l` | `str` | `hierarchical` | no | File layout mode: hierarchical, flat, by-section, numbered, nested. |
| `--flat` | `boolean` | `false` | no | Shortcut for --layout flat (all files in one single folder without subfolders). |
| `--bundle, --no-bundle` | `boolean` | `false` | no | Generate a consolidated single Markdown file (combined.md) with Table of Contents. |
| `--dedupe, --no-dedupe` | `boolean` | `true` | no | Remove Markdown files whose body is identical to an earlier plan entry. |
| `--insecure, -k` | `boolean` | `false` | no | Disable SSL/TLS certificate verification. |
| `--ca-bundle` | `path` | `—` | no | Path to custom CA certificate bundle for SSL verification. |
| `--discovered-list` | `path` | `—` | no | Reuse a saved link list (see --save-lists) instead of discovering again. |

### `docscraper run-links`

Orchestrate an end-to-end ad-hoc scraping run from files (.txt/.md) or URLs (Fase 63/64).

**Argumentos**

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `sources` | `str…` | sí | Path(s) to .txt/.md files, direct URL(s) (http/https), or '-' for stdin. |

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--tech, -t` | `str` | `adhoc` | no | Technology slug for the run (default: 'adhoc'). 'adhoc' writes <output>/adhoc/<run_id>/; a concrete tech writes <output>/<tech>/adhoc/. |
| `--concurrency, -c` | `int range` | `2` | no | Worker concurrency (threads). |
| `--output-dir, -o` | `path` | `—` | no | Base output directory. tech='adhoc' writes <dir>/adhoc/<run_id>/; a concrete tech writes <dir>/<tech>/adhoc/. |
| `--render-js` | `boolean` | `false` | no | Force Playwright rendering for SPAs. |
| `--limit, -n` | `int range` | `—` | no | Maximum number of links to process. |
| `--wait, --no-wait` | `boolean` | `true` | no | Wait for workers to finish processing and generate markdown. |
| `--db-path` | `path` | `—` | no | SQLite database path. |
| `--json` | `boolean` | `false` | no | Output summary as JSON. |
| `--log-file` | `path` | `—` | no | Path to write execution log.txt (default: <output_dir>/runs/<run_id>/log.txt). |
| `--tail, -f` | `boolean` | `false` | no | Stream log.txt in real time to console. |
| `--crawl-associated, -a` | `boolean` | `false` | no | Discover and scrape all associated documentation links for each URL. |
| `--mermaid-tables, --no-mermaid-tables` | `boolean` | `true` | no | Convert HTML/Markdown tables to Mermaid diagrams in output files. |
| `--dedupe, --no-dedupe` | `boolean` | `true` | no | Remove Markdown files whose body is identical to an earlier page. |
| `--insecure, -k` | `boolean` | `false` | no | Disable SSL/TLS certificate verification. |
| `--ca-bundle` | `path` | `—` | no | Path to custom CA certificate bundle for SSL verification. |

### `docscraper web`

Scan a website and leave everything in ONE Markdown file. It takes the pages under the address you give, from the sitemap or by following links, and joins them with an index. Internal links point to the page inside the file.

**Argumentos**

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `url` | `str` | sí | Address of any website, or of one page. |

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--output, -o` | `path` | `—` | no | Markdown file to write (default: out/web/<site>.md). |
| `--only-page` | `boolean` | `false` | no | Convert this page without following its links. |
| `--limit, -n` | `int range` | `—` | no | Max pages to include (never above 2000). |
| `--concurrency, -c` | `int range` | `4` | no | Pages to download at the same time. |
| `--insecure` | `boolean` | `false` | no | Accept invalid TLS certificates. |
| `--ca-bundle` | `path` | `—` | no | Custom CA certificate bundle (PEM). |
| `--json` | `boolean` | `false` | no | End with a JSON line describing the result. |


## ⚙️ Pipeline & Conversión

### `docscraper check-links`

Report broken internal links and missing anchors (Phase 12).

**Argumentos**

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `tech` | `str` | sí | Tech key, e.g. ``react`` or ``actix``. |

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--version, -V` | `str` | `—` | no | Concrete version to check. |
| `--config, -c` | `path` | `—` | no | Path to the SiteConfig YAML. Defaults to ``configs/sites/<tech>.yaml``. |
| `--json, --no-json` | `boolean` | `true` | no | Emit JSON (default) or a human-readable table. |

### `docscraper convert`

Convert fetched HTML pages to Markdown (Phase 10/11).

**Argumentos**

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `tech` | `str` | sí | Tech key, e.g. ``react`` or ``actix``. |

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--version, -V` | `str` | `—` | no | Concrete version to convert. |
| `--limit, -n` | `int range` | `—` | no | Maximum number of pages to convert. |
| `--source, -s` | `path` | `—` | no | Override the HTML source root. Defaults to the on-disk ``out/<tech>/<version>/`` tree (one .html per page). Used as a fallback when there is no row in the ``pages`` table for the page (ad-hoc convert runs). |
| `--out, -o` | `path` | `—` | no | Override the Markdown output root. Defaults to ``out/<tech>/<version>/``. |
| `--config, -c` | `path` | `—` | no | Path to the SiteConfig YAML. Defaults to ``configs/sites/<tech>.yaml``. Used to populate the ``license`` field of the frontmatter. |
| `--no-frontmatter` | `boolean` | `false` | no | Skip the YAML frontmatter (Markdown body only). |

> `--version` es obligatorio; sin él devuelve un error JSON.

### `docscraper discover`

Discover URLs for a technology from its cascaded discoverers (Phase 7).

**Argumentos**

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `tech` | `str` | sí | Tech key, e.g. ``react`` or ``actix``. |

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--version, -V` | `str` | `—` | no | Concrete version to discover (e.g. ``19.0``). |
| `--limit, -n` | `int range` | `—` | no | Maximum number of URLs to discover. |
| `--config, -c` | `path` | `—` | no | Path to a SiteConfig YAML. Defaults to ``configs/sites/<tech>.yaml``. |
| `--full, --summary` | `boolean` | `false` | no | Print all discovered URLs (default: just a per-stage summary). |

### `docscraper export`

Export the converted Markdown corpus to a target (Fase 32/33/34).

**Argumentos**

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `tech` | `str` | sí | Tech key. |

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--version, -V` | `str` | `—` | no | Concrete version to export. |
| `--target, -t` | `str` | `notion-zip` | no | Export target. ``notion-zip`` builds a Notion-native ZIP for offline 'Convert ZIP to pages' imports. ``notion`` enqueues an API export through the persistent queue (requires a running worker). ``obsidian`` writes notes into a local vault (``--vault`` or DOCSCRAPER_OBSIDIAN_VAULT_PATH, or a ZIP with ``--out``). ``appflowy`` builds a Markdown tree for its importer (ZIP, or a folder with ``--out-dir``). |
| `--out, -o` | `path` | `—` | no | Output file for the ZIP target. Defaults to ``./out/{tech}-{version}.notion.zip``. |
| `--vault` | `path` | `—` | no | Obsidian vault directory (overrides DOCSCRAPER_OBSIDIAN_VAULT_PATH). |
| `--out-dir` | `path` | `—` | no | AppFlowy: write the Markdown tree to a directory instead of a ZIP. |
| `--wikilinks` | `boolean` | `false` | no | Obsidian: convert internal links to [[wikilinks]] instead of relative Markdown. |
| `--download-images` | `boolean` | `false` | no | Download images into the export (instead of keeping absolute URLs). |
| `--prune` | `boolean` | `false` | no | Obsidian: delete notes from the previous export that no longer exist. |

### `docscraper extract`

Fetch a URL and extract its main content with the site adapter (Phase 9).

**Argumentos**

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `tech` | `str` | sí | Tech key, e.g. ``react`` or ``actix``. |
| `url` | `str` | sí | URL to extract. |

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--config, -c` | `path` | `—` | no | Path to a SiteConfig YAML. Defaults to ``configs/sites/<tech>.yaml``. |

### `docscraper fetch`

Fetch the raw HTML for a technology's URLs (Phase 5: real fetch).

**Argumentos**

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `tech` | `str` | sí | Tech key. |
| `url` | `str` | sí | URL to fetch. |

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--version, -V` | `str` | `—` | no | Concrete version to fetch. |
| `--force, -f` | `boolean` | `false` | no | Bypass conditional GET (always re-download). |
| `--no-robots` | `boolean` | `false` | no | Skip the robots.txt check (use only for trusted hosts). |

> `--version` es obligatorio; sin él devuelve un error JSON.

### `docscraper render`

Render a URL with Playwright and print the resulting HTML metadata.

**Argumentos**

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `url` | `str` | sí | URL to render with Playwright. |

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--selector, -s` | `str` | `—` | no | CSS selector to wait for before capturing the HTML. |
| `--wait-until, -w` | `str` | `domcontentloaded` | no | Playwright wait_until (load|domcontentloaded|networkidle|commit). |
| `--timeout, -t` | `int range` | `30` | no | Navigation + selector timeout in seconds. |
| `--headless, --no-headless` | `boolean` | `true` | no | Run the browser headlessly (default: headless). |

### `docscraper rewrite-links`

Rewrite internal links (and optionally download images) in place (Phase 12).

**Argumentos**

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `tech` | `str` | sí | Tech key, e.g. ``react`` or ``actix``. |

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--version, -V` | `str` | `—` | no | Concrete version to convert. |
| `--limit, -n` | `int range` | `—` | no | Maximum number of pages to rewrite. |
| `--config, -c` | `path` | `—` | no | Path to the SiteConfig YAML. Defaults to ``configs/sites/<tech>.yaml``. |
| `--download-images` | `boolean` | `false` | no | Download remote images into ``_assets/`` (default: leave URLs absolute). |
| `--dry-run` | `boolean` | `false` | no | Report what would change without writing to disk. |

### `docscraper validate`

Run the quality validators on each MD of the corpus (Phase 19).

**Argumentos**

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `tech` | `str` | sí | Tech key, e.g. ``react`` or ``actix``. |

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--version, -V` | `str` | `—` | no | Concrete version to validate. |
| `--limit, -n` | `int range` | `—` | no | Maximum number of pages to validate. |
| `--db, --db-path` | `path` | `—` | no | Override the SQLite path (default: ``./.data/docscraper.sqlite``). |
| `--json, --no-json` | `boolean` | `true` | no | Emit JSON (default) or human-readable text. |

> `--version` es obligatorio; sin él devuelve `{"ok": false, "error": "--version is required"}`.


## 📊 Gestión de Corridas

### `docscraper canary`

Run the selector-regression canary (Fase 37).

**Argumentos**

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `tech` | `str…` | no | Tech key(s) to canary. Use ``--all`` for every config. |

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--all` | `boolean` | `false` | no | Canary every config in ``configs/sites/`` (ignores positional ``tech``). |
| `--limit, -n` | `int range` | `5` | no | URLs per tech (default 5). |
| `--out` | `path` | `—` | no | NDJSON output path. Default: ``out/_canary/<UTC-date>.ndjson``. |
| `--update-baseline` | `boolean` | `false` | no | Replace the baseline with the just-collected observations. |
| `--offline, --online` | `boolean` | `false` | no | Serve pages from the on-disk fixture tree (default: respect DOCSCRAPER_CANARY_OFFLINE). |
| `--offline-root` | `path` | `—` | no | Directory to serve in offline mode. Default: ``bench/fixtures``. |
| `--tolerance` | `float range` | `0.2` | no | Allowed regression on the page length (default 0.2 = 20%%). |
| `--fail-fast` | `boolean` | `false` | no | Exit on the first regression. |
| `--json` | `boolean` | `false` | no | Emit a single JSON document instead of NDJSON lines. |

### `docscraper cancel`

Cancel a run (Fase 35).

**Argumentos**

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `run_id` | `str` | sí | Run id to cancel. |

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--db` | `path` | `—` | no | Override the SQLite path. |

### `docscraper diff`

Compare two runs and report added/removed/changed pages (Phase 18).

**Argumentos**

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `run_a` | `str` | sí | First run id (e.g. ``run-2025-01-01``). |
| `run_b` | `str` | sí | Second run id to compare against ``run_a``. |

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--json, --no-json` | `boolean` | `true` | no | Emit JSON (default) or human-readable text. |
| `--db` | `path` | `—` | no | Override the SQLite path (default: ``./.data/docscraper.sqlite``). |

### `docscraper list`

List recent runs (Fase 35).

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--tech` | `str` | `—` | no | Filter by tech key (e.g. ``react``). |
| `--status` | `str` | `—` | no | Filter by run status (queued, running, succeeded, failed, cancelled). |
| `--limit, -n` | `int range` | `20` | no | Maximum number of runs to return. |
| `--db` | `path` | `—` | no | Override the SQLite path. |
| `--json, --no-json` | `boolean` | `true` | no | Emit JSON (default) or a human table. |

### `docscraper run`

Enqueue an end-to-end pipeline run for a technology. The pipeline runs ``discover → fetch → convert → validate → link_check → export``, with each stage enqueued by the previous one. Both this CLI and ``POST /v1/runs`` call into :mod:`docscraper.pipeline` so the two surfaces are always in sync.

**Argumentos**

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `tech` | `str` | sí | Tech key. |

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--version, -V` | `str` | `—` | no | Concrete version to run. |
| `--stages, -s` | `str` | `—` | no | Pipeline stages to execute (comma-separated, e.g. ``discover,fetch``). |
| `--force, -f` | `boolean` | `false` | no | Re-process pages even if their content_hash matches. |
| `--limit, -n` | `int range` | `—` | no | Maximum number of pages to process. |
| `--idempotency-key, -k` | `str` | `—` | no | Idempotency key to deduplicate runs. |
| `--recover` | `boolean` | `false` | no | If a run with the same idempotency_key already exists, re-enqueue its unfinished stages instead of returning the cached result (Fase 35). |

> `--version` es obligatorio; sin él devuelve un error JSON.

### `docscraper status`

Show the detailed status of one run (Fase 35).

**Argumentos**

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `run_id` | `str` | sí | Run id (e.g. ``run-...``). |

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--db` | `path` | `—` | no | Override the SQLite path. |
| `--json, --no-json` | `boolean` | `true` | no | Emit JSON (default) or a human table. |

### `docscraper top`

Live interactive service load and progress dashboard (circuito de carga en vivo).

**Argumentos**

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `run_id` | `str` | no | Optional Run ID to monitor (defaults to currently running or most recent run). |

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--db` | `path` | `—` | no | Override the SQLite database path. |
| `--rate, -r` | `float range` | `1.0` | no | Refresh rate in seconds. |
| `--once` | `boolean` | `false` | no | Print a single dashboard snapshot and exit. |


## 🌐 API & Infraestructura

### `docscraper resolve-version`

Resolve the latest version of a technology (Phase 8: real).

**Argumentos**

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `tech` | `str` | sí | Tech key, e.g. ``react`` or ``actix``. |

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--config, -c` | `path` | `—` | no | Path to a SiteConfig YAML. Defaults to ``configs/sites/<tech>.yaml``. |

### `docscraper serve`

Start the Robyn HTTP API (Phase 20-25).

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--host, -H` | `str` | `—` | no | Interface to bind (default 127.0.0.1). |
| `--port, -p` | `int range` | `—` | no | TCP port (default 8080). 0 = OS-assigned ephemeral port. |
| `--workers, -w` | `int range` | `—` | no | Workers per Robyn process. |
| `--processes, -P` | `int range` | `—` | no | Robyn processes (multi-process mode). |
| `--fast` | `boolean` | `false` | no | Enable Robyn's optimised handler compilation. Fase 27 tuning: --fast consistently yields 5-15%% more throughput on CPU-bound handlers. |
| `--allow-public-bind` | `boolean` | `false` | no | Allow binding to a non-loopback address (e.g. 0.0.0.0). Off by default; required for docker compose / reverse-proxy deployments that intentionally expose the API. |

### `docscraper version`

Print the docscraper version.

### `docscraper worker`

Start a queue worker process.

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--concurrency, -c` | `int range` | `—` | no | Number of concurrent jobs per worker. |
| `--max-jobs, -m` | `int range` | `—` | no | Stop after processing this many jobs. |
| `--lease-seconds` | `int range` | `30` | no | Lease duration in seconds for a claimed job. |


## 💻 Interactivo & Utilidades

### `docscraper init`

Open the terminal app (same as running ``docscraper`` without arguments).

### `docscraper logs`

View and tail execution logs for a run or technology crawl.

**Argumentos**

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `target` | `str` | sí | Run ID, tech name, or folder path (e.g. 'nextjs', 'actix', or a run UUID). |

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--follow, -f` | `boolean` | `false` | no | Follow log output in real time as new lines are appended. |
| `--lines, -n` | `int range` | `50` | no | Number of lines to show (default: 50). |
| `--json` | `boolean` | `false` | no | Output structured JSON records from .ndjson if available. |
| `--output-dir, -o` | `path` | `—` | no | Base output directory (default: settings.output_dir, normally ./out). |

### `docscraper menu`

Open the terminal app (same as running ``docscraper`` without arguments).

### `docscraper new-adapter`

Create the YAML config, fixture and test scaffold for a new adapter.

**Argumentos**

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `tech` | `str` | sí | Technology slug, e.g. 'robyn'. |

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--name` | `str` | `—` | no | Human-readable name (default: capitalized tech). |
| `--base-url` | `str` | `—` | no | Documentation base URL. |
| `--output-dir` | `path` | `configs/sites` | no | Directory for configs/sites/<tech>.yaml. |
| `--fixtures-dir` | `path` | `tests/fixtures` | no | Directory for test fixtures. |
| `--tests-dir` | `path` | `tests` | no | Directory for generated tests. |
| `--force` | `boolean` | `false` | no | Overwrite existing files. |

### `docscraper parse-links`

Parse, validate and inspect links from .txt, .md, or direct URLs (Fase 62).

**Argumentos**

| Nombre | Tipo | Requerido | Descripción |
|---|---|---|---|
| `sources` | `str…` | sí | Path(s) to .txt or .md file, direct URL(s) (http/https), or '-' for stdin. |

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--json` | `boolean` | `false` | no | Output results as JSON. |
| `--validate` | `boolean` | `false` | no | Perform HTTP HEAD check to validate accessibility of discovered URLs. |
| `--base-url, -b` | `str` | `—` | no | Base URL to resolve relative links if any. |
| `--crawl-associated, -a` | `boolean` | `false` | no | Discover and expand all associated documentation links for each source URL. |

### `docscraper paths`

Show the resolved DB, output, logs and config paths (plus latest runs).

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--json` | `boolean` | `false` | no | Emit the resolved paths and latest runs as JSON. |


## 🩺 Mantenimiento

### `docscraper prune-errors`

Delete stale or orphan error samples under ``error_samples_dir``.

**Opciones**

| Flags | Tipo | Default | Requerido | Descripción |
|---|---|---|---|---|
| `--days` | `int` | `—` | no | Retention window in days (default: settings.error_sample_retention_days). |
| `--apply` | `boolean` | `false` | no | Delete the samples (default: dry-run). |

## Notas de rutas

- `run-links` con `--tech adhoc` (default) escribe en `<output_dir>/adhoc/<run_id>/`; con un tech concreto usa `<output_dir>/<tech>/adhoc/<ruta-url>/index.md`.
- `crawl-links` escribe en `<output_dir>/<root_folder_name>/`.
- `-o/--output-dir` cambia solo la salida; `--db-path`/`DOCSCRAPER_DB_PATH` cambia la DB.
- `docscraper paths --json` muestra los valores resueltos.
