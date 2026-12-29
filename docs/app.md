# La app

Ejecuta `docscraper` sin argumentos (o `uv run docscraper` desde `backend/`)
para abrir la app de terminal. Hace lo mismo que los [comandos](usage.md), sin
tener que recordar opciones.

| Tecla | Modo | Para qué |
|---|---|---|
| `1` | Rastrear | Descargar una documentación completa a partir de su URL |
| `2` | Lista URLs | Convertir solo las páginas que pegues o tengas en un archivo |
| `3` | Pipeline | Ejecutar por etapas una tecnología configurada |
| `4` | Corridas | Ver el historial, el progreso, los errores y el registro; cancelar |
| `5` | Corpus | Leer, validar y exportar el Markdown |
| `6` | Sistema | Rutas, API, workers y navegador para sitios con JavaScript |

Otras teclas: `Enter` entra en el modo elegido, `Tab` pasa de un campo a otro,
`Esc` vuelve al menú, `?` muestra la ayuda y `q` sale. Las letras y los números
funcionan como atajos cuando no estás escribiendo en un campo; pulsa `Esc` antes.

## Rastrear un sitio

1. Pulsa `1`, `Enter` y escribe la URL.
2. **Descubrir** (opcional) muestra cuántas páginas hay, sin descargar nada.
3. **Iniciar** descarga. Si acabas de descubrir, no repite la búsqueda.

Puedes cambiar de modo mientras descarga. **Cancelar** conserva lo que ya se
haya guardado. Si sales con tareas en marcha, la app pregunta antes de
detenerlas.

## Dónde se guarda

Si abres la app en una carpeta que contiene `configs/sites` o `.data`, trabaja
ahí. En cualquier otra, usa `~/docscraper`. **Sistema** muestra las rutas.

Las corridas de la app y las de los comandos comparten historial cuando usan la
misma base de datos. Los rastreos aparecen con la versión `crawl`:

```bash
docscraper list
docscraper validate uv --version crawl
docscraper export uv --version crawl --target obsidian
```

Las carpetas de `out/` descargadas antes de que existiera el historial aparecen
en Corpus en modo de solo lectura. Para validarlas o exportarlas, vuelve a
rastrear el sitio.
