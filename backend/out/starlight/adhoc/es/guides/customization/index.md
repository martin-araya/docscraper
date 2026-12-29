---
title: Personalizando Starlight | Starlight
source_url: https://starlight.astro.build/es/guides/customization
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:12.846346Z'
content_hash: 3ce41b3dd21d2a232f924559415bac75dc3b6cc7c67ef3690c4aa373c3c7df56
breadcrumbs: []
parent: null
order: 103
license: null
---

# Personalizando Starlight <a id="_top"></a>

Starlight proporciona estilos y características predeterminadas sensatas, por lo que puedes comenzar rápidamente sin necesidad de configuración. Cuando desees comenzar a personalizar la apariencia de tu sitio de Starlight, esta guía te proporciona toda la información necesaria.
## Añade tu logo <a id="añade-tu-logo"></a>

Agregando un logo personalizado al encabezado del sitio es una forma rápida de agregar tu marca personalizada a un sitio de Starlight.
1. Agrega el archivo de imagen de tu logo al directorio `src/assets/`:
src/
assets/
**mi-logo.svg**content/…astro.config.mjs
2. Agrega la ruta de tu logotipo como opción [`logo.src`](/es/reference/configuration/#logo) de Starlight en el archivo `astro.config.mjs`:

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Docs Con Mi Logo',      logo: {        src: './src/assets/my-logo.svg',      },    }),  ],});
```

De forma predeterminada, el logo se mostrará junto al título de tu sitio.
Si tu imagen de logo ya incluye el título del sitio, puedes ocultar visualmente el texto del título estableciendo la opción `replacesTitle`.
El texto del título seguirá estando disponible para lectores de pantalla para garantizar la accesibilidad del encabezado.
```js
starlight({  title: 'Docs Con Mi Logo',  logo: {    src: './src/assets/mi-logo.svg',    replacesTitle: true,  },}),
```

### Variantes de logo claro y oscuro <a id="variantes-de-logo-claro-y-oscuro"></a>

Puedes mostrar diferentes versiones de tu logo en modos claro y oscuro.
1. Agrega un archivo de imagen para cada variante en el directorio `src/assets/`:
src/
assets/
**logo-claro.svg****logo-oscuro.svg**content/…astro.config.mjs
2. Agrega la ruta de tus variantes de logo como opciones `light` y `dark` en lugar de `src` en el archivo `astro.config.mjs`:

```js
starlight({  title: 'Docs Con Mi Logo',  logo: {    light: './src/assets/light-logo.svg',    dark: './src/assets/dark-logo.svg',  },}),
```

## Habilitar el mapa del sitio <a id="habilitar-el-mapa-del-sitio"></a>

Starlight tiene soporte incorporado para generar un mapa del sitio. Habilita la generación del mapa del sitio estableciendo tu URL como `site` en `astro.config.mjs`:
*astro.config.mjs*

```js
export default defineConfig({  site: 'https://stargazers.club',  integrations: [starlight({ title: 'Sitio con mapa del sitio' })],});
```

Aprende cómo [agregar un enlace del mapa del sitio a `robots.txt`](https://docs.astro.build/es/guides/integrations-guide/sitemap/#enlace-de-sitemap-en-robotstxt) en la documentación de Astro.
## Diseño de página <a id="diseño-de-página"></a>

De forma predeterminada, las páginas de Starlight utilizan un diseño con una barra lateral de navegación global y una tabla de contenidos que muestra los encabezados de la página actual.
Puedes aplicar un diseño de página más amplio sin barras laterales estableciendo [`template: splash`](/es/reference/frontmatter/#template) en el frontmatter de una página. Esto funciona especialmente bien para páginas de inicio y puedes verlo en acción en la [página de inicio de este sitio](/es/).
*src/content/docs/index.md*

```md
---title: Mi página Landingtemplate: splash---
```

## Tabla de contenidos <a id="tabla-de-contenidos"></a>

Starlight muestra una tabla de contenidos en cada página para facilitar que los lectores naveguen hasta el encabezado que están buscando. Puedes personalizar — e incluso desactivar — la tabla de contenidos de forma global en la integración de Starlight o de forma individual en el frontmatter de cada página.
De forma predeterminada, los encabezados `<h2>` y `<h3>` se incluyen en la tabla de contenidos. Puedes cambiar qué niveles de encabezados se incluyen en toda la página utilizando las opciones `minHeadingLevel` y `maxHeadingLevel` en tu configuración [global de `tableOfContents`](/es/reference/configuration/#tableofcontents). Puedes anular estas configuraciones predeterminadas en una página individual agregando las propiedades correspondientes de [`tableOfContents` en el frontmatter](/es/reference/frontmatter/#tableofcontents):
<!-- tab: Frontmatter -->

```md
---title: Página con solo encabezados H2 en la tabla de contenidostableOfContents:  minHeadingLevel: 2  maxHeadingLevel: 2---
```
<!-- tab: Configuración global -->

```js
defineConfig({  integrations: [    starlight({      title: 'Docs con una configuración personalizada de tabla de contenidos',      tableOfContents: { minHeadingLevel: 2, maxHeadingLevel: 2 },    }),  ],});
```

Desactiva completamente la tabla de contenidos estableciendo la opción `tableOfContents` en `false`:
<!-- tab: Frontmatter -->

```md
---title: Página sin tabla de contenidostableOfContents: false---
```
<!-- tab: Configuración global -->

```js
defineConfig({  integrations: [    starlight({      title: 'Docs con la tabla de contenidos desactivada globalmente',      tableOfContents: false,    }),  ],});
```

## Enlaces sociales <a id="enlaces-sociales"></a>

Starlight cuenta con soporte incorporado para agregar enlaces a tus cuentas de redes sociales en el encabezado del sitio mediante la opción [`social`](/es/reference/configuration/#social) en la integración de Starlight.
Puedes encontrar una lista completa de todos los iconos de enlaces compatibles en la [Referencia de Configuración](/es/reference/configuration/#social).
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Docs Con Mis Enlaces Sociales',      social: {        discord: 'https://astro.build/chat',        github: 'https://github.com/withastro/starlight',      },    }),  ],});
```

## Enlaces de edición <a id="enlaces-de-edición"></a>

Starlight puede mostrar un enlace ”Editar página” en el pie de cada página. Esto facilita que los lectores encuentren el archivo que deben editar para mejorar tus documentos. Para proyectos de código abierto en particular, esto puede ayudar a fomentar las contribuciones de tu comunidad.
Para habilitar los enlaces de edición, establece  en la URL utilizada para editar tu repositorio en la configuración de integración de Starlight.
El valor de `editLink.baseUrl` se añadirá al inicio de la ruta de la página actual para formar el enlace de edición completo.
Algunos patrones comunes incluyen:
- GitHub: `https://github.com/USER_NAME/REPO_NAME/edit/BRANCH_NAME/`
- GitLab: `https://gitlab.com/USER_NAME/REPO_NAME/-/edit/BRANCH_NAME/`

Si tu proyecto de Starlight no se encuentra en la raíz de tu repositorio, incluye la ruta al proyecto al final de la URL base.
Este ejemplo muestra el enlace de edición configurado para la documentación de Starlight, que se encuentra en el subdirectorio `docs/` en la rama `main` del repositorio `withastro/starlight` en GitHub:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Docs Con Enlaces De Edición',      editLink: {        baseUrl: 'https://github.com/withastro/starlight/edit/main/docs/',      },    }),  ],});
```

## Páginas 404 personalizadas <a id="páginas-404-personalizadas"></a>

Los sitios de Starlight muestran de forma predeterminada una página de error 404 simple. Puedes personalizarla agregando un archivo `404.md` (o `404.mdx`) a tu directorio `src/content/docs/`.
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - **404.md**
      - index.md
- astro.config.mjs

Puedes utilizar todas las técnicas de diseño y personalización de páginas de Starlight en tu página de error 404. Por ejemplo, la página de error 404 predeterminada utiliza la [plantilla `splash`](#dise%C3%B1o-de-p%C3%A1gina) y el componente [`hero`](/es/reference/frontmatter/#hero) en el frontmatter:
*src/content/docs/404.md*

```md
---title: '404'template: splasheditUrl: falsehero:  title: '404'  tagline: Página no encontrada. Verifica la URL o intenta usar la barra de búsqueda.---
```

### Desactivar la página 404 predeterminada <a id="desactivar-la-página-404-predeterminada"></a>

Si tu proyecto requiere un diseño 404 completamente personalizado, puedes crear una ruta `src/pages/404.astro` y establecer la opción de configuración [`disable404Route`](/es/reference/configuration/#disable404route) para desactivar la ruta predeterminada de Starlight:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Docs With Custom 404',      disable404Route: true,    }),  ],});
```

## Fuentes personalizadas <a id="fuentes-personalizadas"></a>

De forma predeterminada, Starlight utiliza fuentes sans-serif disponibles en el dispositivo local del usuario para todo el texto.
Esto asegura que la documentación se cargue rápidamente en una fuente que sea familiar para cada usuario, sin necesidad de utilizar ancho de banda adicional para descargar archivos de fuentes grandes.
Si necesitas agregar una fuente personalizada a tu sitio de Starlight, puedes configurar las fuentes para utilizarlas en archivos CSS personalizados o mediante cualquier otra [técnica de estilo de Astro](https://docs.astro.build/es/guides/styling/).
### Configurar fuentes <a id="configurar-fuentes"></a>

Si ya tienes archivos de fuentes, sigue la [guía de configuración local](#configurar-archivos-de-fuentes-locales).
Para utilizar Google Fonts, sigue la [guía de configuración de Fontsource](#configurar-una-fuente-de-fontsource).
#### Configurar archivos de fuentes locales. <a id="configurar-archivos-de-fuentes-locales"></a>

1. Agrega tus archivos de fuente a un directorio `src/fonts/` y crea un archivo `font-face.css` vacío.
src/
content/…fonts/
**FuentePersonalizada.woff2****font-face.css**astro.config.mjs
2. Agrega una declaración [`@font-face`](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face) para cada una de tus fuentes en `src/fonts/font-face.css`.
Utiliza una ruta relativa al archivo de fuente dentro de la función `url()`.

*src/fonts/font-face.css*

```css
@font-face {  font-family: 'Fuente Personalizada';  /* Utiliza una ruta relativa al archivo de fuente local dentro de la función `url()`. */  src: url('./FuentePersonalizada.woff2') format('woff2');  font-weight: normal;  font-style: normal;  font-display: swap;}
```
3. Agrega la ruta al archivo `font-face.css` al arreglo `customCss` de Starlight en `astro.config.mjs`.

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Docs Con Un Tipo De Letra Personalizado',      customCss: [        // Ruta relativa a tu archivo CSS @font-face.        './src/fonts/font-face.css',      ],    }),  ],});
```

#### Configurar una fuente de Fontsource <a id="configurar-una-fuente-de-fontsource"></a>

El proyecto [Fontsource](https://fontsource.org/) simplifica el uso de fuentes de Google Fonts y otras fuentes de código abierto.
Proporciona módulos npm que puedes instalar para las fuentes que deseas utilizar e incluye archivos CSS listos para usar que puedes agregar a tu proyecto.
1. Encuentra la fuente que deseas utilizar en el catálogo de [Fontsource](https://fontsource.org/).
En este ejemplo, se utilizará [IBM Plex Serif](https://fontsource.org/fonts/ibm-plex-serif).
2. Instala el paquete para la fuente que has elegido.
Puedes encontrar el nombre del paquete haciendo clic en “Install” en la página de la fuente de Fontsource.
[npm](#tab-panel-2-0)[pnpm](#tab-panel-2-1)[Yarn](#tab-panel-2-2)`npm install @fontsource/ibm-plex-serif``pnpm add @fontsource/ibm-plex-serif``yarn add @fontsource/ibm-plex-serif`
3. Agrega los archivos CSS de Fontsource al arreglo `customCss` de Starlight en `astro.config.mjs`.

Fontsource incluye varios archivos CSS para cada fuente. Consulta la [documentación de Fontsource](https://fontsource.org/docs/getting-started/install#4-weights-and-styles) sobre cómo incluir diferentes pesos y estilos para comprender cuál debes usar.

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Docs Con Un Tipo De Letra Personalizado',      customCss: [        // Archivos de Fontsource para pesos de fuente regular y semi-negrita.        '@fontsource/ibm-plex-serif/400.css',        '@fontsource/ibm-plex-serif/600.css',      ],    }),  ],});
```

### Usar fuentes <a id="usar-fuentes"></a>

Para aplicar la fuente que configuraste a tu sitio, utiliza el nombre de la fuente elegida en un [archivo CSS personalizado](/es/guides/css-and-tailwind/#custom-css-styles).
Por ejemplo, para anular la fuente predeterminada de Starlight en todas partes, establece la propiedad personalizada `--sl-font`:
*src/styles/custom.css*

```css
:root {  --sl-font: 'IBM Plex Serif', serif;}
```

También puedes escribir CSS más específico si deseas aplicar tu fuente de manera más selectiva.
Por ejemplo, para establecer una fuente solo en el contenido principal, pero no en las barras laterales:
*src/styles/custom.css*

```css
main {  font-family: 'IBM Plex Serif', serif;}
```

Sigue las [instrucciones de CSS personalizado](/es/guides/css-and-tailwind/#custom-css-styles) para agregar tus estilos a tu sitio.