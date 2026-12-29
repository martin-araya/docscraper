---
title: Поиск по сайту | Starlight
source_url: https://starlight.astro.build/ru/guides/site-search
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:35.416584Z'
content_hash: 60734144e94194778755a1d9d1b6e4fbcdb96fda69fccd97010da8eea3a7d39d
breadcrumbs: []
parent: null
order: 492
license: null
---

# Поиск по сайту <a id="_top"></a>

По умолчанию сайты Starlight включают полнотекстовый поиск на основе [Pagefind](https://pagefind.app/), который является быстрым и не требующим большой пропускной способности инструментом поиска для статических сайтов.
Для включения поиска не требуется никакой настройки. Создайте и разверните свой сайт, а затем используйте строку поиска в шапке сайта для поиска контента.
## Скрытие содержимого из результатов поиска <a id="скрытие-содержимого-из-результатов-поиска"></a>

### Исключение страницы <a id="исключение-страницы"></a>

Чтобы исключить страницу из поискового индекса, добавьте [`pagefind: false`](/ru/reference/frontmatter/#pagefind) в метаданных страницы:
*src/content/docs/not-indexed.md*

```md
---title: Содержимое, которое нужно скрыть от поискаpagefind: false---
```

### Исключение части страницы <a id="исключение-части-страницы"></a>

Pagefind будет игнорировать содержимое внутри элемента с атрибутом [`data-pagefind-ignore`](https://pagefind.app/docs/indexing/#removing-individual-elements-from-the-index).
В следующем примере первый абзац будет отображаться в результатах поиска, а содержимое `<div>` — нет:
*src/content/docs/partially-indexed.md*

```md
---title: Частично проиндексированная страница---
Этот текст можно будет найти с помощью поиска.
<div data-pagefind-ignore>
Этот текст будет скрыт от поиска.
</div>
```

## Альтернативные поставщики услуг поиска <a id="альтернативные-поставщики-услуг-поиска"></a>

### Algolia DocSearch <a id="algolia-docsearch"></a>

Если у вас есть доступ к [программе DocSearch от Algolia](https://docsearch.algolia.com/) и вы хотите использовать её вместо Pagefind, вы можете воспользоваться официальным плагином Starlight DocSearch.
1. Установите `@astrojs/starlight-docsearch`:
[npm](#tab-panel-0-0)[pnpm](#tab-panel-0-1)[Yarn](#tab-panel-0-2)`npm install @astrojs/starlight-docsearch``pnpm add @astrojs/starlight-docsearch``yarn add @astrojs/starlight-docsearch`
2. Добавьте DocSearch в конфигурацию Starlight [`plugins`](/ru/reference/configuration/#plugins) в `astro.config.mjs` и передайте ему ваши Algolia `appId`, `apiKey` и `indexName`:

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';import starlightDocSearch from '@astrojs/starlight-docsearch';
export default defineConfig({  integrations: [    starlight({      title: 'Сайт с DocSearch',      plugins: [        starlightDocSearch({          appId: 'YOUR_APP_ID',          apiKey: 'YOUR_SEARCH_API_KEY',          indexName: 'YOUR_INDEX_NAME',        }),      ],    }),  ],});
```

С этой обновлённой конфигурацией строка поиска на вашем сайте теперь будет открывать модальное окно Algolia вместо стандартного модального окна поиска.
#### Конфигурация DocSearch <a id="конфигурация-docsearch"></a>

Плагин Starlight DocSearch поддерживает настройку компонента DocSearch с помощью следующих встроенных опций:
- `maxResultsPerGroup`: Ограничивает количество результатов, отображаемых для каждой группы поиска. По умолчанию `5`.
- `disableUserPersonalization`: Предотвращает сохранение недавних поисков и избранных элементов пользователя в локальном хранилище. По умолчанию `false`.
- `insights`: Включает плагин Algolia Insights и отправляет события поиска в ваш индекс DocSearch. По умолчанию `false`.
- `searchParameters`: Объект, настраивающий [параметры поиска Algolia](https://www.algolia.com/doc/api-reference/search-api-parameters/).

##### Дополнительные опции DocSearch <a id="дополнительные-опции-docsearch"></a>

Для передачи в компонент DocSearch параметров-функций, таких как `transformItems()` или `resultsFooterComponent()`, необходим отдельный файл конфигурации.
1. Создайте файл TypeScript, экспортирующий вашу конфигурацию DocSearch.

*src/config/docsearch.ts*

```ts
import type { DocSearchClientOptions } from '@astrojs/starlight-docsearch';
export default {  appId: 'YOUR_APP_ID',  apiKey: 'YOUR_SEARCH_API_KEY',  indexName: 'YOUR_INDEX_NAME',  getMissingResultsUrl({ query }) {    return `https://github.com/algolia/docsearch/issues/new?title=${encodeURIComponent(query)}`;  },  // ...} satisfies DocSearchClientOptions;
```
2. Передайте путь к вашему файлу конфигурации плагину Starlight DocSearch в `astro.config.mjs`.

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';import starlightDocSearch from '@astrojs/starlight-docsearch';
export default defineConfig({  integrations: [    starlight({      title: 'Сайт с DocSearch',      plugins: [        starlightDocSearch({          clientOptionsModule: './src/config/docsearch.ts',        }),      ],    }),  ],});
```

Смотрите [Документацию по API JavaScript-клиента DocSearch](https://docsearch.algolia.com/docs/api/), чтобы узнать все поддерживаемые параметры.
#### Перевод пользовательского интерфейса DocSearch <a id="перевод-пользовательского-интерфейса-docsearch"></a>

По умолчанию DocSearch предоставляет только английские строки пользовательского интерфейса.
Добавьте перевод модального пользовательского интерфейса для вашего языка, используя встроенную [систему интернационализации](/ru/guides/i18n/#%D0%BF%D0%B5%D1%80%D0%B5%D0%B2%D0%BE%D0%B4-%D0%B8%D0%BD%D1%82%D0%B5%D1%80%D1%84%D0%B5%D0%B9%D1%81%D0%B0-starlight) Starlight.
1. Расширьте определение коллекции контента Starlight `i18n` схемой DocSearch в файле `src/content.config.ts`:

*src/content.config.ts*

```js
import { defineCollection } from 'astro:content';import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';import { docsSchema, i18nSchema } from '@astrojs/starlight/schema';import { docSearchI18nSchema } from '@astrojs/starlight-docsearch/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),  i18n: defineCollection({    loader: i18nLoader(),    schema: i18nSchema({ extend: docSearchI18nSchema() }),  }),};
```
2. Добавьте переводы в JSON-файлы в `src/content/i18n/`.
Это английские значения по умолчанию, используемые DocSearch:

*src/content/i18n/en.json*

```json
{  "docsearch.searchBox.resetButtonTitle": "Clear the query",  "docsearch.searchBox.resetButtonAriaLabel": "Clear the query",  "docsearch.searchBox.cancelButtonText": "Cancel",  "docsearch.searchBox.cancelButtonAriaLabel": "Cancel",  "docsearch.searchBox.searchInputLabel": "Search",
  "docsearch.startScreen.recentSearchesTitle": "Recent",  "docsearch.startScreen.noRecentSearchesText": "No recent searches",  "docsearch.startScreen.saveRecentSearchButtonTitle": "Save this search",  "docsearch.startScreen.removeRecentSearchButtonTitle": "Remove this search from history",  "docsearch.startScreen.favoriteSearchesTitle": "Favorite",  "docsearch.startScreen.removeFavoriteSearchButtonTitle": "Remove this search from favorites",
  "docsearch.errorScreen.titleText": "Unable to fetch results",  "docsearch.errorScreen.helpText": "You might want to check your network connection.",
  "docsearch.footer.selectText": "to select",  "docsearch.footer.selectKeyAriaLabel": "Enter key",  "docsearch.footer.navigateText": "to navigate",  "docsearch.footer.navigateUpKeyAriaLabel": "Arrow up",  "docsearch.footer.navigateDownKeyAriaLabel": "Arrow down",  "docsearch.footer.closeText": "to close",  "docsearch.footer.closeKeyAriaLabel": "Escape key",  "docsearch.footer.searchByText": "Search by",
  "docsearch.noResultsScreen.noResultsText": "No results for",  "docsearch.noResultsScreen.suggestedQueryText": "Try searching for",  "docsearch.noResultsScreen.reportMissingResultsText": "Believe this query should return results?",  "docsearch.noResultsScreen.reportMissingResultsLinkText": "Let us know."}
```

### Поисковые провайдеры от сообщества <a id="поисковые-провайдеры-от-сообщества"></a>

[Плагины от сообщества](/ru/resources/plugins/#%D0%BF%D0%BB%D0%B0%D0%B3%D0%B8%D0%BD%D1%8B-%D0%BE%D1%82-%D1%81%D0%BE%D0%BE%D0%B1%D1%89%D0%B5%D1%81%D1%82%D0%B2%D0%B0) также могут предоставлять альтернативы встроенному поисковому провайдеру Pagefind от Starlight.
#### Typesense DocSearch <a id="typesense-docsearch"></a>

Плагин от сообщества [Starlight DocSearch Typesense](https://starlight-docsearch.typesense.org/) предоставляет полностью открытую альтернативу, которую можно развернуть на собственном сервере. Он интегрирует интерфейс [DocSearch](https://github.com/typesense/typesense-docsearch.js) с бэкендом [Typesense](https://typesense.org/).
См. руководство [«Getting Started»](https://starlight-docsearch.typesense.org/getting-started/) в документации Starlight DocSearch Typesense, чтобы узнать, как использовать его в вашем проекте.