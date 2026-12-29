---
title: Internacionalización (i18n) | Starlight
source_url: https://starlight.astro.build/es/guides/i18n
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:30.517232Z'
content_hash: 78cab16a927f018b2996f89148b786df026f335aad820a9e365e2841ac06cc62
breadcrumbs: []
parent: null
order: 104
license: null
---

# Internacionalización (i18n) <a id="_top"></a>

Starlight proporciona soporte incorporado para sitios multilingües, incluidas las rutas, el contenido de respaldo y el soporte completo de idiomas de derecha a izquierda (RTL).
## Configura i18n <a id="configura-i18n"></a>

1. Indícale a Starlight los idiomas que admites pasando [`locales`](/es/reference/configuration/#locales) y [`defaultLocale`](/es/reference/configuration/#defaultlocale) a la integración de Starlight:

Tu `defaultLocale` se utilizará para el contenido y las etiquetas de la UI de respaldo, por lo que elige el idioma en el que es más probable que comiences a escribir contenido o que ya tengas contenido.

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Mis Docs',      // Establece el inglés como el idioma predeterminado para este sitio.      defaultLocale: 'en',      locales: {        // Documentación en inglés en `src/content/docs/en/`        en: {          label: 'English',        },        // Chino simplificado en `src/content/docs/zh-cn/`        'zh-cn': {          label: '简体中文',          lang: 'zh-CN',        },        // Documentación en árabe en `src/content/docs/ar/`        ar: {          label: 'العربية',          dir: 'rtl',        },      },    }),  ],});
```
2. Crea un directorio para cada idioma en `src/content/docs/`.
Por ejemplo, para la configuración mostrada anteriormente, crea las siguientes carpetas:
src/
content/
docs/
ar/…en/…zh-cn/…
3. Ahora puedes agregar archivos de contenido en los directorios de tu idioma. Utiliza el mismo nombre de archivo para asociar páginas entre idiomas y aprovechar todas las características de internacionalización (i18n) de Starlight, como contenido de respaldo, avisos de traducción y más.
Por ejemplo, crea `ar/index.md` y `en/index.md` para representar la página de inicio en árabe e inglés, respectivamente.

Para escenarios de i18n más avanzados, Starlight también admite la configuración de internacionalización utilizando la [opción `i18n` de Astro](https://docs.astro.build/es/guides/internationalization/#configuraci%C3%B3n-de-rutas-i18n).
### Usa una raíz de configuración regional <a id="usa-una-raíz-de-configuración-regional"></a>

Puedes usar una raíz de configuración regional para servir un idioma sin ningún prefijo i18n en tu ruta. Por ejemplo, si el inglés es tu configuración regional, una ruta de página en inglés se vería como `/about` en lugar de `/en/about`.
Para establecer una configuración regional, usa la clave `root` en tu configuración de `locales`. Si la configuración regional raíz también es la configuración regional predeterminada para tu contenido, elimina `defaultLocale` o configúralo en `'root'`.
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'My Docs',      defaultLocale: 'root', // opcional      locales: {        root: {          label: 'English',          lang: 'en', // lang es obligatorio para los locales raíz        },        'zh-cn': {          label: '简体中文',          lang: 'zh-CN',        },      },    }),  ],});
```

Cuando uses una `root` locale, mantén las páginas para ese idioma directamente en `src/content/docs/` en lugar de en una carpeta de idioma dedicada. Por ejemplo, aquí están los archivos de la página de inicio para inglés y chino cuando se usa la configuración anterior:
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - **index.md**
      - 

> **zh-cn/**

        - **index.md**

#### Sitios monolingües <a id="sitios-monolingües"></a>

De forma predeterminada, Starlight es un sitio monolingüe (en inglés). Para crear un sitio de un solo idioma en otro idioma, configúralo como el `root` en tu configuración de `locales`:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';export default defineConfig({  integrations: [    starlight({      title: 'Mis docs',      locales: {        root: {          label: '简体中文',          lang: 'zh-CN',        },      },    }),  ],});
```

Esto te permite anular el idioma predeterminado de Starlight sin habilitar otras características de internacionalización para sitios multilingües, como el selector de idioma.
## Contenido de respaldo <a id="contenido-de-respaldo"></a>

Starlight espera que crees páginas equivalentes en todos tus idiomas. Por ejemplo, si tienes un archivo `en/about.md`, crea un archivo `about.md` para cada otro idioma que admitas. Esto permite que Starlight proporcione automáticamente contenido de respaldo para las páginas que aún no se han traducido.
Si no hay una traducción disponible para un idioma, Starlight mostrará a los lectores el contenido de esa página en el idioma predeterminado (establecido mediante `defaultLocale`). Por ejemplo, si aún no has creado una versión en francés de tu página Acerca de y tu idioma predeterminado es el inglés, los visitantes a `/fr/about` verán el contenido en inglés de `/en/about` con un aviso de que esta página aún no se ha traducido. Esto te ayuda a agregar contenido en tu idioma predeterminado y luego traducirlo progresivamente cuando tus traductores tengan tiempo.
## Traduce el título del sitio <a id="traduce-el-título-del-sitio"></a>

Por defecto, Starlight usará el mismo título del sitio para todos los idiomas.
Si necesitas personalizar el título para cada idioma, puedes pasar un objeto a [`title`](/es/reference/configuration/#title-requerido) en las opciones de Starlight:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Mi Documentación',      title: {        es: 'Mi Documentación',        'zh-CN': '我的文档',      },      defaultLocale: 'es',      locales: {        es: { label: 'Español' },        'zh-cn': { label: '简体中文', lang: 'zh-CN' },      },    }),  ],});
```

## Traduce la UI de Starlight <a id="traduce-la-ui-de-starlight"></a>

Además de alojar archivos de contenido traducidos, Starlight te permite traducir las etiquetas de UI predeterminadas (p. ej. el encabezado “En esta página” en la tabla de contenidos) para que tus lectores puedan experimentar tu sitio completamente en el idioma seleccionado.
Alemán, árabe, catalán, checo, chino, chino (Taiwán), coreano, danés, eslovaco, español, finés, francés, gallego, griego, hebreo, hindi, húngaro, indonesio, inglés, islandés, italiano, japonés, letón, macedonio, neerlandés, noruego bokmal, persa, polaco, portugués, rumano, ruso, sueco, tailandés, tayiko, turco, ucraniano y vietnamita los strings de UI traducidos se proporcionan de
forma predeterminada, y damos la bienvenida a [contribuciones para agregar más
idiomas
predeterminados](https://github.com/withastro/starlight/blob/main/CONTRIBUTING.md).
Puedes proporcionar traducciones para idiomas adicionales, o editar nuestras etiquetas predeterminadas, a través de la colección de datos `i18n`.
1. Configura la colección de datos `i18n` en `src/content.config.ts` si aún no está configurada:

*src/content.config.ts*

```js
import { defineCollection } from 'astro:content';import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';import { docsSchema, i18nSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),  i18n: defineCollection({ loader: i18nLoader(), schema: i18nSchema() }),};
```
2. Crea un archivo JSON en `src/content/i18n/` para cada idioma adicional para el cual deseas proporcionar strings de traducción de la UI.
Por ejemplo, esto agregaría archivos de traducción para árabe y chino simplificado:
src/
content/
i18n/
ar.jsonzh-CN.json
3. Agrega traducciones para las claves que deseas traducir en los archivos JSON. Traduce solo los valores, dejando las claves en inglés (p. ej. `"search.label": "Buscar"`).
Estos son los valores predeterminados en inglés de las cadenas existentes que se incluyen en Starlight:

Los bloques de código de Starlight están impulsados por la biblioteca [Expressive Code](https://expressive-code.com/).
Puedes establecer traducciones para las cadenas de UI en el mismo archivo JSON utilizando las claves `expressiveCode`:

El modal de búsqueda de Starlight está impulsado por la biblioteca [Pagefind](https://pagefind.app/).
Puedes establecer traducciones para la UI de Pagefind en el mismo archivo JSON utilizando claves `pagefind`:

```json
{  "skipLink.label": "Skip to content",  "search.label": "Search",  "search.ctrlKey": "Ctrl",  "search.cancelLabel": "Cancel",  "search.devWarning": "Search is only available in production builds. \nTry building and previewing the site to test it out locally.",  "themeSelect.accessibleLabel": "Select theme",  "themeSelect.dark": "Dark",  "themeSelect.light": "Light",  "themeSelect.auto": "Auto",  "languageSelect.accessibleLabel": "Select language",  "menuButton.accessibleLabel": "Menu",  "sidebarNav.accessibleLabel": "Main",  "tableOfContents.onThisPage": "On this page",  "tableOfContents.overview": "Overview",  "i18n.untranslatedContent": "This content is not available in your language yet.",  "page.editLink": "Edit page",  "page.lastUpdated": "Last updated:",  "page.previousLink": "Previous",  "page.nextLink": "Next",  "page.draft": "This content is a draft and will not be included in production builds.",  "404.text": "Page not found. Check the URL or try using the search bar.",  "aside.note": "Note",  "aside.tip": "Tip",  "aside.caution": "Caution",  "aside.danger": "Danger",  "fileTree.directory": "Directory",  "builtWithStarlight.label": "Built with Starlight",  "heading.anchorLabel": "Section titled “{{title}}”"}
```

```json
{  "expressiveCode.copyButtonCopied": "Copied!",  "expressiveCode.copyButtonTooltip": "Copy to clipboard",  "expressiveCode.terminalWindowFallbackTitle": "Terminal window"}
```

```json
{  "pagefind.clear_search": "Clear",  "pagefind.load_more": "Load more results",  "pagefind.search_label": "Search this site",  "pagefind.filters_label": "Filters",  "pagefind.zero_results": "No results for [SEARCH_TERM]",  "pagefind.many_results": "[COUNT] results for [SEARCH_TERM]",  "pagefind.one_result": "[COUNT] result for [SEARCH_TERM]",  "pagefind.alt_search": "No results for [SEARCH_TERM]. Showing results for [DIFFERENT_TERM] instead",  "pagefind.search_suggestion": "No results for [SEARCH_TERM]. Try one of the following searches:",  "pagefind.searching": "Searching for [SEARCH_TERM]..."}
```

### Extiende el esquema de traducción <a id="extiende-el-esquema-de-traducción"></a>

Agrega claves personalizadas a los diccionarios de traducción de tu sitio estableciendo `extend` en las opciones de `i18nSchema()`.
En el siguiente ejemplo, una clave nueva, opcional `custom.label` se agrega a las claves predeterminadas:
*src/content.config.ts*

```js
import { defineCollection } from 'astro:content';import { z } from 'astro/zod';import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';import { docsSchema, i18nSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),  i18n: defineCollection({    loader: i18nLoader(),    schema: i18nSchema({      extend: z.object({        'custom.label': z.string().optional(),      }),    }),  }),};
```

Aprende más sobre los esquemas de colección de contenido en [“Definir un esquema de colección”](https://docs.astro.build/es/guides/content-collections/#definiendo-un-esquema-de-colecci%C3%B3n) en la documentación de Astro.
## Usar traducciones de UI <a id="usar-traducciones-de-ui"></a>

Puedes acceder a las [strings de UI integradas](/es/guides/i18n/#traduce-la-ui-de-starlight) de Starlight, así como a las cadenas de UI [definidas por el usuario](/es/guides/i18n/#extiende-el-esquema-de-traducci%C3%B3n) y [proporcionadas por plugins](/es/reference/plugins/#injecttranslations) a través de una API unificada impulsada por [i18next](https://www.i18next.com/).
Esto incluye soporte para funciones como [interpolación](https://www.i18next.com/translation-function/interpolation) y [pluralización](https://www.i18next.com/translation-function/plurals).
En componentes de Astro, esta API está disponible como parte del [objeto global `Astro`](https://docs.astro.build/es/reference/api-reference/#astrolocals) como `Astro.locals.t`:
*example.astro*

```text
<p dir={Astro.locals.t.dir()}>{Astro.locals.t('404.text')}</p>
```

También puedes usar la API en [endpoints](https://docs.astro.build/es/guides/endpoints/), donde el objeto `locals` está disponible como parte del [contexto del endpoint](https://docs.astro.build/es/reference/api-reference/#contextlocals):
*src/pages/404.ts*

```ts
export const GET = (context) => {  return new Response(context.locals.t('404.text'));};
```

En el contexto de un plugin de Starlight, puedes usar el helper [`useTranslations()`](/es/reference/plugins/#usetranslations) para acceder a esta API para un idioma específico.
Consulta la [referencia de plugins](/es/reference/plugins/) para obtener más información.
### Renderizar una string de UI <a id="renderizar-una-string-de-ui"></a>

Renderiza strings de UI utilizando la función `locals.t()`.
Esta es una instancia de la función `t()` de i18next, que toma una clave de cadena de UI como su primer argumento y devuelve la traducción correspondiente para el idioma actual.
Por ejemplo, dado un archivo de traducción personalizado con el siguiente contenido:
*src/content/i18n/en.json*

```json
{  "link.astro": "Astro documentation",  "link.astro.custom": "Astro documentation for {{feature}}"}
```

La primera string de UI se puede renderizar pasando `'link.astro'` a la función `t()`:
*src/components/Example.astro*

```text
<a href="https://docs.astro.build/">{Astro.locals.t('link.astro')}</a><!-- Renderiza: <a href="...">Astro documentation</a> -->
```

La segunda string de UI utiliza la [sintaxis de interpolación](https://www.i18next.com/translation-function/interpolation) de i18next para el marcador `{{feature}}`.
El valor de `feature` debe establecerse en un objeto de opciones pasado como segundo argumento a `t()`:
*src/components/Example.astro*

```text
<a href="https://docs.astro.build/es/guides/actions/">  {Astro.locals.t('link.astro.custom', { feature: 'Astro Actions' })}</a><!-- Renderiza: <a href="...">Astro documentation for Astro Actions</a> -->
```

Ver la [documentación de i18next](https://www.i18next.com/overview/api#t) para obtener más información sobre cómo usar la función `t()` con interpolación, formato y más.
### APIs avanzadas <a id="apis-avanzadas"></a>

#### `t.all()` <a id="tall"></a>

La función `locals.t.all()` devuelve un objeto que contiene todas las strings de UI disponibles para el idioma actual.
*src/components/Example.astro*

```text
---const allStrings = Astro.locals.t.all();//    ^//    {//      "skipLink.label": "Skip to content",//      "search.label": "Search",//      …//    }---
```

#### `t.exists()` <a id="texists"></a>

Para comprobar si una clave de traducción existe para un idioma, utiliza la función `locals.t.exists()` con la clave de traducción como primer argumento.
Pasa un segundo argumento opcional si necesitas comprobar si existe una traducción para un idioma específico.
*src/components/Example.astro*

```text
---const keyExists = Astro.locals.t.exists('a.key');//    ^ trueconst keyExistsInFrench = Astro.locals.t.exists('other.key', { lngs: ['fr'] });//    ^ false---
```

Ver la [referencia de `exists()` en la documentación de i18next](https://www.i18next.com/overview/api#exists) para obtener más información.
#### `t.dir()` <a id="tdir"></a>

La función `locals.t.dir()` devuelve la dirección del texto del idioma actual o de un idioma específico.
*src/components/Example.astro*

```text
---const currentDirection = Astro.locals.t.dir();//    ^//    'ltr'const arabicDirection = Astro.locals.t.dir('ar');//    ^//    'rtl'---
```

Ver la [referencia de `dir()` en la documentación de i18next](https://www.i18next.com/overview/api#dir) para obtener más información.
## Acceder al idioma actual <a id="acceder-al-idioma-actual"></a>

Puedes usar [`Astro.currentLocale`](https://docs.astro.build/es/reference/api-reference/#astrocurrentlocale) para leer el idioma actual en componentes `.astro`.
El siguiente ejemplo lee el idioma actual y lo utiliza con la función [`getRelativeLocaleUrl()`](https://docs.astro.build/es/reference/modules/astro-i18n/#getrelativelocaleurl) para generar un enlace a una página Acerca de en el idioma actual:
*src/components/AboutLink.astro*

```text
---import { getRelativeLocaleUrl } from 'astro:i18n';---
<a href={getRelativeLocaleUrl(Astro.currentLocale ?? 'en', 'about')}>Acerca</a>
```