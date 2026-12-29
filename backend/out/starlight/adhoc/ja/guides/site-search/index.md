---
title: サイト内検索 | Starlight
source_url: https://starlight.astro.build/ja/guides/site-search
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:39.540975Z'
content_hash: 8ff982d6d68ed1f5978e270050dfe60ed120d71a64926fe7156868b04b48fa6c
breadcrumbs: []
parent: null
order: 337
license: null
---

# サイト内検索 <a id="_top"></a>

Starlightサイトには、デフォルトで[Pagefind](https://pagefind.app/)による全文検索機能が組み込まれています。Pagefindは、静的サイト向けの高速で通信量が少ない検索ツールです。
検索機能を有効にするための設定は必要ありません。サイトをビルドしてデプロイすれば、サイトヘッダーの検索バーを使ってコンテンツを検索できます。
## 検索結果からコンテンツを隠す <a id="検索結果からコンテンツを隠す"></a>

### ページを除外する <a id="ページを除外する"></a>

検索インデックスからページを除外するには、ページのフロントマターに[`pagefind: false`](/ja/reference/frontmatter/#pagefind)を追加します。
*src/content/docs/not-indexed.md*

```md
---title: 検索結果から隠したいコンテンツpagefind: false---
```

### ページの一部を除外する <a id="ページの一部を除外する"></a>

Pagefindは、[`data-pagefind-ignore`](https://pagefind.app/docs/indexing/#removing-individual-elements-from-the-index)属性をもつ要素内のコンテンツを無視します。
以下の例では、最初の段落は検索結果に表示されますが、`<div>`の中身は表示されません。
*src/content/docs/partially-indexed.md*

```md
---title: 部分的にインデックスされるページ---
このテキストは検索で見つかります。
<div data-pagefind-ignore>
このテキストは検索結果から隠されます。
</div>
```

## その他の検索プロバイダ <a id="その他の検索プロバイダ"></a>

### Algolia DocSearch <a id="algolia-docsearch"></a>

[AlgoliaのDocSearchプログラム](https://docsearch.algolia.com/)にアクセスでき、Pagefindの代わりにそれを使いたい場合は、公式のStarlight DocSearchプラグインを使うことができます。
1. `@astrojs/starlight-docsearch`をインストールします。
[npm](#tab-panel-0-0)[pnpm](#tab-panel-0-1)[Yarn](#tab-panel-0-2)`npm install @astrojs/starlight-docsearch``pnpm add @astrojs/starlight-docsearch``yarn add @astrojs/starlight-docsearch`
2. `astro.config.mjs`でStarlightの[`plugins`](/ja/reference/configuration/#plugins)設定にDocSearchを追加し、Algoliaの`appId`、`apiKey`、`indices`を渡します。

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';import starlightDocSearch from '@astrojs/starlight-docsearch';
export default defineConfig({  integrations: [    starlight({      title: 'DocSearchを使ったサイト',      plugins: [        starlightDocSearch({          appId: 'YOUR_APP_ID',          apiKey: 'YOUR_SEARCH_API_KEY',          indices: ['YOUR_INDEX_NAME'],        }),      ],    }),  ],});
```

このように設定を更新すると、サイトの検索バーはデフォルトの検索モーダルではなく、Algoliaのモーダルを開きます。
#### DocSearchの設定 <a id="docsearchの設定"></a>

Starlight DocSearchプラグインでは、以下のインラインオプションによりDocSearchコンポーネントをカスタマイズできます。
- `indices`: 検索するAlgoliaのインデックスを設定します。各エントリーにはインデックス名か、`name`とオプションの`searchParameters`オブジェクトを持つオブジェクトを指定できます。`searchParameters`は、そのインデックスの[Algoliaの検索パラメータ](https://www.algolia.com/doc/api-reference/search-api-parameters/)をカスタマイズします。
- `maxResultsPerGroup`: 各検索グループに表示される結果の最大数を制限します。デフォルトは`5`です。
- `disableUserPersonalization`: DocSearchがユーザーの最近の検索やお気に入りをローカルストレージに保存しないようにします。デフォルトは`false`です。
- `insights`: Algolia Insightsプラグインを有効にし、DocSearchインデックスに検索イベントを送信します。デフォルトは`false`です。
- `askAi`: [Algolia Agent Studio](https://docsearch.algolia.com/docs/agent-studio/getting-started/)のエージェントのIDを指定して、Ask AIを有効にします。Ask AIのその他のオプションをカスタマイズするには、[「その他のDocSearchオプション」](#%E3%81%9D%E3%81%AE%E4%BB%96%E3%81%AEdocsearch%E3%82%AA%E3%83%97%E3%82%B7%E3%83%A7%E3%83%B3)を参照してください。

##### その他のDocSearchオプション <a id="その他のdocsearchオプション"></a>

`transformItems()`や`resultsFooterComponent()`などの関数オプションを含む、その他のオプションをDocSearchコンポーネントに渡すには、別の設定ファイルが必要です。
1. DocSearchの設定をエクスポートするTypeScriptファイルを作成します。

*src/config/docsearch.ts*

```ts
import type { DocSearchClientOptions } from '@astrojs/starlight-docsearch';
export default {  appId: 'YOUR_APP_ID',  apiKey: 'YOUR_SEARCH_API_KEY',  indices: ['YOUR_INDEX_NAME'],  getMissingResultsUrl({ query }) {    return `https://github.com/algolia/docsearch/issues/new?title=${encodeURIComponent(query)}`;  },  // ...} satisfies DocSearchClientOptions;
```
2. `astro.config.mjs`で、Starlight DocSearchプラグインに設定ファイルのパスを渡します。

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';import starlightDocSearch from '@astrojs/starlight-docsearch';
export default defineConfig({  integrations: [    starlight({      title: 'DocSearchを使ったサイト',      plugins: [        starlightDocSearch({          clientOptionsModule: './src/config/docsearch.ts',        }),      ],    }),  ],});
```

サポートされているすべてのオプションについては、[DocSearchのJavaScriptクライアントAPIリファレンス](https://docsearch.algolia.com/docs/packages/js/api-reference/)を参照してください。
#### DocSearch UIを翻訳する <a id="docsearch-uiを翻訳する"></a>

DocSearchはデフォルトで英語のUI文字列のみを提供しています。Starlightの組み込みの[国際化の仕組み](/ja/guides/i18n/#starlight%E3%81%AEui%E3%82%92%E7%BF%BB%E8%A8%B3%E3%81%99%E3%82%8B)を使って、モーダルのUIを翻訳できます。
1. `src/content.config.ts`で、Starlightの`i18n`コンテンツコレクション定義をDocSearchスキーマにより拡張します。

*src/content.config.ts*

```js
import { defineCollection } from 'astro:content';import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';import { docsSchema, i18nSchema } from '@astrojs/starlight/schema';import { docSearchI18nSchema } from '@astrojs/starlight-docsearch/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),  i18n: defineCollection({    loader: i18nLoader(),    schema: i18nSchema({ extend: docSearchI18nSchema() }),  }),};
```
2. `src/content/i18n/`のJSONファイルに翻訳を追加します。

Ask AIを有効にすると、DocSearchモーダルのプレースホルダーには、Starlightの[`search.label`UI文字列](/ja/guides/i18n/#starlight%E3%81%AEui%E3%82%92%E7%BF%BB%E8%A8%B3%E3%81%99%E3%82%8B)ではなく`Search docs or ask AI a question`が表示されます。これは`docsearch.searchBox.placeholderText`UI文字列を使って翻訳します。

> **DocSearchで使われる英語のデフォルト**

*src/content/i18n/en.json*

```json
{  "docsearch.searchBox.clearButtonTitle": "Clear",  "docsearch.searchBox.clearButtonAriaLabel": "Clear the query",  "docsearch.searchBox.closeButtonText": "Close",  "docsearch.searchBox.closeButtonAriaLabel": "Close",  "docsearch.searchBox.placeholderTextAskAi": "Ask another question...",  "docsearch.searchBox.placeholderTextAskAiStreaming": "Answering...",  "docsearch.searchBox.searchInputLabel": "Search",  "docsearch.searchBox.backToKeywordSearchButtonText": "Back to keyword search",  "docsearch.searchBox.backToKeywordSearchButtonAriaLabel": "Back to keyword search",  "docsearch.searchBox.newConversationPlaceholder": "Ask a question",  "docsearch.searchBox.conversationHistoryTitle": "My conversation history",  "docsearch.searchBox.startNewConversationText": "Start a new conversation",  "docsearch.searchBox.viewConversationHistoryText": "Conversation history",  "docsearch.searchBox.threadDepthErrorPlaceholder": "Conversation limit reached",
  "docsearch.startScreen.recentSearchesTitle": "Recently viewed docs",  "docsearch.startScreen.saveRecentSearchButtonTitle": "Pin this search",  "docsearch.startScreen.removeRecentSearchButtonTitle": "Remove this search from history",  "docsearch.startScreen.favoriteSearchesTitle": "Pinned",  "docsearch.startScreen.removeFavoriteSearchButtonTitle": "Remove this saved search",  "docsearch.startScreen.recentConversationsTitle": "Resume AI conversations",  "docsearch.startScreen.removeRecentConversationButtonTitle": "Remove this conversation from history",
  "docsearch.errorScreen.titleText": "Unable to fetch results",  "docsearch.errorScreen.helpText": "You might want to check your network connection.",
  "docsearch.footer.selectText": "Select",  "docsearch.footer.selectKeyAriaLabel": "Enter key",  "docsearch.footer.navigateText": "Navigate",  "docsearch.footer.navigateUpKeyAriaLabel": "Arrow up",  "docsearch.footer.navigateDownKeyAriaLabel": "Arrow down",  "docsearch.footer.closeText": "Close",  "docsearch.footer.closeKeyAriaLabel": "Escape key",  "docsearch.footer.submitQuestionText": "Submit question",  "docsearch.footer.backToSearchText": "Back to search",  "docsearch.footer.poweredByText": "Powered by",
  "docsearch.noResultsScreen.noResultsText": "No results found for",  "docsearch.noResultsScreen.suggestedQueryText": "Try searching for",  "docsearch.noResultsScreen.reportMissingResultsText": "Believe this query should return results?",  "docsearch.noResultsScreen.reportMissingResultsLinkText": "Let us know.",
  "docsearch.resultsScreen.askAiResultsTitle": "Ask AI Assistant",  "docsearch.resultsScreen.resultBadgeLabelText": "Category",  "docsearch.resultsScreen.recentConversationTimestampFallback": "A while ago",
  "docsearch.facets.defaultValueLabel": "All",  "docsearch.facets.facetMenuTriggerAriaLabel": "selected",  "docsearch.facets.clearAllLabel": "Clear all",  "docsearch.facets.facetsAriaLabel": "Search filters",  "docsearch.facets.selectedFacetsAriaLabel": "Selected search filters",  "docsearch.facets.clearFacetAriaLabel": "Clear filter:",
  "docsearch.askAiScreen.disclaimerText": "Answers are generated with AI which can make mistakes.",  "docsearch.askAiScreen.relatedSourcesText": "Source",  "docsearch.askAiScreen.relatedSourcesTextPlural": "Sources",  "docsearch.askAiScreen.thinkingText": "Thinking...",  "docsearch.askAiScreen.copyButtonText": "Copy",  "docsearch.askAiScreen.copyButtonCopiedText": "Copied!",  "docsearch.askAiScreen.copyButtonTitle": "Copy",  "docsearch.askAiScreen.likeButtonTitle": "Like",  "docsearch.askAiScreen.dislikeButtonTitle": "Dislike",  "docsearch.askAiScreen.thanksForFeedbackText": "Thanks for your feedback!",  "docsearch.askAiScreen.feedbackPanelTitle": "What went wrong? (optional)",  "docsearch.askAiScreen.feedbackDetailsPlaceholder": "Share some details...",  "docsearch.askAiScreen.feedbackSubmitButtonText": "Submit",  "docsearch.askAiScreen.feedbackTagIncorrect": "Incorrect or incomplete",  "docsearch.askAiScreen.feedbackTagNotWhatIAsked": "Not what I asked for",  "docsearch.askAiScreen.feedbackTagSlowOrBuggy": "Slow or buggy",  "docsearch.askAiScreen.feedbackTagStyleOrTone": "Style or tone",  "docsearch.askAiScreen.feedbackTagSafetyOrLegal": "Safety or legal concern",  "docsearch.askAiScreen.feedbackTagOther": "Other",  "docsearch.askAiScreen.duringToolCallText": "Searching...",  "docsearch.askAiScreen.afterToolCallText": "Searched for",  "docsearch.askAiScreen.stoppedStreamingText": "You stopped this response",  "docsearch.askAiScreen.errorTitleText": "Chat error",  "docsearch.askAiScreen.threadDepthExceededMessage": "This conversation is now closed to keep responses accurate.",  "docsearch.askAiScreen.startNewConversationButtonText": "Start a new conversation",  "docsearch.askAiScreen.suggestedPromptsTitleText": "Suggested prompts",  "docsearch.askAiScreen.preToolCallText": "Searching...",  "docsearch.askAiScreen.savedMemoryToolResultText": "Saved to memory",  "docsearch.askAiScreen.memoryToolResultText": "Used memory to enhance results",
  "docsearch.newConversation.newConversationTitle": "How can I help you today?",  "docsearch.newConversation.newConversationDescription": "I search through your documentation to help you find setup guides, feature details and troubleshooting tips, fast."}
```

### コミュニティ製の検索プロバイダ <a id="コミュニティ製の検索プロバイダ"></a>

[コミュニティ製プラグイン](/ja/resources/plugins/#%E3%82%B3%E3%83%9F%E3%83%A5%E3%83%8B%E3%83%86%E3%82%A3%E8%A3%BD%E3%83%97%E3%83%A9%E3%82%B0%E3%82%A4%E3%83%B3)により、Starlight組み込みのPagefind検索プロバイダの代替を利用することもできます。
#### Typesense DocSearch <a id="typesense-docsearch"></a>

[Starlight DocSearch Typesense](https://starlight-docsearch.typesense.org/)コミュニティプラグインは、[DocSearch](https://github.com/typesense/typesense-docsearch.js)インターフェースと[Typesense](https://typesense.org/)バックエンドを統合した、オープンソースでセルフホスト可能な代替手段を提供します。
プロジェクトでの使用方法については、Starlight DocSearch Typesenseドキュメントの[「Getting Started」](https://starlight-docsearch.typesense.org/getting-started/)ガイドを参照してください。