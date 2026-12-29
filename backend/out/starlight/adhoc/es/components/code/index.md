---
title: Código | Starlight
source_url: https://starlight.astro.build/es/components/code
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:14.415776Z'
content_hash: 8ce2e55c762f24f4eb8a7291fb5e4eeea3291e03da634b8f1b34fefa542f7553
breadcrumbs: []
parent: null
order: 91
license: null
---

# Código <a id="_top"></a>

El componente `<Code>` muestra código con resaltado de sintaxis.
Es útil cuando no es posible usar un [bloque de código de Markdown](/es/guides/authoring-content/#bloques-de-c%C3%B3digo), por ejemplo, para mostrar datos provenientes de fuentes externas como archivos, bases de datos o APIs.
*Preview*

*example.md*

```md
## Bienvenido
¡Hola desde **el espacio**!
```

## Importación <a id="importación"></a>

```tsx
import { Code } from '@astrojs/starlight/components';
```

## Uso <a id="uso"></a>

Usa el componente `<Code>` para renderizar código con resaltado de sintaxis, por ejemplo, al mostrar código obtenido de fuentes externas.
Ver la [documentación de Expressive Code “Componente de código”](https://expressive-code.com/key-features/code-component/) para obtener detalles completos sobre cómo usar el componente `<Code>` y la lista de props disponibles.
<!-- tab: MDX -->

```javascript
import { Code } from '@astrojs/starlight/components';
export const exampleCode = `console.log('¡Esto podría provenir de un archivo o CMS!');`;export const fileName = 'example.js';export const highlights = ['archivo', 'CMS'];
<Code code={exampleCode} lang="js" title={fileName} mark={highlights} />
```
<!-- tab: Markdoc -->

```javascript
{% code   code="console.log('¡Esto podría provenir de un archivo o CMS!');"   lang="js"   title="example.js"   meta="'archivo' 'CMS'" /%}
```
*Preview*

*example.js*

```js
console.log('¡Esto podría provenir de un archivo o CMS!');
```

### Mostrar código importado <a id="mostrar-código-importado"></a>

En los archivos MDX y componentes de Astro, usa [el sufijo de importación `?raw` de Vite](https://es.vite.dev/guide/assets#importar-recursos-como-cadenas-de-texto) para importar cualquier archivo de código como un string.
Puedes pasar este string importado al componente `<Code>` para incluirlo en tu página.
*src/content/docs/example.mdx*

```javascript
import { Code } from '@astrojs/starlight/components';import importedCode from '/tsconfig.json?raw';
<Code code={importedCode} lang="json" title="tsconfig.json" />
```
*Preview*

*tsconfig.json*

```json
{  "extends": "astro/tsconfigs/strict",  "include": [".astro/types.d.ts", "**/*"],  "exclude": ["dist"]}
```

## Props de `<Code>` <a id="props-de-code"></a>

**Implementación:** [`Code.astro`](https://github.com/expressive-code/expressive-code/blob/main/packages/astro-expressive-code/components/Code.astro)
El componente `<Code>` acepta todas las propiedades documentadas en la [documentación de Expressive Code “Componente de código”](https://expressive-code.com/key-features/code-component/#available-props).