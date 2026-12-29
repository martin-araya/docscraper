---
title: Búsqueda en el sitio | Starlight
source_url: https://starlight.astro.build/es/guides/site-search
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:23.326534Z'
content_hash: 0346b30c7ddaef4d8b90525f10e9c779568b39181b953763a3bb706ab8b37a59
breadcrumbs: []
parent: null
order: 110
license: null
---

# Búsqueda en el sitio <a id="_top"></a>

Por defecto, los sitios de Starlight incluyen una búsqueda de texto completo impulsada por [Pagefind](https://pagefind.app/), que es una herramienta de búsqueda rápida y de bajo ancho de banda para sitios estáticos.
No es necesaria ninguna configuración para habilitar la búsqueda. Construye e implementa tu sitio, luego usa la barra de búsqueda en el encabezado del sitio para encontrar contenido.
## Ocultar contenido en los resultados de búsqueda <a id="ocultar-contenido-en-los-resultados-de-búsqueda"></a>

### Excluye una página <a id="excluye-una-página"></a>

Para excluir una página del índice de búsqueda, agrega [`pagefind: false`](/es/reference/frontmatter/#pagefind) al frontmatter de la página:
*src/content/docs/not-indexed.md*

```md
---title: Contenido para ocultar de la búsquedapagefind: false---
```

### Excluye parte de una página <a id="excluye-parte-de-una-página"></a>

Pagefind ignorará el contenido dentro de un elemento con el atributo [`data-pagefind-ignore`](https://pagefind.app/docs/indexing/#removing-individual-elements-from-the-index).
En el siguiente ejemplo, el primer párrafo se mostrará en los resultados de búsqueda, pero el contenido del `<div>` no:
*src/content/docs/partially-indexed.md*

```md
---title: Página parcialmente indexada---
Este texto será descubrible a través de la búsqueda.
<div data-pagefind-ignore>
Este texto estará oculto de la búsqueda.
</div>
```

## Proveedores de búsqueda alternativos <a id="proveedores-de-búsqueda-alternativos"></a>

### Algolia DocSearch <a id="algolia-docsearch"></a>

Si tienes acceso al [programa DocSearch de Algolia](https://docsearch.algolia.com/) y quieres usarlo en lugar de Pagefind, puedes usar el plugin oficial Starlight DocSearch.
1. Instala `@astrojs/starlight-docsearch`:
[npm](#tab-panel-0-0)[pnpm](#tab-panel-0-1)[Yarn](#tab-panel-0-2)`npm install @astrojs/starlight-docsearch``pnpm add @astrojs/starlight-docsearch``yarn add @astrojs/starlight-docsearch`
2. Agrega DocSearch a tu configuración de Starlight [`plugins`](/es/reference/configuration/#plugins) en `astro.config.mjs` y pásale tu `appId`, `apiKey` e `indexName` de Algolia:

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';import starlightDocSearch from '@astrojs/starlight-docsearch';
export default defineConfig({  integrations: [    starlight({     title: 'Sitio con DocSearch',      plugins: [        starlightDocSearch({         appId: 'TU_ID_DE_APP'         apiKey: 'TU_LLAVE_DE_API_DE_BÚSQUEDA'         indexName: 'TU_NOMBRE_DE_ÍNDICE',        }),      ],    }),  ],});
```

Con esta configuración actualizada, la barra de búsqueda de tu sitio ahora abrirá un modal de Algolia en lugar del modal de búsqueda predeterminado.
#### Traduciendo la UI de DocSearch <a id="traduciendo-la-ui-de-docsearch"></a>

DocSearch solo proporciona cadenas de UI en inglés de forma predeterminada.
Para agregar traducciones de la UI al modal en otros idiomas, usa el [sistema de internacionalización](/es/guides/i18n/#traduce-la-ui-de-starlight) incorporado de Starlight.
1. Extiende la definición de la colección de contenido `i18n` de Starlight con el esquema de DocSearch en `src/content/config.ts`:

*src/content/config.ts*

```js
import { defineCollection } from 'astro:content';import { docsSchema, i18nSchema } from '@astrojs/starlight/schema';import { docSearchI18nSchema } from '@astrojs/starlight-docsearch/schema';
export const collections = {  docs: defineCollection({ schema: docsSchema() }),  i18n: defineCollection({    type: 'data',    schema: i18nSchema({ extend: docSearchI18nSchema() }),  }),};
```
2. Agrega traducciones a tus archivos JSON en `src/content/i18n/`.
Estas son las predeterminadas en inglés que usa DocSearch:

*src/content/i18n/en.json*

```json
{  "docsearch.searchBox.resetButtonTitle": "Clear the query",  "docsearch.searchBox.resetButtonAriaLabel": "Clear the query",  "docsearch.searchBox.cancelButtonText": "Cancel",  "docsearch.searchBox.cancelButtonAriaLabel": "Cancel",  "docsearch.searchBox.searchInputLabel": "Search",
  "docsearch.startScreen.recentSearchesTitle": "Recent",  "docsearch.startScreen.noRecentSearchesText": "No recent searches",  "docsearch.startScreen.saveRecentSearchButtonTitle": "Save this search",  "docsearch.startScreen.removeRecentSearchButtonTitle": "Remove this search from history",  "docsearch.startScreen.favoriteSearchesTitle": "Favorite",  "docsearch.startScreen.removeFavoriteSearchButtonTitle": "Remove this search from favorites",
  "docsearch.errorScreen.titleText": "Unable to fetch results",  "docsearch.errorScreen.helpText": "You might want to check your network connection.",
  "docsearch.footer.selectText": "to select",  "docsearch.footer.selectKeyAriaLabel": "Enter key",  "docsearch.footer.navigateText": "to navigate",  "docsearch.footer.navigateUpKeyAriaLabel": "Arrow up",  "docsearch.footer.navigateDownKeyAriaLabel": "Arrow down",  "docsearch.footer.closeText": "to close",  "docsearch.footer.closeKeyAriaLabel": "Escape key",  "docsearch.footer.searchByText": "Search by",
  "docsearch.noResultsScreen.noResultsText": "No results for",  "docsearch.noResultsScreen.suggestedQueryText": "Try searching for",  "docsearch.noResultsScreen.reportMissingResultsText": "Believe this query should return results?",  "docsearch.noResultsScreen.reportMissingResultsLinkText": "Let us know."}
```