---
title: Starlightのカスタマイズ | Starlight
source_url: https://starlight.astro.build/ja/guides/customization
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:30.505104Z'
content_hash: 34dc4c5be0f714fd48fc5038b45566fe1ab7e3b1efab29d90ed426036c092525
breadcrumbs: []
parent: null
order: 330
license: null
---

# Starlightのカスタマイズ <a id="_top"></a>

Starlightには標準的なスタイルと機能がデフォルトで用意されているため、設定不要ですぐに使い始めることができますが、Starlightサイトの見た目をカスタマイズしたくなった場合は、このガイドを参照してください。
## ロゴを追加する <a id="ロゴを追加する"></a>

カスタムロゴをサイトヘッダーに設定して、Starlightサイトに個別のブランディングを追加することができます。
1. ロゴ画像のファイルを`src/assets/`ディレクトリに追加します。
src/
assets/
**my-logo.svg**content/…astro.config.mjs
2. `astro.config.mjs`で、Starlightの[`logo.src`](/ja/reference/configuration/#logo)オプションにロゴのパスを指定します。

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'ロゴを設定したドキュメント',      logo: {        src: './src/assets/my-logo.svg',      },    }),  ],});
```

デフォルトでは、ロゴはサイトの`title`と一緒に表示されます。ロゴ画像にサイトタイトルが含まれている場合は、`replacesTitle`オプションを設定して、タイトルテキストを非表示にすることができます。`title`テキストはスクリーンリーダーのために残されるので、ヘッダーはアクセシブルなままです。
```js
starlight({  title: 'ロゴを設定したドキュメント',  logo: {    src: './src/assets/my-logo.svg',    replacesTitle: true,  },}),
```

### ライトモードとダークモード <a id="ライトモードとダークモード"></a>

ライトモードとダークモードで異なるバージョンのロゴを表示することができます。
1. `src/assets/`に各バージョンの画像ファイルを追加します。
src/
assets/
**light-logo.svg****dark-logo.svg**content/…astro.config.mjs
2. `astro.config.mjs`で、`src`ではなく`light`と`dark`オプションにロゴのパスを指定します。

```js
starlight({  title: 'ロゴを設定したドキュメント',  logo: {    light: './src/assets/light-logo.svg',    dark: './src/assets/dark-logo.svg',  },}),
```

## サイトマップを有効化する <a id="サイトマップを有効化する"></a>

Starlightにはサイトマップ生成機能が組み込まれています。`astro.config.mjs`の`site`にURLを設定すると、サイトマップの生成が有効になります。
*astro.config.mjs*

```js
export default defineConfig({  site: 'https://stargazers.club',  integrations: [starlight({ title: 'サイトマップを設定したサイト' })],});
```

Astroドキュメントで[`robots.txt`にサイトマップへのリンクを追加する方法](https://docs.astro.build/ja/guides/integrations-guide/sitemap/#sitemap-link-in-robotstxt)について確認してください。
## ページレイアウト <a id="ページレイアウト"></a>

Starlightのページはデフォルトで、グローバルなナビゲーションサイドバーと、現在のページの見出しを表示する目次を配置したレイアウトを使用します。
ページのフロントマターで[`template: splash`](/ja/reference/frontmatter/#template)を設定することで、サイドバーのない、より広いページレイアウトを適用できます。これはランディングページに特に適しており、[このサイトのホームページ](/ja/)で確認することができます。
*src/content/docs/index.md*

```md
---title: ランディングページtemplate: splash---
```

## 目次 <a id="目次"></a>

Starlightは、目当ての見出しに読者が簡単にジャンプできるように、各ページに目次を表示します。目次は、Starlightインテグレーションでグローバルにカスタマイズ・無効化できます。また、フロントマターでページごとの設定も可能です。
デフォルトでは、目次には`<h2>`と`<h3>`の見出しが含まれます。目次に含める見出しレベルをサイト全体で変更するには、[グローバルな`tableOfContents`](/ja/reference/configuration/#tableofcontents)の`minHeadingLevel`と`maxHeadingLevel`オプションを使用します。個々のページでこれらのデフォルト値を上書きするには、対応する[フロントマターの`tableOfContents`](/ja/reference/frontmatter/#tableofcontents)プロパティを追加します。
<!-- tab: フロントマター -->

```md
---title: 目次にH2のみを表示するページtableOfContents:  minHeadingLevel: 2  maxHeadingLevel: 2---
```
<!-- tab: グローバルな設定 -->

```js
defineConfig({  integrations: [    starlight({      title: '目次の設定をカスタマイズしたドキュメント',      tableOfContents: { minHeadingLevel: 2, maxHeadingLevel: 2 },    }),  ],});
```

`tableOfContents`オプションを`false`に設定することで、目次を完全に無効にできます。
<!-- tab: フロントマター -->

```md
---title: 目次のないページtableOfContents: false---
```
<!-- tab: グローバルな設定 -->

```js
defineConfig({  integrations: [    starlight({      title: '目次をグローバルに無効にしたドキュメント',      tableOfContents: false,    }),  ],});
```

## ソーシャルリンク <a id="ソーシャルリンク"></a>

Starlightは、Starlightインテグレーションの[`social`](/ja/reference/configuration/#social)オプションを使用して、サイトヘッダーにソーシャルメディアアカウントへのリンクを追加する機能を備えています。
`social`配列の各エントリは、以下の3つのプロパティをもつオブジェクトです。
- `icon`: Starlightの[組み込みアイコン](/ja/reference/icons/)のいずれか。たとえば`"github"`。
- `label`: リンクのアクセシブルなラベル。たとえば`"GitHub"`。
- `href`: リンクのURL。たとえば`"https://github.com/withastro/starlight"`。

以下の例では、AstroのDiscordチャットとStarlightのGitHubリポジトリへのリンクを追加しています。
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'ソーシャルリンクを設定したドキュメント',      social: [        { icon: 'discord', label: 'Discord', href: 'https://astro.build/chat' },        {          icon: 'github',          label: 'GitHub',          href: 'https://github.com/withastro/starlight',        },      ],    }),  ],});
```

