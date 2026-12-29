# Solucion de problemas

## Diagnostico en 30 segundos

```bash
cd backend
uv run docscraper --version
uv run docscraper paths
uv run docscraper list --limit 5
```

Si esos tres fallan, el problema es de instalacion o de rutas, no del scraper.
Si funcionan, el problema esta en un comando concreto: revisa `logs`, `status` y
`top`.

## Sintomas frecuentes

| Sintoma | Causa probable | Solucion |
|---|---|---|
| `command not found: docscraper` | No instalado global | Usa `uv run docscraper ...` o `uv tool install ./backend` |
| `Refusing to load formula ... from untrusted tap` | Homebrew 7 no confia en taps ajenos | `brew trust --formula martin-araya/docscraper/docscraper` |
| Las teclas `1`-`6` o `q` se escriben en un campo | El cursor esta en un campo de la app | Pulsa `Esc` antes |
| La app no muestra mis corridas | Se abrio en otra carpeta | Mira **Sistema** y abrela donde esta tu `.data` |
| `uv: command not found` | uv ausente | Instala uv o usa Docker |
| `uv sync` falla | Python/proxy/red | `uv python install 3.12`; revisa proxy; usa Docker |
| `--version is required` | Falta la version | Anade `--version <v>` |
| No aparecen los `.md` | `-o` no mueve la DB | Usa `--db-path`; ejecuta `paths` |
| `run not found` | DB distinta | Mismo `DOCSCRAPER_DB_PATH` en CLI/worker |
| 404 al descargar | Barra final o ruta | Prueba sin barra final; revisa `docs/paths.md` |
| 403 / `ROBOTS` | robots.txt bloquea | Respeta el bloqueo o usa un host permitido |
| `CERTIFICATE_VERIFY_FAILED` | CA corporativa | `--ca-bundle corp-ca.pem` |
| Falta Chromium | Pagina con JS | `uv run playwright install chromium` |
| `Port 8080 already in use` | Otro proceso | `serve --port 8081` |
| API 401 | Token ausente/incorrecto | Define `DOCSCRAPER_API_TOKEN` y envia Bearer |
| API 422 | Body invalido | Revisa `tech`, `version` y `stages` |
| Notion 401/403 | Token o pagina no compartida | Ver `backend/docs/notion-setup.md` |
| Worker no procesa | DB/output distintos | Igual `DOCSCRAPER_DB_PATH` y `out/` en API y worker |
| Tests de integracion fallan | Red/servicios externos | `pytest tests/unit tests/api -q` |
| `docs/cli.md` desactualizado | Comando nuevo | `just docs` |

## Instalacion

### `uv` no esta instalado

macOS / Linux:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Windows:

```powershell
irm https://astral.sh/uv/install.ps1 | iex
```

### Python incorrecto

```bash
cd backend
uv python install 3.12
uv sync
uv run python --version   # 3.12.x
```

### `uv sync` falla por red o proxy

```bash
export HTTPS_PROXY=http://proxy:8080
export HTTP_PROXY=http://proxy:8080
uv sync
```

Si persiste, usa Docker:

```bash
cd backend
cp .env.example .env
docker compose up -d --build
```

### Quiero el comando global

```bash
./scripts/install.sh          # macOS / Linux
.\scripts\install.ps1         # Windows
# o
uv tool install /ruta/a/docscraper/backend
```

Si el comando no aparece, abre una terminal nueva o revisa que
`~/.local/bin` este en `PATH`.

## Rutas y base de datos

El error mas comun es mirar una carpeta distinta a la que la app escribe.

```bash
uv run docscraper paths
```

Recuerda:

- `-o` cambia **solo** `output_dir`.
- La DB vive en `DOCSCRAPER_DB_PATH` (default `./.data/docscraper.sqlite`).
- Los logs viven en `<output_dir>/runs/<run_id>/`.

Si usaste `-o out/transbank`, la DB sigue en `./.data` salvo que hayas pasado
`--db-path`. Para mantener todo junto:

