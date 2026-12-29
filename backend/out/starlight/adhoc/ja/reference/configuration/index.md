---
title: 設定方法 | Starlight
source_url: https://starlight.astro.build/ja/reference/configuration
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:49.824485Z'
content_hash: 0d485b6d1ce27c253f3df56b93f2224ec7879bb760c97cda4a980699036b1256
breadcrumbs: []
parent: null
order: 339
license: null
---

# 設定方法 <a id="_top"></a>

## `starlight`インテグレーションの設定 <a id="starlightインテグレーションの設定"></a>

Starlightは[Astro](https://astro.build)ウェブフレームワークの上に構築されたインテグレーションです。`astro.config.mjs`設定ファイル内でプロジェクトの設定をおこないます。
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: '私の楽しいドキュメントサイト',    }),  ],});
```

以下のオプションを`starlight`インテグレーションに設定できます。
### `title`（必須） <a id="title必須"></a>

**type:** `string | Record<string, string>`
ウェブサイトのタイトルを設定します。メタデータとブラウザのタブのタイトルに使用されます。
文字列を設定できますが、多言語サイトの場合は、異なるロケールごとの値をもつオブジェクトも使用できます。オブジェクト形式を使用する場合、キーはBCP-47タグ（`en`、`ar`、`zh-CN`など）である必要があります。
```ts
starlight({  title: {    en: 'My delightful docs site',    de: 'Meine bezaubernde Dokumentationsseite',  },});
```

### `description` <a id="description"></a>

**type:** `string`
ウェブサイトの説明を設定します。`description`がページのフロントマターに設定されていない場合、`<meta name="description">`タグで検索エンジンに共有するメタデータとして使用されます。
### `logo` <a id="logo"></a>

**type:** [`LogoConfig`](#logoconfig)
ナビゲーションバーにサイトタイトルと並べて、またはその代わりとして表示するロゴ画像を設定します。単一の`src`プロパティを設定するか、`light`と`dark`用に別々の画像ソースを設定できます。
```js
starlight({  logo: {    src: './src/assets/my-logo.svg',  },});
```

#### `LogoConfig` <a id="logoconfig"></a>

```ts
type LogoConfig = { alt?: string; replacesTitle?: boolean } & (  | { src: string }  | { light: string; dark: string });
```

### `tableOfContents` <a id="tableofcontents"></a>

**type:** `false | { minHeadingLevel?: number; maxHeadingLevel?: number }`  

**default:** `{ minHeadingLevel: 2, maxHeadingLevel: 3 }`
各ページの右側に表示される目次を設定します。デフォルトでは、`<h2>`と`<h3>`の見出しがこの目次に含まれます。
### `editLink` <a id="editlink"></a>

**type:** `{ baseUrl: string }`
`editLink.baseUrl`を設定すると、「ページを編集」リンクが有効になります。最終的なリンクは、`editLink.baseUrl` + 現在のページのパスになります。たとえば、GitHubの`withastro/starlight`リポジトリのページを編集するには以下のようにします。
```js
starlight({  editLink: {    baseUrl: 'https://github.com/withastro/starlight/edit/main/',  },});
```

この設定により、`/introduction`ページには`https://github.com/withastro/starlight/edit/main/src/content/docs/introduction.md`を指す編集リンクが表示されます。
### `sidebar` <a id="sidebar"></a>

