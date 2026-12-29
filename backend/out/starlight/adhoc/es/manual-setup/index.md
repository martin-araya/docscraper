---
title: Configuración Manual | Starlight
source_url: https://starlight.astro.build/es/manual-setup
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:30.894101Z'
content_hash: 9d3d44bbae88c6fd6948f06fd28c3eb59edc7cfb69944e24cda4926d0e1bed24
breadcrumbs: []
parent: null
order: 111
license: null
---

# Configuración Manual <a id="_top"></a>

La manera más rápida de crear un nuevo sitio Starlight es usando `create astro` como se muestra en la [Guía de Inicio Rápido](/es/getting-started/#crea-un-nuevo-proyecto).
Si quieres agregar Starlight a un proyecto de Astro existente, esta guía te explicará como hacerlo.
## Configuración de Starlight <a id="configuración-de-starlight"></a>

Para seguir esta guía, necesitarás un [proyecto de Astro existente](https://docs.astro.build/es/install-and-setup/).
### Agregando la integración de Starlight <a id="agregando-la-integración-de-starlight"></a>

Starlight es una [integración de Astro](https://docs.astro.build/es/guides/integrations-guide/). Agregala a tu sitio ejecutando el comando `astro add` en el directorio raíz de tu proyecto:
<!-- tab: npm -->

```sh
npx astro add starlight
```
<!-- tab: pnpm -->

```sh
pnpm astro add starlight
```
<!-- tab: Yarn -->

```sh
yarn astro add starlight
```

Esto instalará las dependencias necesarias y agregará Starlight al array `integrations` en el archivo de configuración de Astro.
### Configurando la integración <a id="configurando-la-integración"></a>

La integración de Starlight está configurada en tu archivo `astro.config.mjs`.
Agrega un `title` para comenzar:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Mi encantador sitio de documentos',    }),  ],});
```

Encuentra todas las opciones disponibles en la [referencia de configuración de Starlight](/es/reference/configuration/).
### Configura las colecciones de contenido <a id="configura-las-colecciones-de-contenido"></a>

Starlight está construido sobre las [colecciones de contenido](https://docs.astro.build/es/guides/content-collections/) de Astro, las cuales están configuradas en el archivo `src/content.config.ts`.
Crea o actualiza el archivo de configuración de contenido, agregando una colección `docs` que usa el [`docsLoader`](/es/reference/configuration/#docsloader) y [`docsSchema`](/es/reference/configuration/#docsschema) de Starlight:
*src/content.config.ts*

```js
import { defineCollection } from 'astro:content';import { docsLoader } from '@astrojs/starlight/loaders';import { docsSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),};
```

Starlight también es compatible con la opción [`legacy.collectionsBackwardsCompat`](https://docs.astro.build/es/reference/legacy-flags/#collectionsbackwardscompat), que conserva algunas características heredadas de la v4 de las colecciones de contenido.
Esto puede ser útil si ya tienes un proyecto Astro y, por el momento, no puedes realizar cambios en las colecciones para migrar a la API de la capa de contenido introducida en la v5.0.
### Agrega contenido <a id="agrega-contenido"></a>

¡Starlight está configurado y es hora de agregar contenido!
Crea un directorio `src/content/docs/` y comienza agregando un archivo `index.md`.
Esta será la página de inicio de tu nuevo sitio:
*src/content/docs/index.md*

```md
---title: Mis Documentosdescription: Aprende más sobre mi proyecto en este sitio de documentación construido con Starlight.---
¡Bienvenido a mi proyecto!
```

Starlight usa el enrutamiento basado en archivos, lo que significa que cada archivo Markdown, MDX o Markdoc en `src/content/docs/` se convertirá en una página en tu sitio. Los metadatos de la parte frontal (los campos `title` y `description` en el ejemplo anterior) pueden cambiar la forma en que se muestra cada página.
Revisa todas las opciones disponibles en la [referencia de metadatos de la parte frontal](/es/reference/frontmatter/).
## Consejos para sitios existentes <a id="consejos-para-sitios-existentes"></a>

Si tienes un proyecto de Astro existente, puedes usar Starlight para agregar rápidamente una sección de documentación a tu sitio.
### Usa Starlight en una subruta <a id="usa-starlight-en-una-subruta"></a>

Para agregar todas las páginas de Starlight en una subruta, coloca todo tu contenido de documentación dentro de un subdirectorio de `src/content/docs/`.
Por ejemplo, si las páginas de Starlight deben comenzar con `/guides/`, agrega tu contenido en el directorio `src/content/docs/guides/`:
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - 

> ****guides/****

        - guide.md
        - index.md
  - 

> **pages/**

    - …
- astro.config.mjs

En el futuro, planeamos soportar mejor este caso de uso para evitar la necesidad de un directorio anidado extra en `src/content/docs/`.
### Usa Starlight con SSR <a id="usa-starlight-con-ssr"></a>

Para habilitar el SSR, sigue la guía [“Adaptadores de Renderizado bajo Demanda”](https://docs.astro.build/es/guides/on-demand-rendering/) en la documentación de Astro para agregar un adaptador de servidor a tu proyecto Starlight.
Las páginas de documentación generadas por Starlight se pre-renderizan de forma predeterminada independientemente del modo de salida de tu proyecto. Para excluir tus páginas de Starlight de la pre-renderización, establece la [opción de configuración `prerender`](/es/reference/configuration/#prerender) en `false`.