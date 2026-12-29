
# Pasos <a id="_top"></a>

Para estilar una lista numerada de tareas para crear guías paso a paso, utiliza el componente `<Steps>`.
*Preview*

1. Crea un nuevo proyecto de Starlight:
[npm](#tab-panel-0-0)[pnpm](#tab-panel-0-1)[Yarn](#tab-panel-0-2)`npm create astro@latest -- --template starlight``pnpm create astro --template starlight``yarn create astro --template starlight`
2. Escribe tu primera página de documentación.

## Importación <a id="importación"></a>

```tsx
import { Steps } from '@astrojs/starlight/components';
```

## Uso <a id="uso"></a>

Usa el componente `<Steps>` para estilar listas numeradas de tareas.
Esto es útil para guías paso a paso más complejas donde cada paso necesita ser claramente resaltado.
Envuelve `<Steps>` alrededor de una lista ordenada de Markdown estándar.
Toda la sintaxis de Markdown estándar es aplicable dentro de `<Steps>`.
<!-- tab: MDX -->

```javascript
import { Steps } from '@astrojs/starlight/components';
<Steps>
1. Importa el componente en tu archivo MDX:
   ``` js   import { Steps } from '@astrojs/starlight/components';   ```
2. Envuelve `<Steps>` alrededor de tus elementos de lista ordenada.
</Steps>
```
<!-- tab: Markdoc -->

```javascript
{% steps %}
1. Importa el componente en tu archivo MDX:
   ``` js   import { Steps } from '@astrojs/starlight/components';   ```
2. Envuelve `<Steps>` alrededor de tus elementos de lista ordenada.
{% /steps %}
```
*Preview*

1. Importa el componente en tu archivo MDX:

```js
import { Steps } from '@astrojs/starlight/components';
```
2. Envuelve `<Steps>` alrededor de tus elementos de lista ordenada.

## Props de `<Steps>` <a id="props-de-steps"></a>

**Implementación:** [`Steps.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Steps.astro)
El componente `<Steps>` no acepta ninguna propiedad.