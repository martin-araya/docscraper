---
title: Referencia de Frontmatter | Starlight
source_url: https://starlight.astro.build/es/reference/frontmatter
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:45.276372Z'
content_hash: 5ad2dde32eef4219953f63e3571bc46902be3c3aaaa463fe9b3ee25c5032897c
breadcrumbs: []
parent: null
order: 113
license: null
---

# Referencia de Frontmatter <a id="_top"></a>

Puedes personalizar individualmente las páginas Markdown y MDX en Starlight estableciendo valores en su frontmatter. Por ejemplo, una página regular podría establecer los campos `title` y `description`:
*src/content/docs/example.md*

```md
---title: Acerca de este proyectodescription: Aprende más sobre el proyecto en el que estoy trabajando.---
¡Bienvenido a la página Acerca de!
```

## Campos de frontmatter <a id="campos-de-frontmatter"></a>

### `title` (requerido) <a id="title-requerido"></a>

**tipo:** `string`
Debes proporcionar un título para cada página. Este se mostrará en la parte superior de la página, en las pestañas del navegador y en los metadatos de la página.
### `description` <a id="description"></a>

**tipo:** `string`
La descripción de la página es usada para los metadatos de la página y será recogida por los motores de búsqueda y en las vistas previas de las redes sociales.
### `slug` <a id="slug"></a>

