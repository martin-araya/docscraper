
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