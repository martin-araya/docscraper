---
title: 国際化（i18n） | Starlight
source_url: https://starlight.astro.build/ja/guides/i18n
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:39.407359Z'
content_hash: f962f381d145013a1d06da874462f667a1c777a1d9dbc97d1769fa362d58521b
breadcrumbs: []
parent: null
order: 331
license: null
---

# 国際化（i18n） <a id="_top"></a>

Starlightは、ルーティング、フォールバックコンテンツ、右横書き（right-to-left、RTL）言語へのフルサポートなど、複数言語サイトを構築するための機能を組み込みで提供します。
## i18nの設定 <a id="i18nの設定"></a>

1. [`locales`](/ja/reference/configuration/#locales)と[`defaultLocale`](/ja/reference/configuration/#defaultlocale)をStarlightインテグレーションに渡すことで、サポートする言語についてStarlightに伝えます。

`defaultLocale`はフォールバックコンテンツとUIラベルに使用されるため、コンテンツを最初に書く可能性が最も高い言語、またはすでにコンテンツがある言語を選択してください。

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'My Docs',      // このサイトのデフォルト言語として英語を設定します。      defaultLocale: 'en',      locales: {        // 英語のドキュメントは`src/content/docs/en/`に置きます。        en: {          label: 'English',        },        // 簡体字中国語のドキュメントは`src/content/docs/zh-cn/`に置きます。        'zh-cn': {          label: '简体中文',          lang: 'zh-CN',        },        // アラビア語のドキュメントは`src/content/docs/ar/`に置きます。        ar: {          label: 'العربية',          dir: 'rtl',        },      },    }),  ],});
```
2. `src/content/docs/`に各言語のディレクトリを作成します。たとえば上で示した構成に対しては、以下のフォルダを作成します。
src/
content/
docs/
ar/…en/…zh-cn/…
3. これで各言語のディレクトリにコンテンツ用のファイルを追加できるようになりました。言語間でページを関連付けるために、同じページには同じファイル名を使用してください。フォールバックコンテンツや翻訳に関する通知など、Starlightのi18n機能をフル活用しましょう。
たとえば、`ar/index.md`と`en/index.md`は、アラビア語版と英語版のホームページをそれぞれ表わします。

より高度なi18nシナリオの場合、[Astroの`i18n`設定](https://docs.astro.build/ja/guides/internationalization/#configure-i18n-routing)オプションを使用した国際化の設定も可能です。
### ルートロケールを使用する <a id="ルートロケールを使用する"></a>

「ルート」ロケールを使用すると、パスにi18nプレフィックスを付けずにある言語を提供できます。たとえば英語をルートロケールとすると、英語のページパスは`/en/about`ではなく`/about`のようになります。
ルートロケールを設定するには、`locales`の`root`キーを使用します。ルートロケールがコンテンツのデフォルトロケールでもある場合は、`defaultLocale`を削除するか、`'root'`に設定します。
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'My Docs',      defaultLocale: 'root', // 任意      locales: {        root: {          label: 'English',          lang: 'en', // langはルートロケールに必要です        },        'zh-cn': {          label: '简体中文',          lang: 'zh-CN',        },      },    }),  ],});
```

`root`ロケールを使用する場合は、言語専用のフォルダではなく、`src/content/docs/`にその言語のページを直接保存します。たとえば上記の設定を使用した場合、英語と中国語のホームページ用ファイルは次のようになります。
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

#### 単一言語のサイト <a id="単一言語のサイト"></a>

デフォルトでは、Starlightは単一言語（英語）のサイトです。他の言語で単一言語のサイトを作成するには、その言語を`locales`において`root`に設定します。
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: '私のドキュメント',      locales: {        root: {          label: '简体中文',          lang: 'zh-CN',        },      },    }),  ],});
```

これにより、言語選択機能などの他の国際化機能は有効化せずに、Starlightのデフォルト言語を上書きできます。
## フォールバックコンテンツ <a id="フォールバックコンテンツ"></a>

Starlightは、すべての言語で同等のページが作成されることを想定しています。たとえば`en/about.md`ファイルがある場合、サポートする他の言語でもそれぞれ`about.md`を作成してください。これにより、まだ翻訳されていないページに対して、Starlightが自動的にフォールバックコンテンツを提供できるようになります。
ある言語の翻訳がまだである場合、Starlightはそのページのコンテンツを（`defaultLocale`で設定する）デフォルト言語で表示します。たとえば、概要（about）ページのフランス語版をまだ作成していない場合、デフォルト言語が英語であれば、`/fr/about`を訪れた人には未翻訳であるという通知とともに英語のコンテンツが表示されます。これにより、まずデフォルト言語にコンテンツを追加し、そして翻訳者が時間を掛けて徐々に翻訳していくことが可能となります。
## サイトタイトルを翻訳する <a id="サイトタイトルを翻訳する"></a>

デフォルトでは、Starlightはすべての言語で同じサイトタイトルを使用します。各ロケールのタイトルをカスタマイズする必要がある場合は、Starlightのオプションで[`title`](/ja/reference/configuration/#title%E5%BF%85%E9%A0%88)にオブジェクトを渡すことができます。
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'My Docs',      title: {        en: 'My Docs',        'zh-CN': '我的文档',      },      defaultLocale: 'en',      locales: {        en: { label: 'English' },        'zh-cn': { label: '简体中文', lang: 'zh-CN' },      },    }),  ],});
```

