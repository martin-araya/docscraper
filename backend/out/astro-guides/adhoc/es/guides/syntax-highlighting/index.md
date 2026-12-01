---
title: Resaltado de Sintaxis | Docs
source_url: https://docs.astro.build/es/guides/syntax-highlighting
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:34.840975Z'
content_hash: 90bb86e10b92deedaa88f64dce7934aa6d36156154593ac4f9937d90f1abb050
breadcrumbs: []
parent: null
order: 157
license: null
source_type: file
extracted_at: '2026-11-30T21:39:34.840975+00:00'
---

# Resaltado de Sintaxis <a id="_top"></a>

Astro incluye soporte integrado para [Shiki](https://shiki.style/) y [Prism](https://prismjs.com/). Esto proporciona resaltado de sintaxis para:
- las [secciones de código (\`\`\`)](#bloques-de-c%C3%B3digo-en-markdown) utilizadas en archivos Markdown o MDX.
- contenido dentro del [componente integrado `` <Code /> ``](#code-) (impulsado por Shiki) en archivos `.astro`.
- contenido dentro del [componente `` <Prism /> ``](#prism-) (impulsado por Prism) en archivos `.astro`.

Agrega [integraciones de la comunidad como Expressive Code](https://astro.build/integrations/?search=syntax+highlight) para obtener aún más opciones de marcado y anotación en tus bloques de código.
## Bloques de código en Markdown <a id="bloques-de-código-en-markdown"></a>
[Sección titulada «Bloques de código en Markdown»](#bloques-de-código-en-markdown)

Un bloque de código en Markdown se indica con tres acentos graves \`\`\` al inicio y al final. Puedes indicar el lenguaje de programación después de los acentos graves de apertura para definir cómo se coloreará y estilizará tu código, facilitando su lectura.
```markdown
``` js// Código JavaScript con resaltado de sintaxis.var fun = function lang(l) {  dateformat.i18n = require('./lang/' + l);  return true;};```
```

Los bloques de código en Markdown de Astro están estilizados por defecto con Shiki, preconfigurados con el tema `github-dark`. La salida compilada estará limitada a estilos en línea, sin clases CSS adicionales, hojas de estilo o JavaScript en el lado del cliente.
Puedes [agregar una hoja de estilos de Prism y cambiar al resaltado de Prism](#agregar-una-hoja-de-estilos-de-prism), o desactivar por completo el resaltado de sintaxis de Astro mediante la opción de configuración [`markdown.syntaxHighlight` (EN)](/es/reference/configuration-reference/#markdownsyntaxhighlight).
Consulta la referencia completa de [`markdown.shikiConfig` (EN)](/es/reference/configuration-reference/#markdownshikiconfig) para ver todas las opciones de resaltado de sintaxis disponibles al usar Shiki.
### Configuración de un tema predeterminado en Shiki <a id="configuración-de-un-tema-predeterminado-en-shiki"></a>
[Sección titulada «Configuración de un tema predeterminado en Shiki»](#configuración-de-un-tema-predeterminado-en-shiki)

Puedes configurar cualquier [tema incorporado de Shiki](https://shiki.style/themes) para los bloques de código en Markdown en tu configuración de Astro:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';
export default defineConfig({  markdown: {    shikiConfig: {      theme: 'dracula',    },  },});
```
Consulta la referencia completa de [configuración de Shiki (EN)](/es/reference/configuration-reference/#markdownshikiconfig) para ver todas las opciones disponibles para los bloques de código en Markdown.

### Configuración de temas para modo claro y oscuro <a id="configuración-de-temas-para-modo-claro-y-oscuro"></a>
[Sección titulada «Configuración de temas para modo claro y oscuro»](#configuración-de-temas-para-modo-claro-y-oscuro)

Puedes especificar dos temas de Shiki, uno para el modo claro y otro para el modo oscuro, en tu configuración de Astro:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';
export default defineConfig({  markdown: {    shikiConfig: {      themes: {        light: 'github-light',        dark: 'github-dark',      },    },  },});
```

Luego, [agrega las variables CSS de modo oscuro de Shiki mediante una media query o clases](https://shiki.style/guide/dual-themes#query-based-dark-mode) para aplicarlas por defecto a todos tus bloques de código en Markdown. Reemplaza la clase `.shiki` en los ejemplos de la documentación de Shiki por `.astro-code`:
*src/styles/global.css*

```css
@media (prefers-color-scheme: dark) {  .shiki,  .shiki span {  .astro-code,  .astro-code span {    color: var(--shiki-dark) !important;    background-color: var(--shiki-dark-bg) !important;    /* Opcional, si también quieres estilos de fuente */    font-style: var(--shiki-dark-font-style) !important;    font-weight: var(--shiki-dark-font-weight) !important;    text-decoration: var(--shiki-dark-text-decoration) !important;  }}
```
Consulta la referencia completa de [configuración de Shiki (EN)](/es/reference/configuration-reference/#markdownshikiconfig) para ver todas las opciones disponibles para los bloques de código en Markdown.

### Agregar tu propio tema de Shiki <a id="agregar-tu-propio-tema-de-shiki"></a>
[Sección titulada «Agregar tu propio tema de Shiki»](#agregar-tu-propio-tema-de-shiki)

En lugar de usar uno de los temas predefinidos de Shiki, puedes importar un tema personalizado de Shiki desde un archivo local.
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import customTheme from './my-shiki-theme.json';
export default defineConfig({  markdown: {    shikiConfig: {      theme: customTheme,    },  },});
```

### Personalización de temas en Shiki <a id="personalización-de-temas-en-shiki"></a>
[Sección titulada «Personalización de temas en Shiki»](#personalización-de-temas-en-shiki)

Puedes seguir la [documentación de temas de Shiki](https://shiki.style/themes) para más opciones de personalización, como alternar entre [modo claro y oscuro](https://shiki.style/guide/dual-themes) o aplicar estilos mediante [variables CSS](https://shiki.style/guide/theme-colors#css-variables-theme).
Tendrás que adaptar los ejemplos de la documentación de Shiki a tu proyecto Astro realizando las siguientes sustituciones:
- El estilo de los bloques de código se aplica mediante la clase `.astro-code` en lugar de `.shiki`.
- Al usar el tema `css-variables`, las propiedades personalizadas llevan el prefijo `--astro-code-` en lugar de `--shiki-`.

## Componentes para bloques de código <a id="componentes-para-bloques-de-código"></a>
[Sección titulada «Componentes para bloques de código»](#componentes-para-bloques-de-código)

Hay dos componentes de Astro disponibles para archivos `.astro` y `.mdx` que permiten renderizar bloques de código: [`` <Code /> ``](#code-) y [`` <Prism /> ``](#prism-).
Puedes consultar las `Props` de estos componentes utilizando la utilidad de [tipo `ComponentProps`](/es/guides/typescript/#tipo-componentprops).
### `` <Code /> `` <a id="code-"></a>
[Sección titulada «\<Code /\>»](#code-)

Este componente utiliza internamente Shiki. Es compatible con todos los temas y lenguajes populares de Shiki, además de varias opciones adicionales, como temas personalizados, lenguajes, [transformadores](#transformers), y colores predeterminados.
Estos valores se pasan al componente `` <Code /> `` mediante los atributos `theme`, `lang`,  [`embeddedLangs`](#embeddedlangs), [`transformers`](#transformers), y `defaultColor` respectivamente como props. El componente `` <Code /> `` no heredará la configuración de `shikiConfig` aplicada a los bloques de código en Markdown.
```text
---import { Code } from 'astro:components';---<!-- Resaltar la sintaxis de un código en JavaScript. --><Code code={`const foo = 'bar';`} lang="js" /><!-- Opcional: Personalizar tu tema. --><Code code={`const foo = 'bar';`} lang="js" theme="dark-plus" /><!-- Opcional: Habilitar el ajuste de línea. --><Code code={`const foo = 'bar';`} lang="js" wrap /><!-- Opcional: Renderizar el código en línea. --><p>  <Code code={`const foo = 'bar';`} lang="js" inline />  será renderizado en línea.</p><!-- Opcional: defaultColor --><Code code={`const foo = 'bar';`} lang="js" defaultColor={false} />
```

#### `embeddedLangs` <a id="embeddedlangs"></a>
[Sección titulada «embeddedLangs»](#embeddedlangs)

**Tipo:** `` string[] | undefined ``

	**Agregado en:**
	`astro@6.0.0`
	
	

Cualquier idioma adicional que se deba incluir para el resaltado de sintaxis con Shiki.
Un valor `lang` puede incluir soporte para resaltar algunos lenguajes adicionales de forma predeterminada (p. ej., `lang="svelte"` también proporcionará resaltado para `ts`).
Usa `embeddedLangs` para incluir compatibilidad con combinaciones de idiomas adicionales que no sean estándar (p. ej., compatibilidad con `jsx` cuando `lang="vue"`).
*src/pages/index.astro*

```text
---import { Code } from 'astro:components';
const code = `<script setup lang="tsx">const Text = ({ text }: { text: string }) => <div>{text}</div>;</script>
<template>  <Text text="Hello world" /></template>`---<Code  lang="vue"  embeddedLangs={["tsx"]}  code={code}/>
```

#### `transformers` <a id="transformers"></a>
[Sección titulada «transformers»](#transformers)

**Tipo:** `` ShikiTransformer[] | undefined ``

	**Agregado en:**
	`astro@4.11.0`
	
	

Una lista de [transformadores Shiki](https://shiki.style/packages/transformers#shikijs-transformers) que se aplicarán a tu `code`. Desde Astro v4.14.0, también puedes proporcionar una cadena de texto para el [atributo `meta` de Shiki](https://shiki.style/guide/transformers#meta) con el fin de pasar opciones a los transformadores.
Ten en cuenta que `transformers` solo aplica clases, por lo que debes proporcionar tus propias reglas CSS para dar estilo a los elementos de tu bloque de código.
*src/pages/index.astro*

```text
---import { transformerNotationFocus, transformerMetaHighlight } from '@shikijs/transformers';import { Code } from 'astro:components';const code = `const foo = 'hello'const bar = ' world'console.log(foo + bar) // [!code focus]`---<Code  code={code}  lang="js"  transformers={[transformerMetaHighlight()]}  meta="{1,3}"/>
<style is:global>  pre.has-focused .line:not(.focused) {    filter: blur(1px);  }</style>
```

### `` <Prism /> `` <a id="prism-"></a>
[Sección titulada «\<Prism /\>»](#prism-)

Este componente proporciona resaltado de sintaxis específico para cada lenguaje en los bloques de código aplicando las clases CSS de Prism. Ten en cuenta que debes [proporcionar una hoja de estilos CSS de Prism](#agregar-una-hoja-de-estilos-de-prism) (o usar una propia) para dar estilo a las clases.
Para utilizar el componente de resaltado de `Prism`, debes instalar el paquete `@astrojs/prism`:
- 
							[
								
								npm
							](#tab-panel-0-0)
						
- 
							[
								
								pnpm
							](#tab-panel-0-1)
						
- 
							[
								
								Yarn
							](#tab-panel-0-2)
						

*Ventana de terminal*

```shell
npm install @astrojs/prism
```

*Ventana de terminal*

```shell
pnpm add @astrojs/prism
```

*Ventana de terminal*

```shell
yarn add @astrojs/prism
```

Luego, puedes importar y utilizar el componente `` <Prism /> `` como cualquier otro componente de Astro, pasando un lenguaje y el código a renderizar.
```text
---import { Prism } from '@astrojs/prism';---<Prism lang="js" code={`const foo = 'bar';`} />
```

Además de la [lista de lenguajes compatibles con Prism](https://prismjs.com/#supported-languages), también puedes usar `lang="astro"` para mostrar bloques de código de Astro.
## Agregar una hoja de estilos de Prism <a id="agregar-una-hoja-de-estilos-de-prism"></a>
[Sección titulada «Agregar una hoja de estilos de Prism»](#agregar-una-hoja-de-estilos-de-prism)

Si decides usar Prism (ya sea configurando `` markdown.syntaxHighlight: 'prism' `` o con el componente `` <Prism /> ``), Astro aplicará las clases CSS de Prism en lugar de las de Shiki a tu código. Para que el resaltado de sintaxis funcione, necesitarás proporcionar tu propia de estilos de CSS.
1. Elige un tema predefinido desde la lista de [temas de Prism](https://github.com/PrismJS/prism-themes).
2. Agrega la hoja de estilos elegida [en el directorio `public/` de tu proyecto](/es/basics/project-structure/#public).
3. Carga la hoja de estilos en el `<head>` de tu página dentro de un [componente de layout](/es/basics/layouts/) usando una etiqueta `<link>`. (Consulta la [documentación de Prism](https://prismjs.com/#basic-usage).)

También puedes consultar la [lista de lenguajes compatibles con Prism](https://prismjs.com/#supported-languages) para más opciones y detalles de uso.
Learn
[
		
		Contribuir
	](/es/contribute/)
[
		
			
		
		Comunidad
	](https://astro.build/chat)
[
		
		Patrocinador
	](https://opencollective.com/astrodotbuild)