**type:** [`SidebarItem[]`](#sidebaritem)
サイトのサイドバーのナビゲーション項目を設定します。
サイドバーはリンク、リンクのグループ、および自動生成されたエントリの配列です。サイドバー項目は、以下のプロパティのいずれかを使用して定義します。
- `link` — 特定のURL、たとえば`'/home'`や`'https://example.com'`などへの単一のリンク。リンクには`label`も必要です。
- `slug` — たとえば`'guides/getting-started'`など、内部ページへの参照。デフォルトでは、リンク先のページのタイトルがラベルとして使用されます。
- `items` — サイドバーの複数のリンク、サブグループ、および自動生成されたエントリを含む配列。グループには`label`も必要です。
- `autogenerate` — リンクとサブグループを自動的に生成するために、ドキュメントのディレクトリを指定するオブジェクト。自動生成されたエントリは、グループの`items`配列内に配置できます。

内部リンクは、`slug`プロパティをもつオブジェクトの代わりに文字列として指定することもできます。
```js
starlight({  sidebar: [    // 「ホーム」というラベルのついた単一のリンク。    { label: 'ホーム', link: '/' },    // 4つのリンクを含む、「ここから始める」というラベルのついたグループ。    {      label: 'ここから始める',      items: [        // 内部リンクに`slug`を使用する。        { slug: 'intro' },        { slug: 'installation' },        // 内部リンクのための省略形を使用する。        'tutorial',        'next-steps',      ],    },    // referenceディレクトリのすべてのページにリンクするグループ。    {      label: 'リファレンス',      items: [{ autogenerate: { directory: 'reference' } }],    },  ],});
```

#### 並び順 <a id="並び順"></a>

自動生成されたサイドバーグループは、ファイル名のアルファベット順に並べ替えられます。たとえば、`astro.md`から生成されたページは、`starlight.md`というページの上に表示されます。
#### グループの折りたたみ <a id="グループの折りたたみ"></a>

リンクのグループはデフォルトで展開されます。`collapsed`プロパティを`true`に設定して、この動作を変更できます。
自動生成されたサブグループもデフォルトで展開されます。`autogenerate.collapsed`プロパティを設定して、これらを折りたたむことができます。
```js
sidebar: [  // 折りたたまれたリンクのグループ。  {    label: '折りたたまれたリンク',    collapsed: true,    items: ['intro', 'next-steps'],  },  // 自動生成される折りたたまれたサブグループを含む展開されたグループ。  {    label: '参照',    items: [      {        autogenerate: {          directory: 'reference',          collapsed: true,        },      },    ],  },],
```

#### ラベルの翻訳 <a id="ラベルの翻訳"></a>

多言語対応が必要なサイトの場合、各項目の`label`はデフォルトのロケールのものとみなされます。サポート対象の言語のラベルを提供するには、`translations`プロパティを設定します。
```js
sidebar: [  // ブラジルポルトガル語に翻訳されたラベルをもつサイドバーの例。  {    label: 'ここから始める',    translations: { 'pt-BR': 'Comece Aqui' },    items: [      {        label: '開始する',        translations: { 'pt-BR': 'Introdução' },        link: '/getting-started',      },      {        label: 'プロジェクトの構造',        translations: { 'pt-BR': 'Estrutura de Projetos' },        link: '/structure',      },    ],  },],
```

#### `SidebarItem` <a id="sidebaritem"></a>

```ts
type SidebarItem =  | string  | ({      translations?: Record<string, string>;      badge?: string | BadgeConfig;    } & (      | {          // リンク          link: string;          label: string;          attrs?: Record<string, string | number | boolean | undefined>;        }      | {          // 内部リンク          slug: string;          label?: string;          attrs?: Record<string, string | number | boolean | undefined>;        }      | {          // リンクのグループ          label: string;          items: SidebarItem[];          collapsed?: boolean;        }    ))  | {      // 自動生成されたリンクとサブグループ      autogenerate: {        directory: string;        collapsed?: boolean;        attrs?: Record<string, string | number | boolean | undefined>;      };    };
```

#### `BadgeConfig` <a id="badgeconfig"></a>

```ts
interface BadgeConfig {  text: string;  variant?: 'note' | 'tip' | 'caution' | 'danger' | 'success' | 'default';  class?: string;}
```

### `locales` <a id="locales"></a>

**type:** `{ [dir: string]: LocaleConfig }`
[サイトの国際化（i18n）をおこなうには](/ja/guides/i18n/)、サポート対象の`locales`を設定します。
各エントリは、その言語のファイルが保存されているディレクトリ名をキーとして使用する必要があります。
```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'My Site',      // このサイトのデフォルト言語を英語に設定します。      defaultLocale: 'en',      locales: {        // 英語のドキュメントは`src/content/docs/en/`にあります。        en: {          label: 'English',        },        // 簡体字中国語のドキュメントは`src/content/docs/zh-cn/`にあります。        'zh-cn': {          label: '简体中文',          lang: 'zh-CN',        },        // アラビア語のドキュメントは`src/content/docs/ar/`にあります。        ar: {          label: 'العربية',          dir: 'rtl',        },      },    }),  ],});
```

#### `LocaleConfig` <a id="localeconfig"></a>

```ts
interface LocaleConfig {  label: string;  lang?: string;  dir?: 'ltr' | 'rtl';}
```

各ロケールに対し以下のオプションを設定できます。
##### `label`（必須） <a id="label必須"></a>

**type:** `string`
たとえば言語の切替機能などでユーザーに表示する、この言語を表わすラベルです。ほとんどの場合、このラベルは、その言語を使用するユーザーが読みたいと思う言語の名前にすることが望ましいでしょう。たとえば、`"English"`、`"العربية"`、`"简体中文"`などです。
##### `lang` <a id="lang"></a>

**type:** `string`
この言語のBCP-47タグです。たとえば`"en"`、`"ar"`、`"zh-CN"`などです。設定されていない場合、デフォルトでは言語のディレクトリ名が使用されます。`"pt-BR"`や`"en-US"`のように地域タグが含まれる言語タグは、その地域専用の翻訳が見つからない場合、ベース言語の組み込みUI翻訳が使用されます。
##### `dir` <a id="dir"></a>

**type:** `'ltr' | 'rtl'`
この言語を記述する方向です。左から右へ（デフォルト）は`"ltr"`を、右から左へは`"rtl"`を設定します。
#### ルートロケール <a id="ルートロケール"></a>

`root`ロケールを設定することで、`/lang/`ディレクトリなしでデフォルト言語を提供できます。
```js
starlight({  locales: {    root: {      label: 'English',      lang: 'en',    },    fr: {      label: 'Français',    },  },});
```

この設定により、たとえば`/getting-started/`を英語のルートとし、対応するフランス語のページを`/fr/getting-started/`として提供することができます。
### `defaultLocale` <a id="defaultlocale"></a>

**type:** `string`
このサイトのデフォルト言語を設定します。この値は、[`locales`](#locales)オブジェクトのキーのいずれかと一致する必要があります。（デフォルト言語が[ルートロケール](#%E3%83%AB%E3%83%BC%E3%83%88%E3%83%AD%E3%82%B1%E3%83%BC%E3%83%AB)の場合は、この設定をスキップできます。）
翻訳がない場合には、デフォルトロケールがフォールバックコンテンツとして使用されます。
### `social` <a id="social"></a>

**type:** `Array<{ label: string; icon: StarlightIcon; href: string }>`
このサイトのソーシャルメディアアカウントに関する任意の項目です。各エントリは、サイトヘッダーにアイコンリンクとして表示されます。
```js
starlight({  social: [    { icon: 'codeberg', label: 'Codeberg', href: 'https://codeberg.org/knut' },    { icon: 'discord', label: 'Discord', href: 'https://astro.build/chat' },    { icon: 'github', label: 'GitHub', href: 'https://github.com/withastro' },    { icon: 'gitlab', label: 'GitLab', href: 'https://gitlab.com/delucis' },    { icon: 'mastodon', label: 'Mastodon', href: 'https://m.webtoo.ls/@astro' },  ],}),
```

### `customCss` <a id="customcss"></a>

**type:** `string[]`
Starlightサイトの見た目をカスタマイズするためのCSSファイルを設定します。
プロジェクトのルートからの相対パスで指定したローカルのCSSファイル（`'./src/custom.css'`など）と、npmモジュールとしてインストールしたCSS（`'@fontsource/roboto'`など）に対応しています。
```js
starlight({  customCss: ['./src/custom-styles.css', '@fontsource/roboto'],});
```

### `markdown` <a id="markdown"></a>

**type:** `{ headingLinks?: boolean; processedDirs?: string[] }`  

**default:** `{ headingLinks: true, processedDirs: [] }`
StarlightのMarkdown処理を設定します。
#### `headingLinks` <a id="headinglinks"></a>

**type:** `boolean`  

**default:** `true`
見出しにクリック可能なアンカーリンクを付けてレンダリングするかどうかを制御します。
```js
starlight({  markdown: {    // Starlightのクリック可能な見出しアンカーリンクを無効にする。    headingLinks: false,  },}),
```

#### `processedDirs` <a id="processeddirs"></a>

**type:** `string[]`  

**default:** `[]`
StarlightのMarkdownパイプラインで処理される追加のディレクトリを定義します。デフォルトでは、Starlightの[`docsLoader()`](/ja/reference/configuration/#docsloader)を使用して読み込まれたMarkdownおよびMDXコンテンツのみが処理されます。プロジェクトのルートからの相対パスでローカルディレクトリを指定できます（例: `'./src/data/comments/'`）。
Starlightの処理には、[クリック可能な見出しアンカーリンク](#headinglinks)、[補足情報のMarkdownディレクティブ構文](/ja/guides/authoring-content/#%E8%A3%9C%E8%B6%B3%E6%83%85%E5%A0%B1)、およびコードブロックのRTLサポートが含まれます。このオプションは、[カスタムページ](/ja/guides/pages/#%E3%82%AB%E3%82%B9%E3%82%BF%E3%83%A0%E3%83%9A%E3%83%BC%E3%82%B8)で`<StarlightPage>`コンポーネントを使用してカスタムコンテンツコレクションのコンテンツをレンダリングしており、そのコンテンツにもStarlightのMarkdown処理を適用したい場合に便利です。
```js
starlight({  markdown: {    // `src/data/reviews/`ディレクトリにある`reviews`コンテンツコレクションの    // Markdownファイルを処理する。    processedDirs: ['./src/data/reviews/'],  },}),
```

### `expressiveCode` <a id="expressivecode"></a>

**type:** `StarlightExpressiveCodeOptions | boolean`  

**default:** `true`
Starlightは、[Expressive Code](https://expressive-code.com)を使用して、コードブロックのレンダリングやコード例の一部のハイライト、コードブロックへのファイル名の追加などをおこなっています。MarkdownやMDXのコンテンツでExpressive Code構文を使用する方法については、[「コードブロック」ガイド](/ja/guides/authoring-content/#%E3%82%B3%E3%83%BC%E3%83%89%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF)を参照してください。
[Expressive Code標準の設定オプション](https://expressive-code.com/reference/configuration/)はすべて使用できます。また、Starlightの`expressiveCode`オプションを設定することで、Starlight固有のプロパティも使用できます。たとえば、Expressive Codeの`styleOverrides`オプションを設定して、デフォルトのCSSを上書きできます。これにより、コードブロックに角丸を付けるなどのカスタマイズが可能になります。
```js
starlight({  expressiveCode: {    styleOverrides: { borderRadius: '0.5rem' },  },});
```

Expressive Codeを無効にするには、Starlightの設定で`expressiveCode: false`を設定します。
```js
starlight({  expressiveCode: false,});
```

標準のExpressive Codeオプションに加えて、`expressiveCode`の設定に以下のStarlight固有のプロパティを追加することで、コードブロックのテーマの動作をさらにカスタマイズできます。
#### `themes` <a id="themes"></a>

**type:** `Array<string | ThemeObject | ExpressiveCodeTheme>`  

**default:** `['starlight-dark', 'starlight-light']`
コードブロックのスタイルに使用するテーマを設定します。サポートされているテーマのフォーマットの詳細については、[Expressive Codeの`themes`ドキュメント](https://expressive-code.com/guides/themes/)を参照してください。
Starlightは、デフォルトでSarah Drasnerの[Night Owlテーマ](https://github.com/sdras/night-owl-vscode-theme)のダークとライトのバリアントを使用します。
ダークテーマとライトテーマを少なくとも1つずつ提供すると、Starlightは自動的にアクティブなコードブロックのテーマを現在のサイトテーマと同期します。この動作は[`useStarlightDarkModeSwitch`](#usestarlightdarkmodeswitch)オプションから設定できます。
#### `useStarlightDarkModeSwitch` <a id="usestarlightdarkmodeswitch"></a>

**type:** `boolean`  

**default:** `true`
`true`の場合、サイトテーマが変更されると、コードブロックは自動的にライトテーマとダークテーマを切り替えます。`false`の場合、複数のテーマの切り替えをおこなうために、手動でCSSを追加する必要があります。
#### `useStarlightUiThemeColors` <a id="usestarlightuithemecolors"></a>

**type:** `boolean`  

**default:** `themes`が設定されていない場合は`true`、それ以外の場合は`false`
`true`の場合、コードブロックのUI要素（背景、ボタン、シャドウなど）の色にStarlightのCSS変数が使用され、[サイトのカラーテーマ](/ja/guides/css-and-tailwind/#%E3%83%86%E3%83%BC%E3%83%9E%E3%81%AE%E8%A8%AD%E5%AE%9A)と一致させます。`false`の場合、これらの要素には、アクティブなシンタックスハイライトのテーマから提供される色が使用されます。
### `pagefind` <a id="pagefind"></a>

**type:** `boolean | PagefindOptions`  

**default:** `true`
Starlightのデフォルトのサイト検索プロバイダである[Pagefind](https://pagefind.app/)を設定します。
`false`に設定すると、Pagefindによるサイトのインデックス作成はおこなわれません。また、デフォルトの検索UIを使用している場合は、これも非表示になります。
[`prerender`](#prerender)オプションが`false`に設定されている場合、Pagefindを有効にすることはできません。
Pagefindの検索クライアントを設定するには、`pagefind`にオブジェクトを設定します。
- 検索結果のランキングの計算方法を制御する`pagefind.ranking`オプションの使用方法については、Pagefindドキュメントの[「Customize Pagefind’s result ranking」](https://pagefind.app/docs/ranking/)を参照してください。
- 複数サイトの検索方法を制御する`pagefind.mergeIndex`オプションの使用方法については、Pagefindドキュメントの[「Searching multiple sites」](https://pagefind.app/docs/multisite/)を参照してください。
- コンテンツのインデックス作成方法をカスタマイズする`pagefind.index`オプションの使用方法については、Pagefindドキュメントの[「Exclude selectors」](https://pagefind.app/docs/config-options/#exclude-selectors)と[「Include characters」](https://pagefind.app/docs/config-options/#include-characters)を参照してください。
（その他のPagefindのインデックス作成オプションは、Starlightでは利用できません。）

#### `PagefindOptions` <a id="pagefindoptions"></a>

```ts
interface PagefindOptions {  ranking?: PagefindRankingOptions;  indexWeight?: number;  mergeIndex?: Array<{    bundlePath: string;    indexWeight?: number;    basePath?: string;    baseUrl?: string;    mergeFilter?: Record<string, string | string[]>;    language?: string;    ranking?: PagefindRankingOptions;  }>;  index?: {    excludeSelectors?: string[];    includeCharacters?: string;  };}
interface PagefindRankingOptions {  pageLength?: number;  termFrequency?: number;  termSaturation?: number;  termSimilarity?: number;  diacriticSimilarity?: number;  metaWeights?: Record<string, number>;}
```

### `prerender` <a id="prerender"></a>

**type:** `boolean`  

**default:** `true`
Starlightページが静的HTMLに事前レンダリングされるか、[SSRアダプター](https://docs.astro.build/ja/guides/on-demand-rendering/)によってオンデマンドでレンダリングされるかを設定します。
Starlightページはデフォルトで事前レンダリングされます。SSRアダプターを使用してStarlightページをオンデマンドでレンダリングしたい場合は、`prerender: false`に設定します。
### `head` <a id="head"></a>

**type:** [`HeadConfig[]`](#headconfig)
Starlightサイトの`<head>`にカスタムタグを追加します。アナリティクスやその他のサードパーティのスクリプトやリソースを追加するのに便利です。
```js
starlight({  head: [    // Fathomのアナリティクススクリプトタグを追加する例。    {      tag: 'script',      attrs: {        src: 'https://cdn.usefathom.com/script.js',        'data-site': 'MY-FATHOM-ID',        defer: true,      },    },  ],});
```

`head`のエントリーは直接HTML要素に変換され、Astroの[スクリプト](https://docs.astro.build/ja/guides/client-side-scripts/#%E3%82%B9%E3%82%AF%E3%83%AA%E3%83%97%E3%83%88%E3%81%AE%E5%87%A6%E7%90%86)や[スタイル](https://docs.astro.build/ja/guides/styling/#astro%E3%81%A7%E3%81%AE%E3%82%B9%E3%82%BF%E3%82%A4%E3%83%AA%E3%83%B3%E3%82%B0)の処理を通過しません。スクリプト、スタイル、または画像などのローカルアセットをインポートする必要がある場合は、[Headコンポーネントをオーバーライド](/ja/guides/overriding-components/#%E7%B5%84%E3%81%BF%E8%BE%BC%E3%81%BF%E3%82%B3%E3%83%B3%E3%83%9D%E3%83%BC%E3%83%8D%E3%83%B3%E3%83%88%E3%82%92%E5%86%8D%E5%88%A9%E7%94%A8%E3%81%99%E3%82%8B)してください。
#### `HeadConfig` <a id="headconfig"></a>

```ts
interface HeadConfig {  tag: string;  attrs?: Record<string, string | boolean | undefined>;  content?: string;}
```

### `lastUpdated` <a id="lastupdated"></a>

**type:** `boolean`  

**default:** `false`
フッターにページの最終更新日を表示するかどうかを制御します。
デフォルトでは、この機能はリポジトリのGit履歴に依存しており、[浅いクローン](https://git-scm.com/docs/git-clone/ja#git-clone---depthltdepthgt)を実行する一部のデプロイプラットフォームでは正確にならない場合があります。[フロントマターの`lastUpdated`フィールド](/ja/reference/frontmatter/#lastupdated)を使用して、各ページでこの設定またはGitを基準とした日付を上書きできます。
### `pagination` <a id="pagination"></a>

**type:** `boolean`  

**default:** `true`
フッターに前のページと次のページへのリンクを含めるかどうかを定義します。
[`prev`](/ja/reference/frontmatter/#prev)と[`next`](/ja/reference/frontmatter/#next)フロントマターフィールドを使用して、この設定、またはリンクテキストとURLをページごとに上書きできます。
### `favicon` <a id="favicon"></a>

**type:** `string`  

**default:** `'/favicon.svg'`
サイトのデフォルトファビコンのパスを設定します。ファビコンは`public/`ディレクトリに配置され、また有効なアイコンファイル（`.ico`、`.gif`、`.jpg`、`.png`、または`.svg`）である必要があります。
```js
starlight({  favicon: '/images/favicon.svg',}),
```

追加のバリアントやフォールバック用のファビコンを設定する必要がある場合は、[`head`オプション](#head)を使用してタグを追加できます。
```js
starlight({  favicon: '/images/favicon.svg',  head: [    // Safari用にICOファビコンのフォールバックを追加します。    {      tag: 'link',      attrs: {        rel: 'icon',        href: '/images/favicon.ico',        sizes: '32x32',      },    },  ],});
```

### `titleDelimiter` <a id="titledelimiter"></a>

**type:** `string`  

**default:** `'|'`
ブラウザのタブに表示される、ページの`<title>`タグ内のページタイトルとサイトタイトルの間の区切り文字を設定します。
デフォルトでは、すべてのページの`<title>`は`ページタイトル | サイトタイトル`となります。たとえば、このページのタイトルは「設定方法」であり、このサイトのタイトルは「Starlight」なので、このページの`<title>`は「設定方法 | Starlight」となります。
### `disable404Route` <a id="disable404route"></a>

**type:** `boolean`  

**default:** `false`
Starlightのデフォルトの[404ページ](https://docs.astro.build/ja/basics/astro-pages/#%E3%82%AB%E3%82%B9%E3%82%BF%E3%83%A0404%E3%82%A8%E3%83%A9%E3%83%BC%E3%83%9A%E3%83%BC%E3%82%B8)を無効にします。プロジェクトでカスタムの`src/pages/404.astro`ルートを使用するには、このオプションを`true`に設定します。
### `routeMiddleware` <a id="routemiddleware"></a>

**type:** `string | string[]`
Starlightがデータを処理する方法を変更できるルートミドルウェアへのパスを指定します。これらのファイルパスは、[Astroのミドルウェア](https://docs.astro.build/ja/guides/middleware/)と競合してはなりません。
ルートミドルウェアの作成方法の詳細については、[ルートデータガイド](/ja/guides/route-data/#%E3%83%AB%E3%83%BC%E3%83%88%E3%83%87%E3%83%BC%E3%82%BF%E3%81%AE%E3%82%AB%E3%82%B9%E3%82%BF%E3%83%9E%E3%82%A4%E3%82%BA)を参照してください。
### `components` <a id="components"></a>

**type:** `Record<string, string>`
コンポーネントへのパスを指定して、Starlightのデフォルトの実装をオーバーライドします。
```js
starlight({  components: {    SocialIcons: './src/components/MySocialIcons.astro',  },});
```

オーバーライド可能なすべてのコンポーネントの詳細については、[オーバーライドリファレンス](/ja/reference/overrides/)を参照してください。
### `plugins` <a id="plugins"></a>

**type:** [`StarlightPlugin[]`](/ja/reference/plugins/#api%E6%97%A9%E8%A6%8B%E8%A1%A8)
Starlightをカスタムプラグインにより拡張します。プラグインは、Starlightの機能を変更または追加するために、プロジェクトに変更を適用します。
利用可能なプラグインの一覧については、[プラグインショーケース](/ja/resources/plugins/#%E3%83%97%E3%83%A9%E3%82%B0%E3%82%A4%E3%83%B3)を参照してください。
```js
starlight({  plugins: [starlightPlugin()],});
```

独自のプラグインを作成する方法の詳細については、[プラグインリファレンス](/ja/reference/plugins/)を参照してください。
### `credits` <a id="credits"></a>

**type:** `boolean`  

**default:** `false`
「Starlightで作成」リンクをサイトのフッターに表示します。
```js
starlight({  credits: true,});
```

## コンテンツコレクションの設定 <a id="コンテンツコレクションの設定"></a>

Starlightは、Astroの[コンテンツコレクション](https://docs.astro.build/ja/guides/content-collections/)を使用してコンテンツを読み込みます。Starlightのコンテンツローダーとスキーマにより、必要に応じてコレクションを設定できます。
*src/content.config.ts*

```js
import { defineCollection } from 'astro:content';import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';import { docsSchema, i18nSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),  // 任意: i18nコレクションは多言語サイトのUI翻訳に使用されます  i18n: defineCollection({ loader: i18nLoader(), schema: i18nSchema() }),};
```

### ローダー <a id="ローダー"></a>

Starlightは、コンテンツコレクションの設定をシンプルにするために、`@astrojs/starlight/loaders`モジュールから以下の[Astroローダー](https://docs.astro.build/ja/reference/content-loader-reference/)をエクスポートしています。
#### `docsLoader()` <a id="docsloader"></a>

`docsLoader()`は、`src/content/docs/`ディレクトリからローカルのMarkdown、MDX、Markdocファイルを読み込みます。アンダースコア（`_`）で始まるファイル名は無視されます。
##### インポート <a id="インポート"></a>

```js
import { docsLoader } from '@astrojs/starlight/loaders';
```

##### オプション <a id="オプション"></a>

###### `generateId()` <a id="generateid"></a>

**type:** `({ entry: string; base: URL; data: Record<string, unknown> }) => string`
デフォルトでは、`docsLoader()`を使用して生成されたページは、ファイル名にスラッグ化処理を施し、特殊文字を削除してファイル名を小文字に変換します。このデフォルトの動作をオーバーライドしたい場合は、独自の`generateId()`関数を指定してください。
たとえば、デフォルトでは削除される特殊文字を保持したい場合に便利です。デフォルトでは、`Example.File.md`は`/examplefile`として配信されます。`/Example.File`として配信したい場合は、カスタムの`generateId()`関数を定義することで実現できます。
```js
docsLoader({  // `.md`または`.mdx`拡張子を削除し、それ以外のファイル名は処理しない。  generateId: ({ entry }) => entry.split('.').slice(0, -1).join('.'),}),
```

詳細については、[Astroドキュメントの`generateId()`](https://docs.astro.build/ja/reference/content-loader-reference/#generateid)を参照してください。
#### `i18nLoader()` <a id="i18nloader"></a>

`i18nLoader()`は、`src/content/i18n/`ディレクトリからローカルのJSONおよびYAMLファイルを読み込みます。アンダースコア（`_`）で始まるファイル名は無視されます。
##### インポート <a id="インポート-1"></a>

```js
import { i18nLoader } from '@astrojs/starlight/loaders';
```

##### オプション <a id="オプション-1"></a>

現在、`i18nLoader()`に設定可能なオプションはありません。
### スキーマ <a id="スキーマ"></a>

Starlightは、`@astrojs/starlight/schema`モジュールから以下の[コンテンツコレクションスキーマ](https://docs.astro.build/ja/guides/content-collections/#defining-the-collection-schema)を提供しています。これらのスキーマは、Starlightが依存する`docs`および`i18n`コレクションに使用する必要があります。
#### `docsSchema()` <a id="docsschema"></a>

`docsSchema()`は、`docs`コレクション内のすべてのコンテンツのフロントマターを解析します。
##### インポート <a id="インポート-2"></a>

```js
import { docsSchema } from '@astrojs/starlight/schema';
```

##### オプション <a id="オプション-2"></a>

###### `extend` <a id="extend"></a>

**type:** Zodスキーマ、またはZodスキーマを返す関数
**default:** `z.object({})`
Starlightのフロントマタースキーマを追加フィールドで拡張します。`extend`オプションの使用方法の詳細については、[「フロントマタースキーマをカスタマイズする」](/ja/reference/frontmatter/#%E3%83%95%E3%83%AD%E3%83%B3%E3%83%88%E3%83%9E%E3%82%BF%E3%83%BC%E3%82%B9%E3%82%AD%E3%83%BC%E3%83%9E%E3%82%92%E3%82%AB%E3%82%B9%E3%82%BF%E3%83%9E%E3%82%A4%E3%82%BA%E3%81%99%E3%82%8B)を参照してください。
#### `i18nSchema()` <a id="i18nschema"></a>

`i18nSchema()`は、`i18n`コレクション内のすべてのデータファイルを解析します。
##### インポート <a id="インポート-3"></a>

```js
import { i18nSchema } from '@astrojs/starlight/schema';
```

##### オプション <a id="オプション-3"></a>

###### `extend` <a id="extend-1"></a>

**type:** Zodオブジェクト
**default:** `z.object({})`
Starlightのi18nスキーマを追加フィールドで拡張します。`extend`オプションの使用方法の詳細については、[「翻訳スキーマを拡張する」](/ja/guides/i18n/#%E7%BF%BB%E8%A8%B3%E3%82%B9%E3%82%AD%E3%83%BC%E3%83%9E%E3%82%92%E6%8B%A1%E5%BC%B5%E3%81%99%E3%82%8B)を参照してください。