# Exportar a Notion, Obsidian y AppFlowy

`docscraper export <tech> -V <version> --target <target>` convierte el corpus
Markdown en un artefacto utilizable por cada herramienta.

| Target | Salida | Integracion |
|---|---|---|
| `notion-zip` | ZIP `{tech}-{version}.notion.zip` | Importador *Convert ZIP to pages* de Notion |
| `notion` | Job en cola -> API de Notion | Requiere token + pagina padre + worker |
| `obsidian` | Vault local (`--vault`) o ZIP (`--out`) | Escribe `.md` directamente en el vault |
| `appflowy` | ZIP o carpeta (`--out-dir`) | Import > Markdown de AppFlowy |

## Notion

ZIP offline:

```bash
docscraper export react -V 1.0 --target notion-zip --out react.zip
```

API (idempotente, via worker):

```bash
export DOCSCRAPER_NOTION_TOKEN="secret_..."
export DOCSCRAPER_NOTION_PARENT_PAGE_ID="0000000000000000000000000000dead"
docscraper serve --port 8080
docscraper worker --concurrency 2

curl -sS -X POST http://127.0.0.1:8080/v1/export/notion \
  -H "Authorization: Bearer ${DOCSCRAPER_API_TOKEN}" \
  -H "Content-Type: application/json" \
  -d '{"tech":"react","version":"1.0"}'
```

Importar el ZIP: en Notion, **Settings -> Import -> Convert ZIP to pages**. El
importador aplana `<details>` y descarta anclas internas; el camino API conserva
mas fidelidad.

## Obsidian

Obsidian no tiene API oficial; la integracion nativa es escribir en el vault.
Configura el vault por variable o por flag:

```bash
export DOCSCRAPER_OBSIDIAN_VAULT_PATH="$HOME/Documents/Obsidian/MiVault"
docscraper export emdash -V adhoc --target obsidian
# o
docscraper export emdash -V adhoc --target obsidian --vault /ruta/al/vault
```

Resultado:

```
<vault>/<DOCSCRAPER_OBSIDIAN_SUBDIR>/<tech>/<version>/
├── _MOC.md                 # mapa de contenido con enlaces
├── _attachments/            # solo con --download-images
├── .docscraper-export.json  # manifiesto de idempotencia
└── <seccion>/<slug>.md
```

- Cada `index.md` del corpus se renombra a `<slug>.md`; se preservan las carpetas.
- Enlaces internos reescritos a **Markdown relativo** (o `--wikilinks`).
- `--download-images` descarga imagenes a `_attachments/` y reescribe los `src`.
- Re-exportar omite notas sin cambios; `--prune` elimina las que ya no existen.
- El subdir evita tocar tus notas personales; `.obsidian/` nunca se modifica.

```bash
docscraper export emdash -V adhoc --target obsidian \
  --vault "$HOME/Obsidian/MiVault" --wikilinks --download-images --prune
```

Para compartir o archivar, genera un ZIP con el mismo arbol:

```bash
docscraper export emdash -V adhoc --target obsidian --out emdash.obsidian.zip
```

## AppFlowy

El servidor AppFlowy open source esta archivado y el actual es closed-source sin
API publica estable; el camino soportado es la importacion de Markdown. El target
genera un arbol con nombres unicos y sin frontmatter YAML:

```bash
docscraper export emdash -V adhoc --target appflowy --out emdash.appflowy.zip
# o una carpeta:
docscraper export emdash -V adhoc --target appflowy --out-dir ./appflowy-emdash
```

Estructura del ZIP:

```
emdash-adhoc/
├── _MOC.md
├── images/          # solo con --download-images
└── <seccion>/<slug>.md
```

Importar: descomprime el ZIP y en AppFlowy usa **Import -> Markdown** sobre la
carpeta (o arrastra los `.md`). Cada archivo se convierte en una pagina.

## API

Descargas equivalentes (streaming ZIP, pensadas para CI/remoto):

```bash
GET /v1/export/obsidian-zip/{tech}/{version}
GET /v1/export/appflowy-zip/{tech}/{version}
```

Devuelven `404 application/problem+json` si no hay paginas. La API **no** escribe
en vaults ni en rutas del servidor: eso queda en el CLI.

## Opciones comunes

| Flag | Targets | Efecto |
|---|---|---|
| `-V/--version` | todos | Version concreta (default `latest`) |
| `--out PATH` | todos los ZIP | Fichero de salida |
| `--out-dir DIR` | appflowy | Escribe carpeta en vez de ZIP |
| `--vault PATH` | obsidian | Vault (override del env) |
| `--wikilinks` | obsidian | `[[nota|texto]]` en vez de enlaces relativos |
| `--download-images` | obsidian, appflowy | Descarga imagenes al export |
| `--prune` | obsidian | Borra notas del export anterior que ya no existen |

La salida es JSON: `ok`, `target`, `tech`, `version`, `pages`, `written`,
`skipped`, `pruned` y `out`/`root`/`bytes` segun el destino.
