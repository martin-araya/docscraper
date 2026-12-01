# Calidad y duplicados

## Veredictos

| Estado | Significado | ¿Hace fallar el run? |
|---|---|---|
| `OK` | Markdown válido y sin advertencias | No |
| `SUSPICIOUS` | Archivo producido con una advertencia (p. ej. H1 múltiple o cero H1) | No |
| `FAILED` | Error real de calidad | Sí (`validate` sale 1) |
| `DUPLICATE` | Alias de una página con cuerpo Markdown idéntico; no genera `.md` | No |
| `SKIPPED` | 304, página ya convertida u omisión equivalente | No |

`SUSPICIOUS` es una advertencia: se cuenta en `Sospechosos`, nunca en
`Fallidos`. Solo `FAILED` hace fallar `validate`/`run`.

## Validadores

- `MinLengthValidator`: cuerpo demasiado corto.
- `TextHtmlRatioValidator`: demasiado HTML crudo en el Markdown.
- `SingleH1Validator`: exactamente un H1.
- `NoUiLeftoversValidator`: restos de navegación/UI.
- `CommonMarkValidator`: el Markdown parsea.

Todos ignoran los bloques cercados de código (backticks o tildes) antes de
contar. Un `# comentario` dentro de un bloque `bash`/`http` **no** es un H1.
`host-to-host` conserva dos H1 reales en origen, así que sigue siendo
`SUSPICIOUS`: es un true positive, no un defecto del contador.

## Duplicados

La deduplicación compara el **Markdown final sin frontmatter**, normalizando
`\r\n` y espacios, con SHA-256. La canónica es la primera página por
`(order, id)` en `run-links`, y la primera del plan en `crawl-links`.

- `run-links`: al terminar los workers se elimina el `.md` del alias, se marca
  `PageStatus.DUPLICATE`, se borra su fila de calidad y se registra
  `Duplicado: contenido idéntico a <canónica>` en `log.txt`.
  Con `--no-wait` el dedupe no se ejecuta porque los workers siguen vivos.
- `crawl-links`: se elimina el archivo duplicado y se cuenta en
  `summary.json → duplicate_count`.
- Los cuerpos vacíos no se consideran duplicados: son conversiones a revisar.
- Usa `--no-dedupe` para conservar todos los archivos.

En un corpus viejo con dos `.md` idénticos, `validate` reporta
`duplicates: N` sin borrar nada; vuelve a ejecutar el run para aplicar la
deduplicación.

## Salida de `validate`

```bash
docscraper validate transbank --version adhoc --db out/transbank/.data/docscraper.sqlite
```

```json
{
  "tech": "transbank",
  "version": "adhoc",
  "total": 9,
  "ok": 8,
  "suspicious": 1,
  "failed": 0,
  "duplicates": 1,
  "skipped_no_markdown": 0
}
```

- `total` cuenta archivos validados; los aliases sin `.md` no entran.
- `duplicates` cuenta aliases marcados o cuerpos idénticos.
- Sin `--version`, el comando falla con `--version is required` y
  `available_versions`.
