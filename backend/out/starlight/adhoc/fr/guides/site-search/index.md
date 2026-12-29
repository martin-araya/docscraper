---
title: Recherche | Starlight
source_url: https://starlight.astro.build/fr/guides/site-search
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:56.447727Z'
content_hash: 6a91434010ef46a8dcdd01b0939d3c18a2f7eb33892fa21cf1d103d6ef2365cd
breadcrumbs: []
parent: null
order: 182
license: null
---

# Recherche <a id="_top"></a>

Par défaut, les sites utilisant Starlight incluent une recherche plein texte utilisant [Pagefind](https://pagefind.app/), un outil de recherche rapide et à faible bande passante pour sites statiques.
Aucune configuration n’est requise pour activer la recherche. Créez et déployez votre site, puis utilisez la barre de recherche dans l’en-tête du site pour trouver du contenu.
## Cacher du contenu dans les résultats de recherche <a id="cacher-du-contenu-dans-les-résultats-de-recherche"></a>

### Exclure une page <a id="exclure-une-page"></a>

Pour exclure une page de votre index de recherche, ajoutez [`pagefind: false`](/fr/reference/frontmatter/#pagefind) au frontmatter de la page :
*src/content/docs/sans-recherche.md*

```md
---title: Contenu à cacher de la recherchepagefind: false---
```

### Exclure une partie d’une page <a id="exclure-une-partie-dune-page"></a>

Pagefind ignorera le contenu à l’intérieur d’un élément avec l’attribut [`data-pagefind-ignore`](https://pagefind.app/docs/indexing/#removing-individual-elements-from-the-index).
Dans l’exemple suivant, le premier paragraphe s’affichera dans les résultats de recherche, mais le contenu de la `<div>` ne s’affichera pas :
*src/content/docs/resultats-partiels.md*

```md
---title: Page partiellement indexée---
Ce texte sera trouvable via la recherche.
<div data-pagefind-ignore>
Ce texte sera caché de la recherche.
</div>
```

## Système de recherche alternatif <a id="système-de-recherche-alternatif"></a>

### Algolia DocSearch <a id="algolia-docsearch"></a>

Si vous avez accès au [programme DocSearch d’Algolia](https://docsearch.algolia.com/) et que vous souhaitez l’utiliser à la place de Pagefind, vous pouvez utiliser le module d’extension officiel DocSearch de Starlight.
1. Installez `@astrojs/starlight-docsearch` :
[npm](#tab-panel-0-0)[pnpm](#tab-panel-0-1)[Yarn](#tab-panel-0-2)`npm install @astrojs/starlight-docsearch``pnpm add @astrojs/starlight-docsearch``yarn add @astrojs/starlight-docsearch`
2. Ajouter DocSearch à votre configuration [`plugins`](/fr/reference/configuration/#plugins) de Starlight dans le fichier `astro.config.mjs` et spécifiez vos `appId`, `apiKey` et `indexName` d’Algolia :

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';import starlightDocSearch from '@astrojs/starlight-docsearch';
export default defineConfig({  integrations: [    starlight({      title: 'Site avec DocSearch',      plugins: [        starlightDocSearch({          appId: 'VOTRE_APP_ID',          apiKey: 'VOTRE_CLE_API_DE_RECHERCHE',          indexName: 'VOTRE_NOM_D_INDEX',        }),      ],    }),  ],});
```

Avec cette configuration mise à jour, la barre de recherche de votre site ouvrira désormais une modale Algolia au lieu de celle par défaut.
#### Configuration de DocSearch <a id="configuration-de-docsearch"></a>

Le module d’extension DocSearch de Starlight prend en charge la personnalisation du composant DocSearch avec les options supplémentaires suivantes spécifiées dans la configuration du module d’extension :
- `maxRecentSearches`: Limite le nombre de résultats affichés pour chaque groupe de recherche. La valeur par défaut est `5`.
- `disableUserPersonalization`: Empêche DocSearch de sauvegarder les recherches récentes et favorites d’un utilisateur localement. La valeur par défaut est `false`.
- `insights`: Active le module d’extension Algolia Insights et envoie les événements liés à toute recherche à votre index DocSearch. La valeur par défaut est `false`.
- `searchParameters`: Un objet personnalisant les [paramètres de recherche Algolia](https://www.algolia.com/doc/api-reference/search-api-parameters/).

##### Options supplémentaires de DocSearch <a id="options-supplémentaires-de-docsearch"></a>

Un fichier de configuration distinct est requis pour passer des options de type fonction comme `transformItems()` ou `resultsFooterComponent()` au composant DocSearch.
1. Créez un fichier TypeScript exportant votre configuration DocSearch.

*src/config/docsearch.ts*

```ts
import type { DocSearchClientOptions } from '@astrojs/starlight-docsearch';
export default {  appId: 'VOTRE_APP_ID',  apiKey: 'VOTRE_CLE_API_DE_RECHERCHE',  indexName: 'VOTRE_NOM_D_INDEX',  getMissingResultsUrl({ query }) {    return `https://github.com/algolia/docsearch/issues/new?title=${query}`;  },  // ...} satisfies DocSearchClientOptions;
```
2. Utilisez le chemin vers votre fichier de configuration avec le module d’extension DocSearch de Starlight dans `astro.config.mjs`.

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';import starlightDocSearch from '@astrojs/starlight-docsearch';
export default defineConfig({  integrations: [    starlight({      title: 'Site avec DocSearch',      plugins: [        starlightDocSearch({          clientOptionsModule: './src/config/docsearch.ts',        }),      ],    }),  ],});
```

Consultez la [référence de l’API JavaScript client de DocSearch](https://docsearch.algolia.com/docs/api/) pour obtenir toutes les options prises en charge.
#### Traduire l’interface utilisateur de DocSearch <a id="traduire-linterface-utilisateur-de-docsearch"></a>

DocSearch fournit seulement des chaînes de l’interface utilisateur en anglais par défaut.
Ajoutez des traductions de l’interface utilisateur de la modale pour votre langue en utilisant le [système d’internationalisation](/fr/guides/i18n/#traduire-linterface-utilisateur-de-starlight) intégré à Starlight.
1. Étendez la définition de la collection de contenus `i18n` de Starlight avec le schéma DocSearch dans `src/content/config.ts` :

*src/content.config.ts*

```js
import { defineCollection } from 'astro:content';import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';import { docsSchema, i18nSchema } from '@astrojs/starlight/schema';import { docSearchI18nSchema } from '@astrojs/starlight-docsearch/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),  i18n: defineCollection({    loader: i18nLoader(),    schema: i18nSchema({ extend: docSearchI18nSchema() }),  }),};
```
2. Ajoutez des traductions à vos fichiers JSON dans `src/content/i18n/`.
Voici les valeurs par défaut en anglais utilisées par DocSearch :

*src/content/i18n/en.json*

```json
{  "docsearch.searchBox.resetButtonTitle": "Clear the query",  "docsearch.searchBox.resetButtonAriaLabel": "Clear the query",  "docsearch.searchBox.cancelButtonText": "Cancel",  "docsearch.searchBox.cancelButtonAriaLabel": "Cancel",  "docsearch.searchBox.searchInputLabel": "Search",
  "docsearch.startScreen.recentSearchesTitle": "Recent",  "docsearch.startScreen.noRecentSearchesText": "No recent searches",  "docsearch.startScreen.saveRecentSearchButtonTitle": "Save this search",  "docsearch.startScreen.removeRecentSearchButtonTitle": "Remove this search from history",  "docsearch.startScreen.favoriteSearchesTitle": "Favorite",  "docsearch.startScreen.removeFavoriteSearchButtonTitle": "Remove this search from favorites",
  "docsearch.errorScreen.titleText": "Unable to fetch results",  "docsearch.errorScreen.helpText": "You might want to check your network connection.",
  "docsearch.footer.selectText": "to select",  "docsearch.footer.selectKeyAriaLabel": "Enter key",  "docsearch.footer.navigateText": "to navigate",  "docsearch.footer.navigateUpKeyAriaLabel": "Arrow up",  "docsearch.footer.navigateDownKeyAriaLabel": "Arrow down",  "docsearch.footer.closeText": "to close",  "docsearch.footer.closeKeyAriaLabel": "Escape key",  "docsearch.footer.searchByText": "Search by",
  "docsearch.noResultsScreen.noResultsText": "No results for",  "docsearch.noResultsScreen.suggestedQueryText": "Try searching for",  "docsearch.noResultsScreen.reportMissingResultsText": "Believe this query should return results?",  "docsearch.noResultsScreen.reportMissingResultsLinkText": "Let us know."}
```

### Systèmes de recherche communautaires <a id="systèmes-de-recherche-communautaires"></a>

Les [modules d’extension communautaires](/fr/resources/plugins/#modules-dextension-communautaires) peuvent également fournir des alternatives au système de recherche Pagefind intégré à Starlight.
#### Typesense DocSearch <a id="typesense-docsearch"></a>

Le module d’extension communautaire [Starlight DocSearch Typesense](https://starlight-docsearch.typesense.org/) fournit une alternative open-source et auto-hébergeable qui intègre l’interface [DocSearch](https://github.com/typesense/typesense-docsearch.js) avec un backend [Typesense](https://typesense.org/).
Consultez le [guide de démarrage](https://starlight-docsearch.typesense.org/getting-started/) dans la documentation de Starlight DocSearch Typesense pour apprendre comment l’utiliser dans votre projet.