# docscraper

**Documentacion tecnica -> Markdown de alta fidelidad -> Notion, Obsidian o
AppFlowy**, con una app de terminal, CLI, API y workers. Convierte documentacion oficial o listas de URLs en un corpus Markdown
limpio, estructurado y listo para publicar, o cualquier sitio web en un solo
archivo `.md`.

```mermaid
flowchart LR
    CLI["App / CLI"] -->|encola| Q[("SQLite WAL")]
    API["Robyn API"] -->|encola| Q
    Q --> W["Workers"]
    W --> D["Discover"]
    D --> F["Fetch / Render"]
    F --> C["Extract + Convert"]
    C --> V["Validate"]
    V --> L["Link check"]
    V --> E["Export"]
    E --> MD[("out/**/*.md")]
    E --> N["Notion / Obsidian / AppFlowy"]
```

## Elige tu ruta

| Situacion | Ruta | Tiempo |
|---|---|---|
| Tengo Python 3.12 y uv | [Instalacion con uv](getting-started.md) | 2 min |
| Uso Homebrew | [brew](getting-started.md#con-homebrew-macos-y-linux) | 2 min |
| Quiero el comando global | [uv tool / instaladores](getting-started.md) | 2 min |
| No quiero instalar Python | [Docker](getting-started.md) | 5 min |

Con cualquiera de las dos primeras, ejecuta `docscraper init` para
abrir [la app](app.md) y sigue la [prueba de 5 minutos](app.md#probarla-en-5-minutos).

## Verificacion en 60 segundos

```bash
cd backend
uv run docscraper --version
uv run docscraper --help
uv run docscraper paths
uv run pytest tests/unit tests/api -q
```

Los cuatro comandos funcionan sin red y deben salir con codigo 0.

## Primer corpus

```bash
cd backend
uv run docscraper run-links ../lista.txt -t demo -o ./out \
  --db-path ./out/.data/docscraper.sqlite
uv run docscraper validate demo --version adhoc \
  --db-path ./out/.data/docscraper.sqlite
```

## Secciones

- [Empezar](getting-started.md): instalacion, verificacion y primer corpus.
- [La app](app.md): modos, teclas y prueba guiada.
- [Uso](usage.md): recetas de CLI, API, workers y Notion.
- [Exportar](export-targets.md): Notion, Obsidian y AppFlowy.
- [Configuracion](configuration.md): variables, rutas, SSL y limites.
- [Solucion de problemas](troubleshooting.md): diagnostico y arreglos.
- [FAQ](faq.md): dudas frecuentes.

## Referencia completa

- `backend/README.md`: README completo de la aplicacion.
- `backend/docs/cli.md`: todos los comandos y opciones.
- `backend/docs/api.md` y `backend/docs/openapi.json`: API.
- `backend/docs/paths.md`: donde queda cada artefacto.
- `backend/docs/quality.md`: calidad, H1 y duplicados.
- `backend/docs/notion-setup.md`: configurar Notion.

## Licencia

Gratis para uso no comercial, con la licencia PolyForm Noncommercial 1.0.0: ver
[LICENSE](https://github.com/martin-araya/docscraper/blob/dev/LICENSE). El uso comercial, incluido el interno de una empresa,
necesita una licencia de pago: ver [COMMERCIAL.md](https://github.com/martin-araya/docscraper/blob/dev/COMMERCIAL.md) o escribe a
<martin@tehuti.cl>.