## 編集リンク <a id="編集リンク"></a>

Starlightは、各ページのフッターに「ページを編集」リンクを表示できます。これにより読者は、ドキュメントを改善するために編集すべきファイルを簡単に見つけられます。特にオープンソースプロジェクトでは、コミュニティからの貢献を促すのに役立ちます。
編集リンクを有効にするには、Starlightインテグレーションの設定で、をリポジトリの編集に使用するURLに設定します。`editLink.baseUrl`の値は現在のページへのパスの先頭に追加されて、最終的な編集リンクを形成します。
よくあるパターンは以下の通りです。
- GitHub: `https://github.com/USER_NAME/REPO_NAME/edit/BRANCH_NAME/`
- GitLab: `https://gitlab.com/USER_NAME/REPO_NAME/-/edit/BRANCH_NAME/`

Starlightプロジェクトがリポジトリのルートにない場合は、ベースURLの末尾にプロジェクトへのパスを含めます。
以下の例では、GitHub上にある`withastro/starlight`リポジトリの`main`ブランチの`docs/`サブディレクトリに置かれている、Starlightドキュメントの編集リンクを設定しています。
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: '編集リンクを設定したドキュメント',      editLink: {        baseUrl: 'https://github.com/withastro/starlight/edit/main/docs/',      },    }),  ],});
```

## カスタム404ページ <a id="カスタム404ページ"></a>

Starlightサイトは、デフォルトでシンプルな404ページを表示します。これは、`src/content/docs/`ディレクトリに`404.md`（または`404.mdx`）ファイルを追加することでカスタマイズできます。
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - **404.md**
      - index.md
- astro.config.mjs

404ページでは、Starlightのページレイアウトとカスタマイズ機能をすべて使用できます。たとえば、デフォルトの404ページは、フロントマターで[`splash`テンプレート](#%E3%83%9A%E3%83%BC%E3%82%B8%E3%83%AC%E3%82%A4%E3%82%A2%E3%82%A6%E3%83%88)と[`hero`](/ja/reference/frontmatter/#hero)コンポーネントを使用しています。
*src/content/docs/404.md*

```md
---title: '404'template: splasheditUrl: falsehero:  title: '404'  tagline: ページが見つかりませんでした。URLを確認するか、検索バーを使用してみてください。---
```

### デフォルトの404ページを無効にする <a id="デフォルトの404ページを無効にする"></a>

完全にカスタマイズされた404レイアウトがプロジェクトに必要な場合は、`src/pages/404.astro`ルートを作成し、Starlightのデフォルトルートを無効にするために[`disable404Route`](/ja/reference/configuration/#disable404route)オプションを設定します。
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: '404をカスタマイズしたドキュメント',      disable404Route: true,    }),  ],});
```

## カスタムフォント <a id="カスタムフォント"></a>