```bash
uv run docscraper run-links urls.txt -t transbank -o ./out \
  --db-path ./out/.data/docscraper.sqlite
```

## Descargas

### 404 por barra final

La normalizacion quita la barra final salvo en `/`. Si un sitio exige la barra,
prueba la URL sin barra o documenta la excepcion.

### robots.txt

Un `robots.txt` ausente (404) se interpreta como sin restricciones. Si un host
esta bloqueado veras un diagnostico `ROBOTS`. Respeta el bloqueo.

### TLS / certificados

`truststore` usa el almacen del sistema. Si tu empresa intercepta TLS:

```bash
uv run docscraper crawl-links https://docs.example.com --ca-bundle corp-ca.pem
```

Solo en local: `--insecure` (o `-k`).

### Paginas con JavaScript

Algunas docs cargan contenido por JS. Instala Chromium:

```bash
uv run playwright install chromium
# Linux, dependencias del sistema:
uv run playwright install --with-deps chromium
```

Luego usa `render` o el pipeline con `needs_js: true` en el site config.

## API y workers

### 401

```bash
export DOCSCRAPER_API_TOKEN="un-token-largo"
curl -H "Authorization: Bearer $DOCSCRAPER_API_TOKEN" \
  http://127.0.0.1:8080/v1/runs/<run_id>
```

### El worker no procesa

Comprueba que API y worker usan la misma DB y el mismo `out/`:

```bash
uv run docscraper paths
docker compose exec api docscraper paths
docker compose exec worker docscraper paths
```

Asegura que el worker esta vivo:

```bash
uv run docscraper worker --concurrency 1
# o
docker compose logs -f worker
```

### Run atascado

```bash
uv run docscraper status <run_id>
uv run docscraper logs <run_id>
```

El worker reconcilia runs atascados al arrancar; si sigue atascado, reinicia el
worker. Para cancelar:

```bash
uv run docscraper cancel <run_id>
```

## Notion

Checklist:

1. `DOCSCRAPER_NOTION_TOKEN` empieza con `secret_`.
2. La pagina padre esta compartida con la integracion.
3. `DOCSCRAPER_NOTION_PARENT_PAGE_ID` es el id de 32 caracteres de la URL.
4. La integracion tiene permisos de insertar y actualizar contenido.

Prueba primero el ZIP:

```bash
uv run docscraper export react --version 1.0 --target notion-zip --out react.zip
```

Si el ZIP funciona y la API falla, el problema es de credenciales/permisos.

## Docker

```bash
docker compose ps
docker compose logs -f --tail=200
```

- `api` debe estar `healthy`.
- `worker` debe estar `running`.
- Ambos deben montar el mismo `out/` y `.data/`.
- Si cambias `.env`, recrea: `docker compose up -d --force-recreate`.

## Tests

Offline (recomendado para validar la instalacion):

```bash
uv run pytest tests/unit tests/api -q
```

Integracion (puede requerir red, navegador o servicios):

```bash
uv run pytest tests/integration -q
```

Si un test de integracion falla por red/servicios, no indica que la app no
funcione; usa la suite offline como garantia.

## Limpieza

```bash
# Muestras de error viejas/huerfanas (dry-run primero)
uv run docscraper prune-errors --days 30
uv run docscraper prune-errors --days 30 --apply

# Caches de desarrollo
just clean   # ojo: tambien borra .venv
```

`just clean` elimina `.venv`; si lo usas, vuelve a ejecutar `uv sync`.

## Ultimo recurso

1. Borra caches y reinstala:

```bash
cd backend
rm -rf .venv .pytest_cache .ruff_cache .mypy_cache
uv sync
uv run docscraper --version
```

2. Si sigue fallando, usa Docker (no depende de tu Python):

```bash
cd backend
docker compose down
docker compose up -d --build
curl -fsS http://127.0.0.1:8080/health
```

3. Si nada funciona, abre un issue con:

```bash
uv run docscraper --version
uv run docscraper paths --json
uv run python --version
uv --version
```

y el error completo (sin tokens ni credenciales).