**tipo**: `string`
Sobreescribe el slug de la página. Consulta [“Definiendo IDs personalizados”](https://docs.astro.build/es/guides/content-collections/#definiendo-ids-personalizados) en la documentación de Astro para más detalles.
### `editUrl` <a id="editurl"></a>

**tipo:** `string | boolean`
Reemplaza la . Establece a `false` para deshabilitar el enlace “Editar página” para una página específica o proporciona una URL alternativa donde el contenido de esta página es editable.
### `head` <a id="head"></a>

**tipo:** [`HeadConfig[]`](/es/reference/configuration/#headconfig)
Puedes agregar etiquetas adicionales a la etiqueta `<head>` de tu página usando el campo `head` del frontmatter. Esto significa que puedes agregar estilos personalizados, metadatos u otras etiquetas a una sola página. Similar a la [opción global `head`](/es/reference/configuration/#head).
*src/content/docs/example.md*

```md
---title: Acerca de nosotroshead:  # Usa una etiqueta <title> personalizada  - tag: title    content: Título personalizado sobre nosotros---
```

### `tableOfContents` <a id="tableofcontents"></a>

**tipo:** `false | { minHeadingLevel?: number; maxHeadingLevel?: number; }`
Reemplaza la [configuración global `tableOfContents`](/es/reference/configuration/#tableofcontents).
Personaliza los niveles de encabezado que se incluirán o establece en `false` para ocultar la tabla de contenidos en esta página.
*src/content/docs/example.md*

```md
---title: Página con solo encabezados H2 en la tabla de contenidostableOfContents:  minHeadingLevel: 2  maxHeadingLevel: 2---
```

*src/content/docs/example.md*

```md
---title: Página sin tabla de contenidostableOfContents: false---
```

### `template` <a id="template"></a>

**tipo:** `'doc' | 'splash'`  

**por defecto:** `'doc'`
Establece la plantilla de diseño para esta página.
Las páginas usan el diseño `'doc'` por defecto.
Establece `'splash'` para usar un diseño más amplio sin barras laterales diseñado para las landing pages.
### `hero` <a id="hero"></a>

**tipo:** [`HeroConfig`](#heroconfig)
Agrega un componente hero en la parte superior de esta página. Funciona bien con `template: splash`.
Por ejemplo, esta configuración muestra algunas opciones comunes, incluyendo la carga de una imagen desde tu repositorio.
*src/content/docs/example.md*

```md
---title: Mi página de iniciotemplate: splashhero:  title: 'Mi proyecto: Cosas estelares más pronto'  tagline: Lleva tus cosas a la luna y de vuelta en un abrir y cerrar de ojos.  image:    alt: Un logotipo brillante, de colores brillantes    file: ../../assets/logo.png  actions:    - text: Cuéntame más      link: /getting-started/      icon: right-arrow    - text: Ver en GitHub      link: https://github.com/astronaut/my-project      icon: external      variant: minimal      attrs:        rel: me---
```

Puedes mostrar diferentes versiones de la imagen hero en los modos claro y oscuro.
*src/content/docs/example.md*

```md
---hero:  image:    alt: Un logotipo brillante, de colores brillantes    dark: ../../assets/logo-dark.png    light: ../../assets/logo-light.png---
```

#### `HeroConfig` <a id="heroconfig"></a>

```ts
interface HeroConfig {  title?: string;  tagline?: string;  image?:    | {        // Ruta relativa a una imagen en tu repositorio.        file: string;        // Texto alternativo para hacer que la imagen sea accesible a la tecnología de asistencia        alt?: string;      }    | {        // Ruta relativa a una imagen en tu repositorio para usar en el modo oscuro.        dark: string;        // Ruta relativa a una imagen en tu repositorio para usar en el modo claro.        light: string;        // Texto alternativo para hacer que la imagen sea accesible a la tecnología de asistencia        alt?: string;      }    | {        // HTML crudo para usar en el espacio de la imagen.        // Podría ser una etiqueta `<img>` personalizada o un `<svg>` en línea.        html: string;      };  actions?: Array<{    text: string;    link: string;    variant?: 'primary' | 'secondary' | 'minimal';    icon?: string;    attrs?: Record<string, string | number | boolean>;  }>;}
```

### `banner` <a id="banner"></a>

**tipo:** `{ content: string }`
Muestra un banner de anuncio en la parte superior de esta página.
El valor `content` puede incluir HTML para enlaces u otro contenido.
Por ejemplo, esta página muestra un banner que incluye un enlace a `example.com`.
*src/content/docs/example.md*

```md
---title: Página con un bannerbanner:  content: |    ¡Acabamos de lanzar algo genial!    <a href="https://example.com">Checalo</a>---
```

### `lastUpdated` <a id="lastupdated"></a>

**tipo:** `Date | boolean`
Sobrescribe la [opción global `lastUpdated`](/es/reference/configuration/#lastupdated). Si se especifica una fecha, debe ser una [marca de tiempo YAML](https://yaml.org/type/timestamp.html) válida y sobrescribirá la fecha almacenada en el historial de Git para esta página.
*src/content/docs/example.md*

```md
---title: Página con una fecha de última actualización personalizadalastUpdated: 2022-08-09---
```

### `prev` <a id="prev"></a>

**tipo:** `boolean | string | { link?: string; label?: string }`
Anula la [opción global de `pagination`](/es/reference/configuration/#pagination). Si se especifica un string, el texto del enlace generado se reemplazará, y si se especifica un objeto, tanto el enlace como el texto serán anulados.
*src/content/docs/example.md*

```md
---# Ocultar el enlace de la página anteriorprev: false---
```

*src/content/docs/example.md*

```md
---# Sobrescribir el texto del enlace de la página anteriorprev: Continuar con el tutorial---
```

*src/content/docs/example.md*

```md
---# Sobrescribir tanto el enlace de la página anterior como el textoprev:  link: /página-no-relacionada/  label: Echa un vistazo a esta otra página---
```

### `next` <a id="next"></a>

**tipo:** `boolean | string | { link?: string; label?: string }`
Lo mismo que [`prev`](#prev), pero para el enlace de la página siguiente.
*src/content/docs/example.md*

```md
---# Ocultar el enlace de la página siguientenext: false---
```

### `pagefind` <a id="pagefind"></a>

**tipo:** `boolean`  

**por defecto:** `true`
Establece si esta página debe incluirse en el índice de búsqueda de [Pagefind](https://pagefind.app/). Establece en `false` para excluir una página de los resultados de búsqueda:
*src/content/docs/example.md*

```md
---# Ocultar esta página del índice de búsquedapagefind: false---
```

### `draft` <a id="draft"></a>

**tipo:** `boolean`  

**por defecto:** `false`
Establece si esta página debe considerarse como un borrador y no incluirse en las [compilaciones de producción](https://docs.astro.build/es/reference/cli-reference/#astro-build). Establece en `true` para marcar una página como borrador y hacerla visible solo durante el desarrollo.
*src/content/docs/example.md*

```md
---# Excluye esta página de las compilaciones de produccióndraft: true---
```

Como las páginas en borrador no se incluyen en la salida de compilación, no puedes agregarlas directamente a la configuración de la barra lateral de tu sitio usando [slugs](/es/guides/sidebar/#enlaces-internos).
Las páginas en borrador ubicadas en directorios usados para los [grupos de enlaces autogenerados](/es/guides/sidebar/#grupos-autogenerados) se excluyen automáticamente de las compilaciones de producción.
### `sidebar` <a id="sidebar"></a>

**tipo:** [`SidebarConfig`](#sidebarconfig)
Controla cómo se muestra esta página en el [sidebar](/es/reference/configuration/#sidebar) al utilizar un grupo de enlaces generado automáticamente.
#### `SidebarConfig` <a id="sidebarconfig"></a>

```ts
interface SidebarConfig {  label?: string;  order?: number;  hidden?: boolean;  badge?: string | BadgeConfig;  attrs?: Record<string, string | number | boolean | undefined>;}
```

#### `label` <a id="label"></a>

**tipo:** `string`  

**por defecto:** El [`title`](#title-requerido) de la página
Establece la etiqueta para esta página en la barra lateral cuando se muestra en un grupo de enlaces generado automáticamente.
*src/content/docs/example.md*

```md
---title: Acerca de este proyectosidebar:  label: Acerca de---
```

#### `order` <a id="order"></a>

**tipo:** `number`
Controla el orden de esta página al ordenar un grupo de enlaces generado automáticamente.
Los números más bajos se muestran más arriba en el grupo de enlaces.
*src/content/docs/example.md*

```md
---title: Página para mostrar primerosidebar:  order: 1---
```

#### `hidden` <a id="hidden"></a>

**tipo:** `boolean`
**por defecto:** `false`
Previene que esta página se incluya en un grupo de enlaces generado automáticamente en la barra lateral.
*src/content/docs/example.md*

```md
---title: Página para ocultar de la barra lateral autogeneradasidebar:  hidden: true---
```

#### `badge` <a id="badge"></a>

**tipo:** `string | BadgeConfig`
Agrega una insignia a la página en la barra lateral cuando se muestra en un grupo de enlaces generado automáticamente.
Cuando se usa un string, la insignia se mostrará con el color de acento predeterminado.
Opcionalmente, pasa un objeto [`BadgeConfig`](/es/reference/configuration/#badgeconfig) con los campos `text`, `variant` y `class` para personalizar la insignia.
*src/content/docs/example.md*

```md
---title: Página con una insigniasidebar:  # Usa la variante predeterminada que coincide con el color de acento de tu sitio  badge: Nuevo---
```

*src/content/docs/example.md*

```md
---title: Página con una insigniasidebar:  badge:    text: Experimental    variant: caution---
```

#### `attrs` <a id="attrs"></a>

**tipo:** `Record<string, string | number | boolean | undefined>`
Atributos HTML para agregar al enlace de la página en la barra lateral cuando se muestra en un grupo de enlaces generado automáticamente.
Si se establece [`autogenerate.attrs`](/es/guides/sidebar/#atributos-html-personalizados-para-enlaces-autogenerados) en el grupo autogenerado al que pertenece esta página, los atributos del frontmatter se combinarán con los atributos del grupo.
*src/content/docs/example.md*

```md
---title: Página que se abre en una nueva pestañasidebar:  # Abre la página en una nueva pestaña  attrs:    target: _blank---
```

## Personaliza el esquema del frontmatter <a id="personaliza-el-esquema-del-frontmatter"></a>

El esquema del frontmatter para la colección de contenido `docs` de Starlight se configura en `src/content.config.ts` usando el auxiliar `docsSchema()`:
*src/content.config.ts*

```ts
import { defineCollection } from 'astro:content';import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';import { docsSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),};
```

Aprende más sobre los esquemas de colección de contenido en [“Definir un esquema de colección”](https://docs.astro.build/es/guides/content-collections/#definiendo-el-esquema-de-la-colecci%C3%B3n) en la documentación de Astro.
`docsSchema()` toma las siguientes opciones:
### `extend` <a id="extend"></a>

**tipo:** esquema Zod o función que devuelve un esquema Zod
**por defecto:** `z.object({})`
Extiende el esquema de Starlight con campos adicionales estableciendo `extend` en las opciones de `docsSchema()`.
El valor debe ser un [esquema Zod](https://docs.astro.build/es/guides/content-collections/#definiendo-tipos-de-datos-con-zod).
En el siguiente ejemplo, proporcionamos un tipo más estricto para `description` para que sea obligatorio y agregamos un nuevo campo opcional `category`:
*src/content.config.ts*

```ts
import { defineCollection } from 'astro:content';import { z } from 'astro/zod';import { docsLoader } from '@astrojs/starlight/loaders';import { docsSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({    loader: docsLoader(),    schema: docsSchema({      extend: z.object({        // Hacer un campo integrado requerido en lugar de opcional.        description: z.string(),        // Agrega un nuevo campo al esquema.        category: z.enum(['tutorial', 'guide', 'reference']).optional(),      }),    }),  }),};
```

Para tomar ventaja del [auxiliar `image()` de Astro](https://docs.astro.build/es/guides/images/#im%C3%A1genes-en-colecciones-de-contenido), usa una función que devuelva tu extensión de esquema:
*src/content.config.ts*

```ts
import { defineCollection } from 'astro:content';import { z } from 'astro/zod';import { docsLoader } from '@astrojs/starlight/loaders';import { docsSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({    loader: docsLoader(),    schema: docsSchema({      extend: ({ image }) => {        return z.object({          // Agrega un campo que debe resolverse a una imagen local.          cover: image(),        });      },    }),  }),};
```