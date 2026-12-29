---
title: Referencia de Personalización de Componentes | Starlight
source_url: https://starlight.astro.build/es/reference/overrides
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:41.364633Z'
content_hash: d3a65c456316c116cea29030bea184e191432fc277b0a66b98a25779cca562f7
breadcrumbs: []
parent: null
order: 115
license: null
---

# Referencia de Personalización de Componentes <a id="_top"></a>

Puedes reemplazar los componentes integrados de Starlight proporcionando rutas a los componentes en la opción de configuración [`components`](/es/reference/configuration/#components) de Starlight.
Esta página enumera todos los componentes disponibles para reemplazar y enlaces a sus implementaciones predeterminadas en GitHub.
Aprende más en la [Guía para Personalizar Componentes](/es/guides/overriding-components/).
## Props de Componentes <a id="props-de-componentes"></a>

Todos los componentes pueden acceder a un objeto estándar `Astro.props` que contiene información sobre la página actual.
Para escribir los tipos de tus componentes personalizados, importa el tipo `Props` de Starlight:
*src/components/Custom.astro*

```text
---import type { Props } from '@astrojs/starlight/props';
const { hasSidebar } = Astro.props;//      ^ tipo: boolean---
```

Esto te dará autocompletado y tipos al acceder a `Astro.props`.
### Props <a id="props"></a>

Starlight pasará las siguientes props a tus componentes personalizados.
#### `dir` <a id="dir"></a>

**Tipo:** `'ltr' | 'rtl'`
La dirección de escritura de la página.
#### `lang` <a id="lang"></a>

**Tipo:** `string`
Etiqueta de idioma BCP-47 para la configuración regional de esta página, por ejemplo, `en`, `zh-CN` o `pt-BR`.
#### `locale` <a id="locale"></a>

**Tipo:** `string | undefined`
La ruta base en la que se sirve un idioma. `undefined` para los slugs de idioma raíz.
#### `siteTitle` <a id="sitetitle"></a>

**Tipo:** `string`
El título del sitio para el idioma de esta página.
#### `siteTitleHref` <a id="sitetitlehref"></a>

**Tipo:** `string`
El valor del atributo `href` del título del sitio, enlazando de vuelta a la página de inicio, por ejemplo `/`.
Para sitios multilingües, esto incluirá la configuración regional actual, por ejemplo, `/en/` o `/zh-cn/`.
#### `slug` <a id="slug"></a>

**Tipo:** `string`
El slug se genera a partir del nombre de archivo de contenido.
#### `id` <a id="id"></a>

**Tipo:** `string`
El ID único para esta página basado en el nombre de archivo de contenido.
#### `isFallback` <a id="isfallback"></a>

**Tipo:** `true | undefined`
`true` si esta página no está traducida en el idioma actual y está utilizando contenido de respaldo del idioma predeterminado.
Solo se usa en sitios multilingües.
#### `entryMeta` <a id="entrymeta"></a>

**Tipo:** `{ dir: 'ltr' | 'rtl'; lang: string }`
Metadatos de configuración regional para el contenido de la página. Puede ser diferente de los valores de configuración regional de nivel superior cuando una página está utilizando contenido de respaldo.
#### `entry` <a id="entry"></a>

La entrada de la colección de contenido Astro para la página actual.
Incluye los valores de frontmatter para la página actual en `entry.data`.
```ts
entry: {  data: {    title: string;    description: string | undefined;    // etc.  }}
```

Aprende más sobre la forma de este objeto en la referencia de [Tipo de Entrada de la Colección de Astro](https://docs.astro.build/es/reference/api-reference/#tipo-de-entrada-de-la-colecci%C3%B3n).
#### `sidebar` <a id="sidebar"></a>

**Tipo:** `SidebarEntry[]`
Navegación de sitio entradas de barra lateral para esta página.
#### `hasSidebar` <a id="hassidebar"></a>

**Tipo:** `boolean`
Si la barra lateral debe mostrarse o no en esta página.
#### `pagination` <a id="pagination"></a>

**Tipo:** `{ prev?: Link; next?: Link }`
Los enlaces a la página anterior y siguiente en la barra lateral si están habilitados.
#### `toc` <a id="toc"></a>

**Tipo:** `{ minHeadingLevel: number; maxHeadingLevel: number; items: TocItem[] } | undefined`
Tabla de contenidos para esta página si está habilitada.
#### `headings` <a id="headings"></a>

**Tipo:** `{ depth: number; slug: string; text: string }[]`
Array de todos los encabezados Markdown extraídos de la página actual.
Usa [`toc`](#toc) en su lugar si deseas construir un componente de tabla de contenidos que respete las opciones de configuración de Starlight.
#### `lastUpdated` <a id="lastupdated"></a>

**Tipo:** `Date | undefined`
Objeto `Date` de JavaScript que representa cuándo se actualizó por última vez esta página si está habilitado.
#### `editUrl` <a id="editurl"></a>

**Tipo:** `URL | undefined`
Objeto `URL` para la dirección donde se puede editar esta página si está habilitado.
---

## Componentes <a id="componentes"></a>

### Head <a id="head"></a>

Estos componentes son renderizados dentro del elemento `<head>` de cada página.
Solo deben incluir [elementos permitidos dentro de `<head>`](https://developer.mozilla.org/es/docs/Web/HTML/Element/head#see_also).
#### `Head` <a id="head-1"></a>

**Componente por defecto:** [`Head.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/Head.astro)
Componente renderizado dentro del elemento `<head>` de cada página.
Incluye etiquetas importantes como `<title>` y `<meta charset="utf-8">`.
Reemplaza este componente como último recurso.
Si es posible, prefiere la opción [`head`](/es/reference/configuration/#head) de la configuración de Starlight si es posible.
#### `ThemeProvider` <a id="themeprovider"></a>

**Componente por defecto:** [`ThemeProvider.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/ThemeProvider.astro)
Componente renderizado dentro de `<head>` que configura el soporte de tema claro/oscuro.
La implementación predeterminada incluye un script en línea y una `<template>` utilizada por el script en [`<ThemeSelect />`](#themeselect).
---

### Accesibilidad <a id="accesibilidad"></a>

#### `SkipLink` <a id="skiplink"></a>

**Componente por defecto:** [`SkipLink.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/SkipLink.astro)
El componente renderizado como el primer elemento dentro de `<body>` que enlaza al contenido principal de la página para la accesibilidad.
La implementación predeterminada está oculta hasta que un usuario la enfoca al presionar la tecla de tabulación con su teclado.
---

### Plantilla <a id="plantilla"></a>

Estos componentes son responsables de la ubicación de los componentes de Starlight y de la gestión de las vistas en diferentes tamaños de pantalla.
Reemplazar estos componentes viene con una complejidad significativa.
Cuando sea posible, es preferible reemplazar un componente de nivel inferior.
#### `PageFrame` <a id="pageframe"></a>

**Componente por defecto:** [`PageFrame.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/PageFrame.astro)
El componente plantilla que envuelve la mayor parte del contenido de la página.
La implementación predeterminada configura la plantilla header-sidebar-main e incluye slots nombrados `header` y `sidebar` con un slot predeterminado para el contenido principal.
También renderiza [`<MobileMenuToggle />`](#mobilemenutoggle) para alternar el renderizado de la navegación de la barra lateral en pantallas estrechas (móviles).
#### `MobileMenuToggle` <a id="mobilemenutoggle"></a>

**Componente por defecto:** [`MobileMenuToggle.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/MobileMenuToggle.astro)
Componente renderizado dentro de [`<PageFrame>`](#pageframe) que es responsable de alternar la navegación de la barra lateral en pantallas estrechas (móviles).
#### `TwoColumnContent` <a id="twocolumncontent"></a>

**Componente por defecto:** [`TwoColumnContent.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/TwoColumnContent.astro)
Componente plantilla que envuelve la columna de contenido principal y la barra lateral derecha (tabla de contenidos).
La implementación predeterminada maneja el cambio entre un diseño de una sola columna, en pantallas estrechas y un diseño de dos columnas en pantallas más grande.
---

### Header <a id="header"></a>

Estos componentes renderizan la barra de navegación superior de Starlight.
#### `Header` <a id="header-1"></a>

**Componente por defecto:** [`Header.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/Header.astro)
Componente de encabezado que se muestra en la parte superior de cada página.
La implementación predeterminada muestra [`<SiteTitle />`](#sitetitle-1), [`<Search />`](#search), [`<SocialIcons />`](#socialicons), [`<ThemeSelect />`](#themeselect) y [`<LanguageSelect />`](#languageselect).
#### `SiteTitle` <a id="sitetitle-1"></a>

**Componente por defecto:** [`SiteTitle.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/SiteTitle.astro)
Componente renderizado al comienzo del encabezado para renderizar el título de la web.
La implementación predeterminada incluye lógica para renderizar logotipos definidos en la configuración de Starlight.
#### `Search` <a id="search"></a>

**Componente por defecto:** [`Search.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/Search.astro)
Componente utilizado para renderizar la UI de búsqueda de Starlight.
La implementación predeterminada incluye el botón en el encabezado y el código para mostrar un modal de búsqueda cuando se hace clic y cargar la UI de [Pagefind](https://pagefind.app/).
Cuando [`pagefind`](/es/reference/configuration/#pagefind) está deshabilitado, el componente de búsqueda predeterminado no se renderizará. Sin embargo, si reemplazas `Search`, tu componente personalizado siempre se renderizará incluso si la opción de configuración `pagefind` es `false`. Esto te permite agregar una interfaz de usuario para proveedores de búsqueda alternativos cuando se deshabilita Pagefind.
#### `SocialIcons` <a id="socialicons"></a>

**Componente por defecto:** [`SocialIcons.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/SocialIcons.astro)
Componente renderizado en el encabezado del sitio que incluye enlaces de iconos sociales.
La implementación predeterminada utiliza la opción [`social`](/es/reference/configuration/#social) en la configuración de Starlight para renderizar iconos y enlaces.
#### `ThemeSelect` <a id="themeselect"></a>

**Componente por defecto:** [`ThemeSelect.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/ThemeSelect.astro)
Componente renderizado en el encabezado del sitio que permite a los usuarios seleccionar su esquema de color preferido.
#### `LanguageSelect` <a id="languageselect"></a>

**Componente por defecto:** [`LanguageSelect.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/LanguageSelect.astro)
Componente renderizado en el encabezado del sitio que permite a los usuarios cambiar a un idioma diferente.
---

### Barra lateral global <a id="barra-lateral-global"></a>

La barra lateral global de Starlight incluye la navegación principal del sitio.
En los pantallas estrechas esto está oculto detrás de un menú desplegable.
#### `Sidebar` <a id="sidebar-1"></a>

**Componente por defecto:** [`Sidebar.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/Sidebar.astro)
Componente renderizado antes del contenido de la página que contiene la navegación global.
La implementación predeterminada muestra una barra lateral lo suficientemente ancha y dentro de un menú desplegable en pantallas estrechas (móviles).
También renderiza [`<MobileMenuFooter />`](#mobilemenufooter) para mostrar elementos adicionales dentro del menú móvil.
#### `MobileMenuFooter` <a id="mobilemenufooter"></a>

**Componente por defecto:** [`MobileMenuFooter.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/MobileMenuFooter.astro)
Componente renderizado en la parte inferior del menú desplegable móvil.
La implementación por defecto renderiza [`<ThemeSelect />`](#themeselect) y [`<LanguageSelect />`](#languageselect).
---

### Barra lateral de la página <a id="barra-lateral-de-la-página"></a>

La barra lateral de la página de Starlight es responsable de mostrar una tabla de contenidos que describe los subtítulos de la página actual.
En pantallas estrechas esto se colapsa en un menú desplegable fijado.
#### `PageSidebar` <a id="pagesidebar"></a>

**Componente por defecto:** [`PageSidebar.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/PageSidebar.astro)
El componente renderizado antes del contenido principal de la página para mostrar una tabla de contenidos.
La implementación renderiza [`<TableOfContents />`](#tableofcontents) y [`<MobileTableOfContents />`](#mobiletableofcontents)
#### `TableOfContents` <a id="tableofcontents"></a>

**Componente por defecto:** [`TableOfContents.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/TableOfContents.astro)
Componente que renderiza la tabla de contenidos de la página actual en pantallas más anchas.
#### `MobileTableOfContents` <a id="mobiletableofcontents"></a>

**Componente por defecto:** [`MobileTableOfContents.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/MobileTableOfContents.astro)
Componente que renderiza la tabla de contenidos de la página actual en pantallas más estrechas (móviles).
---

### Contenido <a id="contenido"></a>

Estos componentes se renderizan en la columna principal del contenido de la página.
#### `Banner` <a id="banner"></a>

**Componente por defecto:** [`Banner.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/Banner.astro)
Componente Banner renderizado en la parte superior de cada página.
La implementación predeterminada usa el valor de frontmatter [`banner`](/es/reference/frontmatter/#banner) de la página para decidir si renderizar o no.
#### `ContentPanel` <a id="contentpanel"></a>

**Componente por defecto:** [`ContentPanel.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/ContentPanel.astro)
Componente plantilla utilizado para envolver secciones de la columna de contenido principal.
#### `PageTitle` <a id="pagetitle"></a>

**Componente por defecto:** [`PageTitle.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/PageTitle.astro)
Componente que contiene el elemento `<h1>` de la página actual.
Las implementaciones deben asegurarse de establecer `id="_top"` en el elemento `<h1>` como en la implementación predeterminada.
#### `DraftContentNotice` <a id="draftcontentnotice"></a>

**Componente por defecto:** [`DraftContentNotice.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/DraftContentNotice.astro)
Aviso mostrado a los usuarios durante el desarrollo cuando la página actual está marcada como borrador.
#### `FallbackContentNotice` <a id="fallbackcontentnotice"></a>

**Componente por defecto:** [`FallbackContentNotice.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/FallbackContentNotice.astro)
Aviso mostrado a los usuarios en páginas donde no está disponible una traducción para el idioma actual.
Solo se usa en sitios multilingües.
#### `Hero` <a id="hero"></a>

**Componente por defecto:** [`Hero.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/Hero.astro)
Componente renderizado en la parte superior de la página cuando [`hero`](/es/reference/frontmatter/#hero) está establecido en frontmatter.
La implementación predeterminada muestra un título grande, un lema y enlaces de llamada a la acción junto con una imagen opcional.
#### `MarkdownContent` <a id="markdowncontent"></a>

**Componente por defecto:** [`MarkdownContent.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/MarkdownContent.astro)
Componente renderizado alrededor del contenido principal de cada página.
La implementación predeterminada configura estilos básicos para aplicar al contenido de Markdown.
Los estilos de contenido Markdown también están expuestos en `@astrojs/starlight/style/markdown.css` y están limitados al ámbito de la clase CSS `.sl-markdown-content`.
---

### Pie de página <a id="pie-de-página"></a>

Estos componentes se renderizan en la parte inferior de la columna principal del contenido de la página.
#### `Footer` <a id="footer"></a>

**Componente por defecto:** [`Footer.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/Footer.astro)
Componente de pie de página que se muestra en la parte inferior de cada página.
La implementación predeterminada muestra [`<LastUpdated />`](#lastupdated), [`<Pagination />`](#pagination) y .
#### `LastUpdated` <a id="lastupdated-1"></a>

**Componente por defecto:** [`LastUpdated.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/LastUpdated.astro)
Componente renderizado en el pie de página de la página para mostrar la fecha de la última actualización.
#### `EditLink` <a id="editlink"></a>

**Componente por defecto:** [`EditLink.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/EditLink.astro)
Componente renderizado en el pie de página de la página para mostrar un enlace a donde se puede editar la página.
#### `Pagination` <a id="pagination-1"></a>

**Componente por defecto:** [`Pagination.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/Pagination.astro)
Componente renderizado en el pie de página de la página para mostrar flechas de navegación entre páginas anteriores/siguientes.