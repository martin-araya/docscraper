# La app

Ejecuta `docscraper init` (o `uv run docscraper init` desde `backend/`) para
abrir la app de terminal. `docscraper` sin argumentos hace lo mismo, y también
vale escribirlo con dos «p»: `docscrapper init`. Hace lo mismo que los [comandos](usage.md), sin
tener que recordar opciones.

| Tecla | Modo | Para qué |
|---|---|---|
| `1` | Rastrear | Descargar una documentación completa a partir de su URL |
| `2` | Web a .md | Escanear cualquier sitio web y dejarlo todo en un solo archivo |
| `3` | Lista URLs | Convertir solo las páginas que pegues o tengas en un archivo |
| `4` | Pipeline | Ejecutar por etapas una tecnología configurada |
| `5` | Corridas | Ver el historial, el progreso, los errores y el registro; cancelar |
| `6` | Corpus | Leer, validar y exportar el Markdown |
| `7` | Sistema | Rutas, API, workers y navegador para sitios con JavaScript |

Otras teclas: `Enter` entra en el modo elegido, `Tab` pasa de un campo a otro,
`Esc` vuelve al menú, `?` muestra la ayuda y `q` sale. Las letras y los números
funcionan como atajos cuando no estás escribiendo en un campo; pulsa `Esc` antes.

## Probarla en 5 minutos

1. Abre la app. Pulsa `1` y `Enter`, y escribe `https://docs.astral.sh/uv/`.
2. Pulsa `Tab` dos veces y escribe `5` en **Máx. páginas**.
3. Pulsa `Tab` hasta **Iniciar** y luego `Enter`, o usa el ratón. Al acabar verás
   «Completada · 5/5 páginas».
4. Pulsa `Esc` y `5`: la corrida aparece con su progreso y su registro.
5. Pulsa `Esc` y `6`, elige `docs-astral` y abre una página para leerla.
   **Exportar** la prepara para Notion, Obsidian o AppFlowy.
6. Para probar la cancelación, repite el rastreo sin límite de páginas y pulsa
   **Cancelar**. Lo ya descargado se conserva.
7. Pulsa `Esc` y `q` para salir.

Las páginas quedan en `out/docs-astral/`, dentro de la carpeta que indica
**Sistema**. Puedes borrar esa carpeta al terminar.

## Rastrear un sitio

1. Pulsa `1`, `Enter` y escribe la URL.
2. **Descubrir** (opcional) muestra cuántas páginas hay, sin descargar nada.
3. **Iniciar** descarga. Si acabas de descubrir, no repite la búsqueda.

Puedes cambiar de modo mientras descarga. **Cancelar** conserva lo que ya se
haya guardado. Si sales con tareas en marcha, la app pregunta antes de
detenerlas.

## Pasar una web a un solo .md

1. Pulsa `2`, `Enter` y escribe la URL. Sirve cualquier sitio, no solo
   documentación.
2. Elige **Todo el sitio** o **Solo esta página**.
3. Pulsa **Escanear**. Al acabar, **Leer el archivo** lo abre en Corpus.

El resultado es un único archivo, `out/web/<sitio>.md`, con un índice y todas las
páginas seguidas. No quedan carpetas ni archivos por página. Los enlaces entre
páginas llevan a su sección dentro del archivo; los demás, a la web.

- Con `https://sitio.com/blog` se escanea solo lo que cuelga de `/blog`.
- Las páginas salen del sitemap. Si no hay, se siguen los enlaces. El máximo es
  de 2000 páginas; la app avisa si el sitio tiene más.
- Se respeta `robots.txt`. No entra en páginas que piden iniciar sesión.
- Las páginas que no se pudieron leer se listan al final, con el motivo.
- Repetir el escaneo reemplaza el archivo. Si lo cancelas, se conserva el anterior.
- Si el sitio funciona con JavaScript y casi no sale texto, instala el navegador
  en **Sistema** y repite.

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