## StarlightのUIを翻訳する <a id="starlightのuiを翻訳する"></a>

Starlightでは、読者が選択した言語でサイト全体を体験できるように、翻訳されたコンテンツファイルをホストするだけでなく、デフォルトUIの文字列（たとえば目次に表示されている「目次」という見出し）も翻訳できるようになっています。
アイスランド語、アラビア語、イタリア語、インドネシア語、ウクライナ語、オランダ語、カタロニア語、ガリシア語、ギリシャ語、スウェーデン語、スペイン語、スロバキア語、タイ語、タジク語、チェコ語、デンマーク語、ドイツ語、トルコ語、ノルウェー語(ブークモール)、ハンガリー語、ヒンディー語、フィンランド語、フランス語、ベトナム語、ヘブライ語、ペルシア語、ポーランド語、ポルトガル語、マケドニア語、ラトビア語、ルーマニア語、ロシア語、英語、韓国語、中国語、中国語 (台湾)、日本語の翻訳済みUI文字列がすでに用意されていますが、[デフォルト言語をさらに追加するための貢献](https://github.com/withastro/starlight/blob/main/CONTRIBUTING.md)も歓迎します。
`i18n`データコレクションを使用すると、サポートしたい言語の翻訳を追加したり、デフォルトのラベルを上書きしたりできます。
1. 現状が未設定の場合は、`src/content.config.ts`で`i18n`データコレクションを設定します。

*src/content.config.ts*

```js
import { defineCollection } from 'astro:content';import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';import { docsSchema, i18nSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),  i18n: defineCollection({ loader: i18nLoader(), schema: i18nSchema() }),};
```
2. UI文字列を追加で翻訳したいロケールごとに、`src/content/i18n/`にJSONファイルを作成します。たとえば、以下ではアラビア語と簡体字中国語の翻訳ファイルを追加しています。
src/
content/
i18n/
ar.jsonzh-CN.json
3. 翻訳したいキーに対応する翻訳を、JSONファイルに追加します。キーは英語のままとし、値のみを翻訳します（例: `"search.label": "Buscar"`）。
以下は、Starlightが英語版のデフォルトとして使用している文字列です。

Starlightのコードブロックは、[Expressive Code](https://expressive-code.com/)ライブラリによって動作しています。`expressiveCode`キーを使用して、同じJSONファイルでUI文字列の翻訳について設定できます。

Starlightの検索モーダルは、[Pagefind](https://pagefind.app/)ライブラリによって動作しています。PagefindのUIの翻訳は、`pagefind`キーを使用して同じJSONファイルに設定できます。

```json
{  "skipLink.label": "Skip to content",  "search.label": "Search",  "search.ctrlKey": "Ctrl",  "search.cancelLabel": "Cancel",  "search.devWarning": "Search is only available in production builds. \nTry building and previewing the site to test it out locally.",  "themeSelect.accessibleLabel": "Select theme",  "themeSelect.dark": "Dark",  "themeSelect.light": "Light",  "themeSelect.auto": "Auto",  "languageSelect.accessibleLabel": "Select language",  "menuButton.accessibleLabel": "Menu",  "sidebarNav.accessibleLabel": "Main",  "tableOfContents.onThisPage": "On this page",  "tableOfContents.overview": "Overview",  "i18n.untranslatedContent": "This content is not available in your language yet.",  "page.editLink": "Edit page",  "page.lastUpdated": "Last updated:",  "page.previousLink": "Previous",  "page.nextLink": "Next",  "page.draft": "This content is a draft and will not be included in production builds.",  "404.text": "Page not found. Check the URL or try using the search bar.",  "aside.note": "Note",  "aside.tip": "Tip",  "aside.caution": "Caution",  "aside.danger": "Danger",  "fileTree.directory": "Directory",  "builtWithStarlight.label": "Built with Starlight",  "heading.anchorLabel": "Section titled “{{title}}”"}
```

```json
{  "expressiveCode.copyButtonCopied": "Copied!",  "expressiveCode.copyButtonTooltip": "Copy to clipboard",  "expressiveCode.terminalWindowFallbackTitle": "Terminal window"}
```

```json
{  "pagefind.clear_search": "Clear",  "pagefind.load_more": "Load more results",  "pagefind.search_label": "Search this site",  "pagefind.filters_label": "Filters",  "pagefind.zero_results": "No results for [SEARCH_TERM]",  "pagefind.many_results": "[COUNT] results for [SEARCH_TERM]",  "pagefind.one_result": "[COUNT] result for [SEARCH_TERM]",  "pagefind.alt_search": "No results for [SEARCH_TERM]. Showing results for [DIFFERENT_TERM] instead",  "pagefind.search_suggestion": "No results for [SEARCH_TERM]. Try one of the following searches:",  "pagefind.searching": "Searching for [SEARCH_TERM]..."}
```

### 翻訳スキーマを拡張する <a id="翻訳スキーマを拡張する"></a>

`i18nSchema()`オプションの`extend`を設定することで、サイトの翻訳辞書にカスタムキーを追加できます。以下の例では、オプションの`custom.label`キーが新たにデフォルトのキーに追加されています。
*src/content.config.ts*

```js
import { defineCollection } from 'astro:content';import { z } from 'astro/zod';import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';import { docsSchema, i18nSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),  i18n: defineCollection({    loader: i18nLoader(),    schema: i18nSchema({      extend: z.object({        'custom.label': z.string().optional(),      }),    }),  }),};
```

コンテンツコレクションのスキーマについて詳しくは、Astroドキュメントの[「コレクションスキーマの定義」](https://docs.astro.build/ja/guides/content-collections/#defining-the-collection-schema)を参照してください。
## UI翻訳を使用する <a id="ui翻訳を使用する"></a>

Starlightの[組み込みUI文字列](/ja/guides/i18n/#starlight%E3%81%AEui%E3%82%92%E7%BF%BB%E8%A8%B3%E3%81%99%E3%82%8B)、[ユーザー定義のUI文字列](/ja/guides/i18n/#%E7%BF%BB%E8%A8%B3%E3%82%B9%E3%82%AD%E3%83%BC%E3%83%9E%E3%82%92%E6%8B%A1%E5%BC%B5%E3%81%99%E3%82%8B)、および[プラグインが提供するUI文字列](/ja/reference/plugins/#injecttranslations)には、[i18next](https://www.i18next.com/)を利用した共通のAPIを通じてアクセスできます。この共通のAPIは、[文字列補間](https://www.i18next.com/translation-function/interpolation)や[複数形対応](https://www.i18next.com/translation-function/plurals)などの機能もサポートしています。
Astroコンポーネントにおいて、この共通のAPIは[グローバル`Astro`オブジェクト](https://docs.astro.build/ja/reference/api-reference/#locals)の一部として`Astro.locals.t`から利用できます。
*example.astro*

```text
<p dir={Astro.locals.t.dir()}>{Astro.locals.t('404.text')}</p>
```

[エンドポイント](https://docs.astro.build/ja/guides/endpoints/)でもこの共通のAPIを使用できます。`locals`オブジェクトは[エンドポイントコンテキスト](https://docs.astro.build/ja/reference/api-reference/#locals)の一部として利用できます。
*src/pages/404.ts*

```ts
export const GET = (context) => {  return new Response(context.locals.t('404.text'));};
```

Starlightプラグインのコンテキストでは、[`useTranslations()`](/ja/reference/plugins/#usetranslations)ヘルパーを使用して、特定の言語に対するこの共通のAPIにアクセスできます。詳しくは、[プラグインリファレンス](/ja/reference/plugins/)を参照してください。
### UI文字列をレンダリングする <a id="ui文字列をレンダリングする"></a>

`locals.t()`関数を使用してUI文字列をレンダリングします。これはi18nextの`t()`関数のインスタンスで、最初の引数としてUI文字列のキーを受け取り、現在の言語に対応する翻訳を返します。
たとえば、以下の内容のカスタム翻訳ファイルがあるとします。
*src/content/i18n/en.json*

```json
{  "link.astro": "Astro documentation",  "link.astro.custom": "Astro documentation for {{feature}}"}
```

最初のUI文字列は、`t()`関数に`'link.astro'`を渡すことでレンダリングできます。
*src/components/Example.astro*

```text
<a href="https://docs.astro.build/">{Astro.locals.t('link.astro')}</a><!-- レンダリング結果: <a href="...">Astro documentation</a> -->
```

2番目のUI文字列は、`{{feature}}`のプレースホルダーにi18nextの[補間構文](https://www.i18next.com/translation-function/interpolation)を使用しています。`feature`の値は、`t()`の第2引数として渡すオプションオブジェクトで設定する必要があります。
*src/components/Example.astro*

```text
<a href="https://docs.astro.build/en/guides/actions/">  {Astro.locals.t('link.astro.custom', { feature: 'Astro Actions' })}</a><!-- レンダリング結果: <a href="...">Astro documentation for Astro Actions</a> -->
```

補間やフォーマットなどの`t()`関数の使い方について詳しくは、[i18nextのドキュメント](https://www.i18next.com/overview/api#t)を参照してください。
### 高度なAPI <a id="高度なapi"></a>

#### `t.all()` <a id="tall"></a>

`locals.t.all()`関数は、現在のロケールで利用可能なすべてのUI文字列を含むオブジェクトを返します。
*src/components/Example.astro*

```text
---const allStrings = Astro.locals.t.all();//    ^//    {//      "skipLink.label": "Skip to content",//      "search.label": "Search",//      …//    }---
```

#### `t.exists()` <a id="texists"></a>

翻訳キーが存在するかどうかを確認するには、`locals.t.exists()`関数の最初の引数に翻訳キーを渡します。特定のロケールに対する翻訳が存在するかどうかを確認する必要がある場合は、オプションの第2引数を渡します。
*src/components/Example.astro*

```text
---const keyExists = Astro.locals.t.exists('a.key');//    ^ trueconst keyExistsInFrench = Astro.locals.t.exists('other.key', { lngs: ['fr'] });//    ^ false---
```

詳しくは、[i18nextドキュメントの`exists()`リファレンス](https://www.i18next.com/overview/api#exists)を参照してください。
#### `t.dir()` <a id="tdir"></a>

`locals.t.dir()`関数は、現在のロケールまたは指定したロケールのテキスト方向を返します。
*src/components/Example.astro*

```text
---const currentDirection = Astro.locals.t.dir();//    ^//    'ltr'const arabicDirection = Astro.locals.t.dir('ar');//    ^//    'rtl'---
```

詳しくは、[i18nextドキュメントの`dir()`リファレンス](https://www.i18next.com/overview/api#dir)を参照してください。
## 現在のロケールにアクセスする <a id="現在のロケールにアクセスする"></a>

`.astro`コンポーネントで現在のロケールを読み取るためには、[`Astro.currentLocale`](https://docs.astro.build/ja/reference/api-reference/#currentlocale)を使用できます。
以下の例では、現在のロケールを読み取り、[`getRelativeLocaleUrl()`](https://docs.astro.build/ja/reference/modules/astro-i18n/#getrelativelocaleurl)ヘルパーと組み合わせて、現在の言語での概要ページへのリンクを生成しています。
*src/components/AboutLink.astro*

```text
---import { getRelativeLocaleUrl } from 'astro:i18n';---
<a href={getRelativeLocaleUrl(Astro.currentLocale ?? 'en', 'about')}>About</a>
```