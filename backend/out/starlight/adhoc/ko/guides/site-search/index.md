---
title: 사이트 검색 | Starlight
source_url: https://starlight.astro.build/ko/guides/site-search
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:05.999499Z'
content_hash: 020f9254d3ca92c609249446b99400a12ea8f5ef3cdf7c00d9909222d4505dc5
breadcrumbs: []
parent: null
order: 373
license: null
---

# 사이트 검색 <a id="_top"></a>

기본적으로 Starlight 사이트에는 정적 사이트를 위한 빠르고 낮은 대역폭을 갖춘 검색 도구인 [Pagefind](https://pagefind.app/)에서 제공하는 전체 텍스트 검색이 포함되어 있습니다.
검색을 활성화하는 데 구성이 필요하지 않습니다. 사이트를 구축하고 배포한 다음, 사이트 헤더의 검색창을 사용하여 콘텐츠를 찾을 수 있습니다.
## 검색결과에서 콘텐츠 숨기기 <a id="검색결과에서-콘텐츠-숨기기"></a>

### 페이지 제외 <a id="페이지-제외"></a>

검색 색인에서 페이지를 제외하려면 페이지 프런트매터에 [`pagefind: false`](/ko/reference/frontmatter/#pagefind)를 추가하세요.
*src/content/docs/not-indexed.md*

```md
---title: 검색에서 숨길 콘텐츠pagefind: false---
```

### 페이지 일부 제외 <a id="페이지-일부-제외"></a>

Pagefind는 [`data-pagefind-ignore`](https://pagefind.app/docs/indexing/#removing-individual-elements-from-the-index) 속성이 있는 요소 내부의 콘텐츠를 무시합니다.
다음 예시에서 첫 번째 단락은 검색 결과에 표시되지만 `<div>`의 내용은 표시되지 않습니다.
*src/content/docs/partially-indexed.md*

```md
---title: 부분적으로 색인이 생성된 페이지---
이 텍스트는 검색을 통해 찾을 수 있습니다.
<div data-pagefind-ignore>
이 텍스트는 검색에서 숨겨집니다.
</div>
```

## 대체 검색 공급자 <a id="대체-검색-공급자"></a>

### Algolia DocSearch <a id="algolia-docsearch"></a>

[Algolia의 DocSearch 프로그램](https://docsearch.algolia.com/)에 대한 액세스 권한이 있고, 이를 Pagefind 대신 사용하려는 경우, 공식 Starlight DocSearch 플러그인을 사용할 수 있습니다.
1. `@astrojs/starlight-docsearch`를 설치합니다.
[npm](#tab-panel-0-0)[pnpm](#tab-panel-0-1)[Yarn](#tab-panel-0-2)`npm install @astrojs/starlight-docsearch``pnpm add @astrojs/starlight-docsearch``yarn add @astrojs/starlight-docsearch`
2. `astro.config.mjs` 파일의 Starlight [`plugins`](/ko/reference/configuration/#plugins) 구성에 DocSearch를 추가하고 Algolia `appId`, `apiKey`, `indices`를 전달합니다.

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';import starlightDocSearch from '@astrojs/starlight-docsearch';
export default defineConfig({  integrations: [    starlight({      title: 'DocSearch를 사용하는 사이트',      plugins: [        starlightDocSearch({          appId: 'YOUR_APP_ID',          apiKey: 'YOUR_SEARCH_API_KEY',          indices: ['YOUR_INDEX_NAME'],        }),      ],    }),  ],});
```

이 업데이트된 구성을 사용하면 사이트의 검색 창에서 기본 검색 모달 대신 Algolia 모달이 열립니다.
#### DocSearch 구성 <a id="docsearch-구성"></a>

Starlight DocSearch 플러그인은 다음과 같은 인라인 옵션을 통해 DocSearch 컴포넌트를 사용자 지정할 수 있습니다:
- `indices`: 검색할 Algolia 인덱스를 설정합니다. 각 항목은 인덱스 이름이거나, 해당 인덱스의 [Algolia Search Parameters](https://www.algolia.com/doc/api-reference/search-api-parameters/)를 사용자 정의하는 선택적 `searchParameters` 객체와 `name`을 포함하는 객체일 수 있습니다.
- `maxResultsPerGroup`: 각 검색 그룹에 표시되는 결과 수를 제한합니다. 기본값은 `5`입니다.
- `disableUserPersonalization`: DocSearch가 사용자의 최근 검색 및 즐겨찾기를 로컬 스토리지에 저장하지 못하도록 합니다. 기본값은 `false`입니다.
- `insights`: Algolia Insights 플러그인을 활성화하고 검색 이벤트를 DocSearch 인덱스로 보냅니다. 기본값은 `false`입니다.
- `askAi`: [Algolia Agent Studio](https://docsearch.algolia.com/docs/agent-studio/getting-started/) 에이전트의 ID를 사용하여 Ask AI를 활성화합니다. 다른 Ask AI 옵션을 사용자 정의하려면 [“추가 DocSearch 옵션”](#%EC%B6%94%EA%B0%80-docsearch-%EC%98%B5%EC%85%98)을 참조하세요.

##### 추가 DocSearch 옵션 <a id="추가-docsearch-옵션"></a>

`transformItems()` 또는 `resultsFooterComponent()`와 같은 함수 옵션을 포함하여 DocSearch 컴포넌트에 다른 옵션을 전달하려면 별도의 구성 파일이 필요합니다.
1. DocSearch 구성을 내보내는 TypeScript 파일을 만듭니다.

*src/config/docsearch.ts*

```ts
import type { DocSearchClientOptions } from '@astrojs/starlight-docsearch';
export default {  appId: 'YOUR_APP_ID',  apiKey: 'YOUR_SEARCH_API_KEY',  indices: ['YOUR_INDEX_NAME'],  getMissingResultsUrl({ query }) {    return `https://github.com/algolia/docsearch/issues/new?title=${encodeURIComponent(query)}`;  },  // ...} satisfies DocSearchClientOptions;
```
2. `astro.config.mjs`의 Starlight DocSearch 플러그인에 구성 파일 경로를 전달합니다.

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';import starlightDocSearch from '@astrojs/starlight-docsearch';
export default defineConfig({  integrations: [    starlight({      title: 'Site with DocSearch',      plugins: [        starlightDocSearch({          clientOptionsModule: './src/config/docsearch.ts',        }),      ],    }),  ],});
```

지원되는 모든 옵션은 [DocSearch JavaScript 클라이언트 API 참조](https://docsearch.algolia.com/docs/packages/js/api-reference/)를 확인하세요.
#### DocSearch UI 번역 <a id="docsearch-ui-번역"></a>

DocSearch는 기본적으로 영어 UI 문자열만 제공합니다.
Starlight에 내장된 [국제화 시스템](/ko/guides/i18n/#starlight-ui-%EB%B2%88%EC%97%AD)을 사용하여 모달 UI 번역을 추가하세요.
1. `src/content.config.ts` 파일의 DocSearch 스키마를 사용하여 Starlight의 `i18n` 콘텐츠 컬렉션 정의를 확장합니다.

*src/content.config.ts*

```js
import { defineCollection } from 'astro:content';import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';import { docsSchema, i18nSchema } from '@astrojs/starlight/schema';import { docSearchI18nSchema } from '@astrojs/starlight-docsearch/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),  i18n: defineCollection({    loader: i18nLoader(),    schema: i18nSchema({ extend: docSearchI18nSchema() }),  }),};
```
2. `src/content/i18n/` 디렉터리에 있는 JSON 파일에 번역을 추가하세요.

Ask AI가 활성화되면 DocSearch 모달의 자리 표시자에는 Starlight의 [`search.label` UI 문자열](/ko/guides/i18n/#starlight-ui-%EB%B2%88%EC%97%AD) 대신 `Search docs or ask AI a question`이 표시됩니다. `docsearch.searchBox.placeholderText` UI 문자열을 사용하여 번역하세요.

> **DocSearch에서 사용되는 영어 기본값**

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

### 커뮤니티 검색 공급자 <a id="커뮤니티-검색-공급자"></a>

[커뮤니티 플러그인](/ko/resources/plugins/#%EC%BB%A4%EB%AE%A4%EB%8B%88%ED%8B%B0-%ED%94%8C%EB%9F%AC%EA%B7%B8%EC%9D%B8)은 Starlight의 기본 Pagefind 검색 공급자에 대한 대안을 제공할 수도 있습니다.
#### Typesense DocSearch <a id="typesense-docsearch"></a>

[Starlight DocSearch Typesense](https://starlight-docsearch.typesense.org/) 커뮤니티 플러그인은 [DocSearch](https://github.com/typesense/typesense-docsearch.js) 인터페이스와 [Typesense](https://typesense.org/) 백엔드를 통합하는 자체 호스팅 가능한 오픈 소스 대안을 제공합니다.
프로젝트에서 사용하는 방법을 알아보려면 Starlight DocSearch Typesense 문서의 [“시작하기”](https://starlight-docsearch.typesense.org/getting-started/) 가이드를 참조하세요.