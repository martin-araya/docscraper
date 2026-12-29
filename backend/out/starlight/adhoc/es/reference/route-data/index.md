---
title: Referencia de los Datos de Ruta | Starlight
source_url: https://starlight.astro.build/es/reference/route-data
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:46.333158Z'
content_hash: d9b850b8ee567e503d389d483eb0e73f53bb3ad5364bc55855071750cd3724f8
breadcrumbs: []
parent: null
order: 117
license: null
---

# Referencia de los Datos de Ruta <a id="_top"></a>

El objeto de datos de ruta de Starlight contiene información sobre la página actual.
Aprende más sobre cómo funciona el modelo de datos de Starlight en la guía de [“Datos de Ruta”](/es/guides/route-data/).
En los componentes de Astro, accede a los datos de ruta desde `Astro.locals.starlightRoute`:
*src/components/Custom.astro*

```text
---const { hasSidebar } = Astro.locals.starlightRoute;---
```

En el [middleware de ruta](/es/guides/route-data/#personalizaci%C3%B3n-de-los-datos-de-ruta), accede a los datos de ruta desde el objeto de contexto pasado a tu función de middleware:
*src/routeData.ts*

```ts
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';
export const onRequest = defineRouteMiddleware((context) => {  const { hasSidebar } = context.locals.starlightRoute;});
```

## `starlightRoute` <a id="starlightroute"></a>

El objeto `starlightRoute` tiene las siguientes propiedades:
### `dir` <a id="dir"></a>

**Tipo:** `'ltr' | 'rtl'`
Dirección de escritura de la página.
### `lang` <a id="lang"></a>

**Tipo:** `string`
Etiqueta de idioma BCP-47 para la configuración regional de esta página, por ejemplo, `en`, `zh-CN` o `pt-BR`.
### `locale` <a id="locale"></a>

**Tipo:** `string | undefined`
La ruta base en la que se sirve un idioma. `undefined` para los slugs de la configuración regional raíz.
### `siteTitle` <a id="sitetitle"></a>

**Tipo:** `string`
El título del sitio para la configuración regional de esta página.
### `siteTitleHref` <a id="sitetitlehref"></a>

**Tipo:** `string`
El valor para el atributo `href` del título del sitio, que enlaza de vuelta a la página de inicio, por ejemplo, `/`.
Para sitios multilingües, esto incluirá la configuración regional actual, por ejemplo, `/en/` o `/zh-cn/`.
### `id` <a id="id"></a>

**Tipo:** `string`
El slug para esta página.
### `isFallback` <a id="isfallback"></a>

**Tipo:** `boolean | undefined`
`true` si esta página no está traducida en el idioma actual y está utilizando contenido de respaldo de la configuración regional predeterminada.
Solo se utiliza en sitios multilingües.
### `entryMeta` <a id="entrymeta"></a>

**Tipo:** `{ dir: 'ltr' | 'rtl'; lang: string }`
Metadatos de configuración regional para el contenido de la página. Puede ser diferente de los valores de configuración regional de nivel superior cuando una página está utilizando contenido de respaldo.
### `entry` <a id="entry"></a>

La entrada de la colección de contenido de Astro para la página actual.
Incluye los valores del frontmatter para la página actual en `entry.data`.
```ts
entry: {  data: {    title: string;    description: string | undefined;    // etc.  }}
```

Aprende más sobre la forma de este objeto en la referencia del [Tipo de Entrada de Colección de Astro](https://docs.astro.build/en/reference/modules/astro-content/#collectionentry).
### `sidebar` <a id="sidebar"></a>

**Tipo:** \``Array<SidebarLink | SidebarGroup>`
Entradas de la barra lateral de navegación del sitio para esta página.
Cada entrada es un enlace de la barra lateral o un grupo de la barra lateral.
#### Tipo `SidebarLink` <a id="tipo-sidebarlink"></a>

Las entradas de enlaces de la barra lateral representan enlaces que se renderizan en la barra lateral y tienen las siguientes propiedades:
##### `type` <a id="type"></a>

**Tipo:** `'link'`
El tipo que identifica esta entrada como un enlace de la barra lateral.
##### `label` <a id="label"></a>

**Tipo:** `string`
El texto del enlace.
##### `href` <a id="href"></a>

**Tipo:** `string`
La URL a la que apunta el enlace.
##### `isCurrent` <a id="iscurrent"></a>

**Tipo:** `boolean`
`true` si el enlace apunta a la página actual.
##### `attrs` <a id="attrs"></a>

**Tipo:** `Record<string, string | number | boolean | undefined>`
Atributos HTML añadidos al elemento `<a>` renderizado.
##### `badge` <a id="badge"></a>

**Tipo:** `{ text: string; variant: 'note' | 'danger' | 'success' | 'caution' | 'tip' | 'default'; class?: string } | undefined`
Configuración de la insignia que se renderiza junto a la etiqueta del enlace, si la hay.
Consulta la [referencia de propiedades del componente `<Badge>`](/es/components/badges/#props-de-badge) para obtener más detalles.
##### `autogenerate` <a id="autogenerate"></a>

**Tipo:** `{ directory: string } | undefined`
Para los enlaces creados a partir de una [entrada de la barra lateral generada automáticamente](/es/guides/sidebar/#grupos-autogenerados), `directory` coincide con el valor configurado en [`autogenerate.directory`](/es/reference/configuration/#sidebar).
Cuando la [`sidebar`](/es/reference/configuration/#sidebar) no está configurada, Starlight genera entradas para todas las páginas de documentación y usa una cadena de texto vacía (`''`) como valor de `directory`.
#### Tipo `SidebarGroup` <a id="tipo-sidebargroup"></a>

Las entradas de grupo de la barra lateral representan un conjunto de enlaces que se renderizan en la barra lateral y tienen las siguientes propiedades:
##### `type` <a id="type-1"></a>

**Tipo:** `'group'`
El tipo que identifica esta entrada como un grupo de barra lateral.
##### `label` <a id="label-1"></a>

**Tipo:** `string`
El texto del grupo.
##### `entries` <a id="entries"></a>

**Tipo:** `Array<SidebarLink | SidebarGroup>`
Las entradas anidadas de la barra lateral de este grupo, que pueden ser enlaces o grupos.
##### `collapsed` <a id="collapsed"></a>

**Tipo:** `boolean`
Si el grupo aparece oculto por defecto.
##### `badge` <a id="badge-1"></a>

**Tipo:** `{ text: string; variant: 'note' | 'danger' | 'success' | 'caution' | 'tip' | 'default'; class?: string } | undefined`
Configuración de la insignia que se renderiza junto a la etiqueta del grupo, si la hay.
Consulta la [referencia de propiedades del componente `<Badge>`](/es/components/badges/#props-de-badge) para obtener más detalles.
##### `autogenerate` <a id="autogenerate-1"></a>

**Tipo:** `{ directory: string } | undefined`
Para los grupos creados a partir de una [entrada de la barra lateral generada automáticamente](/es/guides/sidebar/#grupos-autogenerados), `directory` coincide con el valor configurado en [`autogenerate.directory`](/es/reference/configuration/#sidebar).
Cuando la [`sidebar`](/es/reference/configuration/#sidebar) no está configurada, Starlight genera entradas para todas las páginas de documentación y usa una cadena de texto vacía (`''`) como valor de `directory`.
### `hasSidebar` <a id="hassidebar"></a>

**Tipo:** `boolean`
Indica si la barra lateral debe mostrarse o no en esta página.
### `pagination` <a id="pagination"></a>

**Tipo:** `{ prev: SidebarLink | undefined; next: SidebarLink | undefined }`
Enlaces a la página anterior y siguiente en la barra lateral si está habilitada.
### `toc` <a id="toc"></a>

**Tipo:** `{ minHeadingLevel: number; maxHeadingLevel: number; items: TocItem[] } | undefined`
Tabla de contenido para esta página si está habilitada.
### `headings` <a id="headings"></a>

**Tipo:** `{ depth: number; slug: string; text: string }[]`
Array de todos los encabezados de Markdown extraídos de la página actual.
Utiliza [`toc`](#toc) en su lugar si deseas construir un componente de tabla de contenido que respete las opciones de configuración de Starlight.
### `lastUpdated` <a id="lastupdated"></a>

**Tipo:** `Date | undefined`
Objeto `Date` de JavaScript que representa cuándo se actualizó por última vez esta página si está habilitado.
### `editUrl` <a id="editurl"></a>

**Tipo:** `URL | undefined`
Objeto `URL` para la dirección donde se puede editar esta página si está habilitado.
### `head` <a id="head"></a>

**tipo:** [`HeadConfig[]`](/es/reference/configuration/#headconfig)
Array de todas las etiquetas para incluir en el `<head>` de la página actual.
Incluye etiquetas importantes como `<title>` y `<meta charset="utf-8">`.
## Utilidades <a id="utilidades"></a>

### `defineRouteMiddleware()` <a id="defineroutemiddleware"></a>

Utiliza la utilidad `defineRouteMiddleware()` para ayudar a tipar tu módulo de middleware de ruta:
*src/routeData.ts*

```ts
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';
export const onRequest = defineRouteMiddleware((context) => {  // ...});
```

### Tipo `StarlightRouteData` <a id="tipo-starlightroutedata"></a>

Si estás escribiendo código que necesita trabajar con los datos de ruta de Starlight, puedes importar el tipo `StarlightRouteData` para que coincida con la forma de `Astro.locals.starlightRoute`.
En el siguiente ejemplo, una función `usePageTitleInTOC()` actualiza los datos de ruta para utilizar el título de la página actual como etiqueta para el primer elemento de la tabla de contenido, reemplazando la etiqueta predeterminada “Overview”.
El tipo `StarlightRouteData` te permite verificar si los cambios en los datos de ruta son válidos.
*src/route-utils.ts*

```ts
import type { StarlightRouteData } from '@astrojs/starlight/route-data';
export function usePageTitleInTOC(starlightRoute: StarlightRouteData) {  const overviewLink = starlightRoute.toc?.items[0];  if (overviewLink) {    overviewLink.text = starlightRoute.entry.data.title;  }}
```

Esta función se puede llamar desde un middleware de ruta:
*src/route-middleware.ts*

```ts
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';import { usePageTitleInTOC } from './route-utils';
export const onRequest = defineRouteMiddleware((context) => {  usePageTitleInTOC(context.locals.starlightRoute);});
```