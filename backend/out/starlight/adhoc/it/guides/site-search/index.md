---
title: Site Search | Starlight
source_url: https://starlight.astro.build/it/guides/site-search
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:19.361904Z'
content_hash: 859cd50ecb5bd4610bf2861007cab8853e6e4e3a809f2915c11bf5a3486d2a99
breadcrumbs: []
parent: null
order: 301
license: null
---

# Site Search <a id="_top"></a>

Questi contenuti non sono ancora disponibili nella tua lingua.
By default, Starlight sites include full-text search powered by [Pagefind](https://pagefind.app/), which is a fast and low-bandwidth search tool for static sites.
No configuration is required to enable search. Build and deploy your site, then use the search bar in the site header to find content.
## Hide content in search results <a id="hide-content-in-search-results"></a>

### Exclude a page <a id="exclude-a-page"></a>

To exclude a page from your search index, add [`pagefind: false`](/reference/frontmatter/#pagefind) to the page’s frontmatter:
*src/content/docs/not-indexed.md*

```md
---title: Content to hide from searchpagefind: false---
```

### Exclude part of a page <a id="exclude-part-of-a-page"></a>

Pagefind will ignore content inside an element with the [`data-pagefind-ignore`](https://pagefind.app/docs/indexing/#removing-individual-elements-from-the-index) attribute.
In the following example, the first paragraph will display in search results, but the contents of the `<div>` will not:
*src/content/docs/partially-indexed.md*

```md
---title: Partially indexed page---
This text will be discoverable via search.
<div data-pagefind-ignore>
This text will be hidden from search.
</div>
```

## Alternative search providers <a id="alternative-search-providers"></a>

### Algolia DocSearch <a id="algolia-docsearch"></a>

If you have access to [Algolia’s DocSearch program](https://docsearch.algolia.com/) and want to use it instead of Pagefind, you can use the official Starlight DocSearch plugin.
1. Install `@astrojs/starlight-docsearch`:
[npm](#tab-panel-0-0)[pnpm](#tab-panel-0-1)[Yarn](#tab-panel-0-2)`npm install @astrojs/starlight-docsearch``pnpm add @astrojs/starlight-docsearch``yarn add @astrojs/starlight-docsearch`
2. Add DocSearch to your Starlight [`plugins`](/reference/configuration/#plugins) config in `astro.config.mjs` and pass it your Algolia `appId`, `apiKey`, and `indices`:

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';import starlightDocSearch from '@astrojs/starlight-docsearch';
export default defineConfig({  integrations: [    starlight({      title: 'Site with DocSearch',      plugins: [        starlightDocSearch({          appId: 'YOUR_APP_ID',          apiKey: 'YOUR_SEARCH_API_KEY',          indices: ['YOUR_INDEX_NAME'],        }),      ],    }),  ],});
```

With this updated configuration, the search bar on your site will now open an Algolia modal instead of the default search modal.
#### DocSearch configuration <a id="docsearch-configuration"></a>

The Starlight DocSearch plugin supports customizing the DocSearch component with the following inline options:
- `indices`: Set the Algolia indices to search. Each entry can be either an index name or an object with a `name` and an optional `searchParameters` object customizing the [Algolia Search Parameters](https://www.algolia.com/doc/api-reference/search-api-parameters/) for that index.
- `maxResultsPerGroup`: Limit the number of results displayed for each search group. Default is `5`.
- `disableUserPersonalization`: Prevent DocSearch from saving a user’s recent searches and favorites to local storage. Default is `false`.
- `insights`: Enable the Algolia Insights plugin and send search events to your DocSearch index. Default is `false`.
- `askAi`: Enable Ask AI using the ID of your [Algolia Agent Studio](https://docsearch.algolia.com/docs/agent-studio/getting-started/) agent. See [“Additional DocSearch options”](#additional-docsearch-options) to customize other Ask AI options.

##### Additional DocSearch options <a id="additional-docsearch-options"></a>

A separate configuration file is required to pass other options to the DocSearch component, including function options like `transformItems()` or `resultsFooterComponent()`.
1. Create a TypeScript file exporting your DocSearch configuration.

*src/config/docsearch.ts*

```ts
import type { DocSearchClientOptions } from '@astrojs/starlight-docsearch';
export default {  appId: 'YOUR_APP_ID',  apiKey: 'YOUR_SEARCH_API_KEY',  indices: ['YOUR_INDEX_NAME'],  getMissingResultsUrl({ query }) {    return `https://github.com/algolia/docsearch/issues/new?title=${encodeURIComponent(query)}`;  },  // ...} satisfies DocSearchClientOptions;
```
2. Pass the path to your configuration file to the Starlight DocSearch plugin in `astro.config.mjs`.

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';import starlightDocSearch from '@astrojs/starlight-docsearch';
export default defineConfig({  integrations: [    starlight({      title: 'Site with DocSearch',      plugins: [        starlightDocSearch({          clientOptionsModule: './src/config/docsearch.ts',        }),      ],    }),  ],});
```

See the [DocSearch JavaScript client API Reference](https://docsearch.algolia.com/docs/packages/js/api-reference/) for all supported options.
#### Translating the DocSearch UI <a id="translating-the-docsearch-ui"></a>

DocSearch only provides English UI strings by default.
Add translations of the modal UI for your language using Starlight’s built-in [internationalization system](/guides/i18n/#translate-starlights-ui).
1. Extend Starlight’s `i18n` content collection definition with the DocSearch schema in `src/content.config.ts`:

*src/content.config.ts*

```js
import { defineCollection } from 'astro:content';import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';import { docsSchema, i18nSchema } from '@astrojs/starlight/schema';import { docSearchI18nSchema } from '@astrojs/starlight-docsearch/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),  i18n: defineCollection({    loader: i18nLoader(),    schema: i18nSchema({ extend: docSearchI18nSchema() }),  }),};
```
2. Add translations to your JSON files in `src/content/i18n/`.

When Ask AI is enabled, the placeholder in the DocSearch modal shows `Search docs or ask AI a question` instead of Starlight’s [`search.label` UI string](/guides/i18n/#translate-starlights-ui). Translate it using the `docsearch.searchBox.placeholderText` UI string.

> **English defaults used by DocSearch**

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

### Community search providers <a id="community-search-providers"></a>

[Community plugins](/resources/plugins/#community-plugins) can also provide alternatives to Starlight’s built-in Pagefind search provider.
#### Typesense DocSearch <a id="typesense-docsearch"></a>

The [Starlight DocSearch Typesense](https://starlight-docsearch.typesense.org/) community plugin provides an open-source and self-hostable alternative that integrates the [DocSearch](https://github.com/typesense/typesense-docsearch.js) interface with a [Typesense](https://typesense.org/) backend.
See the [“Getting Started”](https://starlight-docsearch.typesense.org/getting-started/) guide in the Starlight DocSearch Typesense documentation to learn how to use it in your project.