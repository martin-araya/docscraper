---
title: 全站搜索 | Starlight
source_url: https://starlight.astro.build/zh-cn/guides/site-search
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:31.231770Z'
content_hash: 4542e4fc64cee145d711932024f67df46f8bfb2ddbe5783692e0f68b6f089541
breadcrumbs: []
parent: null
order: 600
license: null
---

# 全站搜索 <a id="_top"></a>

默认情况下，Starlight 站点提供了基于 [Pagefind](https://pagefind.app/) 的全文搜索，它是一个为静态站点的快速且低带宽的搜索工具。
启用搜索不需要配置。构建并部署你的站点，然后使用网站顶部的搜索栏来查找内容。
## 从搜索结果中隐藏内容 <a id="从搜索结果中隐藏内容"></a>

### 排除一个页面 <a id="排除一个页面"></a>

要从搜索结果中排除一个页面，需要将 [`pagefind: false`](/zh-cn/reference/frontmatter/#pagefind) 添加到页面的 frontmatter 中：
*src/content/docs/不被索引.md*

```md
---title: 要从搜索结果中隐藏的内容pagefind: false---
```

### 排除页面中的一部分 <a id="排除页面中的一部分"></a>

Pagefind 会忽略带有 [`data-pagefind-ignore`](https://pagefind.app/docs/indexing/#removing-individual-elements-from-the-index) 属性的元素内的内容。
在下面的示例中，第一个段落将显示在搜索结果中，但 `<div>` 的内容不会：
*src/content/docs/部分索引.md*

```md
---title: 部分索引的页面---
这段文字会被搜索到。
<div data-pagefind-ignore>
这段文字不会被搜索到。
</div>
```

## 其他搜索供应商 <a id="其他搜索供应商"></a>

### Algolia DocSearch <a id="algolia-docsearch"></a>

如果你加入了 [Algolia 的 DocSearch 计划](https://docsearch.algolia.com/)并且想要用它来替代 Pagefind，你可以使用官方的 Starlight DocSearch 插件。
1. 安装 `@astrojs/starlight-docsearch`:
[npm](#tab-panel-0-0)[pnpm](#tab-panel-0-1)[Yarn](#tab-panel-0-2)`npm install @astrojs/starlight-docsearch``pnpm add @astrojs/starlight-docsearch``yarn add @astrojs/starlight-docsearch`
2. 把 DocSearch 加到 `astro.config.mjs` 里你的 Starlight [`plugins`](/zh-cn/reference/configuration/#plugins) 配置中，并传入你的 Algolia `appId`、`apiKey` 和 `indexName`：

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';import starlightDocSearch from '@astrojs/starlight-docsearch';
export default defineConfig({  integrations: [    starlight({      title: '使用 DocSearch 的网站',      plugins: [        starlightDocSearch({          appId: 'YOUR_APP_ID',          apiKey: 'YOUR_SEARCH_API_KEY',          indexName: 'YOUR_INDEX_NAME',        }),      ],    }),  ],});
```

像这样更新配置后，你站点上的搜索栏将会打开一个 Algolia 的模态框而不是默认的搜索模态框。
#### DocSearch 配置 <a id="docsearch-配置"></a>

Starlight DocSearch 插件支持通过下面这些内联的选项来自定义 DocSearch 组件：
- `maxResultsPerGroup`：限制每个搜索组所显示的结果数。默认值为 `5`。
- `disableUserPersonalization`：阻止 DocSearch 将用户的最近搜索和收藏夹保存到本地存储。默认值为 `false`。
- `insights`：启用 Algolia Insights 插件并将搜索事件发送到你的 DocSearch 索引。默认值为 `false`。
- `searchParameters`：一个可用于自定义 [Algolia 搜索参数](https://www.algolia.com/doc/api-reference/search-api-parameters/)的对象。

##### 其他 DocSearch 选项 <a id="其他-docsearch-选项"></a>

为了将函数选项（如 `transformItems()` 或 `resultsFooterComponent()`）传递给 DocSearch 组件，需要创建一个单独的配置文件。
1. 创建一个 TypeScript 文件，导出你的 DocSearch 配置。

*src/config/docsearch.ts*

```ts
import type { DocSearchClientOptions } from '@astrojs/starlight-docsearch';
export default {  appId: 'YOUR_APP_ID',  apiKey: 'YOUR_SEARCH_API_KEY',  indexName: 'YOUR_INDEX_NAME',  getMissingResultsUrl({ query }) {    return `https://github.com/algolia/docsearch/issues/new?title=${query}`;  },  // ...} satisfies DocSearchClientOptions;
```
2. 在 `astro.config.mjs` 中将你的配置文件路径传递给 Starlight DocSearch 插件。

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';import starlightDocSearch from '@astrojs/starlight-docsearch';
export default defineConfig({  integrations: [    starlight({      title: '使用 DocSearch 的网站',      plugins: [        starlightDocSearch({          clientOptionsModule: './src/config/docsearch.ts',        }),      ],    }),  ],});
```

请参阅 [DocSearch JavaScript 客户端 API 参考](https://docsearch.algolia.com/docs/api/) 以了解所有支持的选项。
#### 翻译 DocSearch UI <a id="翻译-docsearch-ui"></a>

DocSearch 默认只提供了英语 UI 文本。
使用 Starlight 内置的[国际化系统](/zh-cn/guides/i18n/#%E7%BF%BB%E8%AF%91-starlight-%E7%9A%84-ui)来添加你的语言的模态框 UI 的翻译。
1. 在 `src/content.config.ts` 中给 Starlight 的 `i18n` 内容集合定义添加 DocSearch schema：

*src/content.config.ts*

```js
import { defineCollection } from 'astro:content';import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';import { docsSchema, i18nSchema } from '@astrojs/starlight/schema';import { docSearchI18nSchema } from '@astrojs/starlight-docsearch/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),  i18n: defineCollection({    loader: i18nLoader(),    schema: i18nSchema({ extend: docSearchI18nSchema() }),  }),};
```
2. 在 `src/content/i18n/` 里的 JSON 文件中添加翻译。
这些是 DocSearch 使用的英文默认文本：

*src/content/i18n/en.json*

```json
{  "docsearch.searchBox.resetButtonTitle": "Clear the query",  "docsearch.searchBox.resetButtonAriaLabel": "Clear the query",  "docsearch.searchBox.cancelButtonText": "Cancel",  "docsearch.searchBox.cancelButtonAriaLabel": "Cancel",  "docsearch.searchBox.searchInputLabel": "Search",
  "docsearch.startScreen.recentSearchesTitle": "Recent",  "docsearch.startScreen.noRecentSearchesText": "No recent searches",  "docsearch.startScreen.saveRecentSearchButtonTitle": "Save this search",  "docsearch.startScreen.removeRecentSearchButtonTitle": "Remove this search from history",  "docsearch.startScreen.favoriteSearchesTitle": "Favorite",  "docsearch.startScreen.removeFavoriteSearchButtonTitle": "Remove this search from favorites",
  "docsearch.errorScreen.titleText": "Unable to fetch results",  "docsearch.errorScreen.helpText": "You might want to check your network connection.",
  "docsearch.footer.selectText": "to select",  "docsearch.footer.selectKeyAriaLabel": "Enter key",  "docsearch.footer.navigateText": "to navigate",  "docsearch.footer.navigateUpKeyAriaLabel": "Arrow up",  "docsearch.footer.navigateDownKeyAriaLabel": "Arrow down",  "docsearch.footer.closeText": "to close",  "docsearch.footer.closeKeyAriaLabel": "Escape key",  "docsearch.footer.searchByText": "Search by",
  "docsearch.noResultsScreen.noResultsText": "No results for",  "docsearch.noResultsScreen.suggestedQueryText": "Try searching for",  "docsearch.noResultsScreen.reportMissingResultsText": "Believe this query should return results?",  "docsearch.noResultsScreen.reportMissingResultsLinkText": "Let us know."}
```

### 社区搜索供应商 <a id="社区搜索供应商"></a>

[社区插件](/zh-cn/resources/plugins/#%E7%A4%BE%E5%8C%BA%E6%8F%92%E4%BB%B6) 也可以提供 Starlight 内置 Pagefind 搜索的替代方案。
#### Typesense DocSearch <a id="typesense-docsearch"></a>

[Starlight DocSearch Typesense](https://starlight-docsearch.typesense.org/) 社区插件提供了一个开源且可自托管的替代方案，它将 [DocSearch](https://github.com/typesense/typesense-docsearch.js) 界面与 [Typesense](https://typesense.org/) 后端集成在一起。
请参阅 Starlight DocSearch Typesense 文档中的 [“快速开始”](https://starlight-docsearch.typesense.org/getting-started/) 指南，了解如何在你的项目中使用它。