デフォルトでは、Starlightはユーザーのローカルデバイスで利用可能なサンセリフフォントをすべてのテキストに使用します。これにより、大きなフォントファイルをダウンロードするための余分な帯域幅を必要とせず、各ユーザーに馴染みのあるフォントでドキュメントを高速に読み込むことができます。
Starlightサイトにカスタムフォントを追加する必要がある場合は、カスタムCSSファイルまたは他の[Astroのスタイリング手法](https://docs.astro.build/ja/guides/styling/)により使用するフォントを設定できます。
### フォントの設定 <a id="フォントの設定"></a>

フォントファイルがすでに手元にある場合は、[ローカルの設定ガイド](#%E3%83%AD%E3%83%BC%E3%82%AB%E3%83%AB%E3%83%95%E3%82%A9%E3%83%B3%E3%83%88%E3%83%95%E3%82%A1%E3%82%A4%E3%83%AB%E3%81%AE%E8%A8%AD%E5%AE%9A)に従ってください。Google Fontsを使用するには、[Fontsourceの設定ガイド](#fontsource%E3%83%95%E3%82%A9%E3%83%B3%E3%83%88%E3%81%AE%E8%A8%AD%E5%AE%9A)に従ってください。
#### ローカルフォントファイルの設定 <a id="ローカルフォントファイルの設定"></a>

1. `src/fonts/`ディレクトリにフォントファイルを追加し、空の`font-face.css`ファイルを作成します。
src/
content/…fonts/
**CustomFont.woff2****font-face.css**astro.config.mjs
2. `src/fonts/font-face.css`に、各フォントの[`@font-face`宣言](https://developer.mozilla.org/ja/docs/Web/CSS/@font-face)を追加します。`url()`関数にフォントファイルへの相対パスを指定します。

*src/fonts/font-face.css*

```css
@font-face {  font-family: 'カスタムフォント';  /* ローカルフォントファイルへの相対パスを`url()`で指定します。 */  src: url('./CustomFont.woff2') format('woff2');  font-weight: normal;  font-style: normal;  font-display: swap;}
```
3. `astro.config.mjs`で、Starlightの`customCss`配列に`font-face.css`ファイルへのパスを追加します。

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'カスタムフォントを設定したドキュメント',      customCss: [        // @font-face CSSファイルへの相対パス        './src/fonts/font-face.css',      ],    }),  ],});
```

#### Fontsourceフォントの設定 <a id="fontsourceフォントの設定"></a>

[Fontsource](https://fontsource.org/)プロジェクトは、Google Fontsやその他のオープンソースフォントの使用を容易にします。使いたいフォントのnpmモジュールをインストールすることができ、プロジェクトに追加するためのCSSファイルも用意されています。
1. [Fontsourceのカタログ](https://fontsource.org/)で使用したいフォントを見つけます。この例では、[IBM Plex Serif](https://fontsource.org/fonts/ibm-plex-serif)を使用します。
2. 使いたいフォントのパッケージをインストールします。Fontsourceのフォントページで「Install」をクリックすると、パッケージ名が表示されます。
[npm](#tab-panel-2-0)[pnpm](#tab-panel-2-1)[Yarn](#tab-panel-2-2)`npm install @fontsource/ibm-plex-serif``pnpm add @fontsource/ibm-plex-serif``yarn add @fontsource/ibm-plex-serif`
3. `astro.config.mjs`で、FontsourceのCSSファイルをStarlightの`customCss`配列に追加します。

Fontsourceは、各フォント用に複数のCSSファイルを同梱しています。異なるウェイトやスタイルを含める方法については、[Fontsourceのドキュメント](https://fontsource.org/docs/getting-started/install#4-weights-and-styles)を参照してください。

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'カスタムフォントを設定したドキュメント',      customCss: [        // 標準とセミボールドのフォントウェイト用のFontsourceファイル。        '@fontsource/ibm-plex-serif/400.css',        '@fontsource/ibm-plex-serif/600.css',      ],    }),  ],});
```

### フォントを使う <a id="フォントを使う"></a>

設定したフォントをサイトに適用するには、選択したフォントの名前を[カスタムCSSファイル](/ja/guides/css-and-tailwind/#%E3%82%AB%E3%82%B9%E3%82%BF%E3%83%A0css%E3%82%B9%E3%82%BF%E3%82%A4%E3%83%AB)で指定します。たとえば、Starlightのデフォルトフォントをすべての場所で上書きするには、`--sl-font`カスタムプロパティを設定します。
*src/styles/custom.css*

```css
:root {  --sl-font: 'IBM Plex Serif', serif;}
```

フォントをもっと部分的に適用したい場合は、よりターゲットを絞ったCSSを書くこともできます。たとえば、メインコンテンツにのみフォントを設定し、サイドバーには設定しない場合は、次のようにします。
*src/styles/custom.css*

```css
main {  font-family: 'IBM Plex Serif', serif;}
```

サイトにスタイルを追加するには、[カスタムCSSの導入手順](/ja/guides/css-and-tailwind/#%E3%82%AB%E3%82%B9%E3%82%BF%E3%83%A0css%E3%82%B9%E3%82%BF%E3%82%A4%E3%83%AB)に従ってください。