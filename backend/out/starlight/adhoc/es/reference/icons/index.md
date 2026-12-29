---
title: Referencia de iconos | Starlight
source_url: https://starlight.astro.build/es/reference/icons
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:50.449480Z'
content_hash: 471c01b731b168c9379ed8a90460dc4ea99a52769324ed80715d03eb160b0f51
breadcrumbs: []
parent: null
order: 114
license: null
---

# Referencia de iconos <a id="_top"></a>

Starlight proporciona un conjunto de iconos integrados que puedes mostrar en tu contenido usando el componente `<Icon>`.
## Usar iconos <a id="usar-iconos"></a>

Los iconos se pueden mostrar usando el componente [`<Icon>`](/es/components/icons/).
Estos también se utilizan a menudo en otros componentes, como [tarjetas](/es/components/cards/) o configuraciones como [acciones de hero](/es/reference/frontmatter/#hero).
## Tipo `StarlightIcon` <a id="tipo-starlighticon"></a>

Usa el tipo `StarlightIcon` de TypeScript para hacer referencia a los nombres de [los iconos integrados de Starlight](#todos-los-iconos).
*src/icon.ts*

```ts
import type { StarlightIcon } from '@astrojs/starlight/types';
function getIconLabel(icon: StarlightIcon) {  // …}
```

## Todos los iconos <a id="todos-los-iconos"></a>

Una lista de todos los iconos disponibles se muestra a continuación con sus nombres asociados. Haz clic en un icono para copiar su nombre al portapapeles.