# Rutas y artefactos

Esta página responde "¿dónde quedó todo?". Los valores por defecto dependen
del directorio desde el que se ejecuta el CLI; usa `docscraper paths` para
ver siempre los valores resueltos.

## Defaults

| Ajuste | Variable | Default |
|---|---|---|
| Salida | `DOCSCRAPER_OUTPUT_DIR` | `./out` |
| Datos | `DOCSCRAPER_DATA_DIR` | `./.data` |
| SQLite | `DOCSCRAPER_DB_PATH` | `./.data/docscraper.sqlite` |
| Configs | `DOCSCRAPER_CONFIG_DIR` | `./configs` |
| Muestras de error | `DOCSCRAPER_ERROR_SAMPLES_DIR` | `./out/_errors` |

`-o/--output-dir` cambia **solo** `output_dir`. `--db-path` (o `--db` en los
comandos que lo usan) cambia **solo** la DB. No mueven los logs ni la
configuración automáticamente.

## Por comando

| Comando | Dónde escribe |
|---|---|
| `crawl-links` / `crawl-link` | `<output_dir>/<root_folder_name>/` (o directamente `<output_dir>` si su nombre coincide) |
| `run-links` (`--tech adhoc`) | `<output_dir>/adhoc/<run_id>/<slug>.md`; log en `<output_dir>/runs/<run_id>/log.txt` |
| `run-links` (`--tech <otro>`) | `<output_dir>/<tech>/adhoc/<ruta-url>/index.md`; log en `<output_dir>/runs/<run_id>/log.txt` |
| `run` / `fetch` / `convert` | `<output_dir>/<tech>/<version>/...` (`--version` obligatorio) |
| `export --target notion-zip` | La ruta indicada en `--out` |
| `extract` / `render` | Las rutas indicadas en `--output` / `--out` |
| `top` | Lee la DB (`settings.db_path`) |
| `logs` | `<output_dir>/runs/<run_id>/log.txt` o un archivo/tech explícito |
| `paths` | No escribe: imprime las rutas resueltas |

`run-links` usa el layout de páginas cuando `--tech` no es `adhoc`:
`<output_dir>/<tech>/adhoc/<ruta-url>/index.md`. Con el tech default `adhoc`
usa `<output_dir>/adhoc/<run_id>/<slug>.md`. El log siempre queda en
`<output_dir>/runs/<run_id>/log.txt`.

## Ejemplo: run-links con tech concreto

```text
out/
├── transbank/
│   └── adhoc/
│       ├── referencia/index.md
│       └── referencia/host-to-host/index.md
└── runs/<run_id>/log.txt
```

## Ejemplo: run-links con tech=adhoc y `-o out/transbank`

```text
out/transbank/
├── adhoc/
│   └── f4c6fb4a0b8645519ad327217c04195b/
│       ├── referencia.md
│       └── ...
├── runs/
│   └── f4c6fb4a0b8645519ad327217c04195b/
│       ├── log.txt
│       └── log.ndjson
└── .data/                      # solo si se pasó --db-path aquí
    └── docscraper.sqlite
```

## Ejemplo: crawl-links

```text
out/react/
├── plan.md
├── crawl.log
├── crawl.ndjson
├── summary.md
├── summary.json
├── combined.md                 # con --bundle
├── discovered/                 # con --save-lists
│   └── all_associated_links.txt
└── <secciones>/*.md
```

## Encontrar una corrida

```bash
docscraper paths
docscraper list --limit 5
docscraper status <run_id>
docscraper logs <run_id>
```

`logs` busca por defecto en `settings.output_dir/runs/`. Si ejecutaste con un
`-o` distinto y no está en el entorno, pasa `-o <output_dir>` o usa la ruta
completa que devuelve `run-links --json` en `log_file`.
