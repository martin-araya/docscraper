# docscraper TUI: diseño

Estado: aprobado el 2026-12-28 (con el añadido del instalador de Homebrew).

## Para qué

Lanzar y seguir scrapings sin memorizar comandos ni opciones. La app de
terminal es la entrada principal; los comandos quedan para scripts, Docker y
automatización.

## Qué se construye

`docscraper` sin argumentos (en una terminal interactiva) y `docscraper menu`
abren la app. Seis modos, a una tecla (`1`-`6`):

| Modo | Qué hace |
|---|---|
| Rastrear | URL, orden de archivos, límite, concurrencia y opciones avanzadas. **Descubrir** muestra cuántas páginas hay antes de descargar; **Iniciar** descarga. |
| Lista URLs | Pegar URLs o indicar un `.txt`/`.md`. Render JS, enlaces asociados, dedupe. |
| Pipeline | Tecnología configurada, versión y etapas; arranca los workers que hagan falta. |
| Corridas | Historial (rastreos incluidos), progreso en vivo, errores, registro, cancelar. |
| Corpus | Ver los Markdown, validarlos y exportarlos (Notion ZIP/API, Obsidian, AppFlowy). |
| Sistema | Rutas y configuración, API y workers (iniciar/detener). |

Reglas:

- Las tareas siguen corriendo al cambiar de modo.
- Salir con algo en marcha pide confirmación.
- Los comandos actuales siguen funcionando igual.
- El menú de preguntas anterior desaparece.

Homebrew: `brew install` desde un tap en este mismo repositorio.

## No objetivos

Reescribir el scraper, cambiar la API HTTP, cubrir en la app los comandos de
depuración de una sola página (`fetch`, `extract`, `render`).

## Enfoques

1. **La app lanza los comandos como procesos hijos y lee SQLite** (elegido).
   La conversión usa CPU y no congela la pantalla, un fallo no tumba la app, no
   hay dos implementaciones. Coste: hay que registrar los rastreos en SQLite.
2. Importar y llamar a las funciones de `cli.py` en hilos. Menos procesos, pero
   escriben en stdout, modifican `os.environ` y no se pueden cancelar.
3. Extraer una capa de servicios de `cli.py` (3700 líneas). Lo más limpio a
   largo plazo; demasiado riesgo para lo que aporta ahora.

## Decisiones propias (corregibles)

- Textual como librería.
- Los rastreos se guardan con versión `crawl`; si el registro falla, el rastreo
  continúa.
- Si la carpeta actual no parece un proyecto docscraper, la app trabaja en
  `~/docscraper` en vez de sembrar carpetas donde estés.
- Las configuraciones de sitios viajan dentro del paquete instalado; las de
  `./configs/sites` tienen prioridad.
- Corpus muestra también las carpetas ya descargadas que no están en la base de
  datos, solo para leer.
