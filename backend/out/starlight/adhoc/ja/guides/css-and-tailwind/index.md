---
title: CSSとスタイリング | Starlight
source_url: https://starlight.astro.build/ja/guides/css-and-tailwind
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:40.737956Z'
content_hash: d179ef86b54b9f66918c8067716a6ddca9ae7d71d9683bacbb3a31cc0a7d1b33
breadcrumbs: []
parent: null
order: 329
license: null
---

# CSSとスタイリング <a id="_top"></a>

カスタムCSSファイルやStarlightのTailwindプラグインを使用して、Starlightサイトをスタイリングできます。
サイトのデフォルトスタイルを手軽に変更するには、[コミュニティテーマ](/ja/resources/themes/)を確認してください。
## カスタムCSSスタイル <a id="カスタムcssスタイル"></a>

Starlightサイトに適用されるスタイルをカスタマイズするには、追加のCSSファイルを作成し、Starlightのデフォルトスタイルを変更または拡張します。
1. `src/`ディレクトリにCSSファイルを追加します。たとえば、以下ではデフォルトのカラム幅を広げ、ページタイトルのテキストサイズを大きくしています。

*src/styles/custom.css*

```css
:root {  --sl-content-width: 50rem;  --sl-text-5xl: 3.5rem;}
```
2. `astro.config.mjs`で、Starlightの`customCss`配列にCSSファイルへのパスを追加します。

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'カスタムCSSを設定したドキュメント',      customCss: [        // カスタムCSSファイルへの相対パス        './src/styles/custom.css',      ],    }),  ],});
```

[GitHub上の`props.css`ファイル](https://github.com/withastro/starlight/blob/main/packages/starlight/src/style/props.css)で、サイトをカスタマイズするために設定可能な、Starlightが使用しているすべてのカスタムCSSプロパティを確認できます。
### カスケードレイヤー <a id="カスケードレイヤー"></a>

Starlightは内部で[カスケードレイヤー](https://developer.mozilla.org/ja/docs/Learn/CSS/Building_blocks/Cascade_layers)を使用して、スタイルの適用順序を管理しています。これにより、CSSの適用順序が予測可能になり、またスタイルの上書きが容易になります。レイヤーに属さないカスタムCSSは、Starlightのスタイルを上書きします。
カスケードレイヤーを使用する場合は、カスタムCSSで[`@layer`](https://developer.mozilla.org/ja/docs/Web/CSS/@layer)を使用して、`starlight`レイヤーのスタイルに対する各レイヤーの優先順位を定義できます。
*src/styles/custom.css*

```css
@layer my-reset, starlight, my-overrides;
```

上の例では、`my-reset`というカスタムレイヤーはすべてのStarlightレイヤーの前に適用され、`my-overrides`というカスタムレイヤーはすべてのStarlightレイヤーの後に適用されます。`my-overrides`レイヤー内のスタイルはStarlightのスタイルよりも優先されますが、`my-reset`レイヤーに設定されたスタイルはStarlightによって変更される可能性があります。
## Tailwind CSS <a id="tailwind-css"></a>

AstroプロジェクトでのTailwind CSS v4のサポートは、[TailwindのViteプラグイン](https://tailwindcss.com/docs/installation/using-vite)によって提供されています。また、Starlightは、Starlightのスタイルとの互換性を保ちつつTailwindを設定するのに役立つ、補完的なCSSを提供しています。
StarlightのTailwind CSSは、以下の設定を適用します。
- Tailwindの`dark:`バリアントをStarlightのダークモードと連携するように設定します。
- StarlightのUIでTailwindの[テーマカラーとフォント](#starlight%E3%82%92tailwind%E3%81%A7%E3%82%B9%E3%82%BF%E3%82%A4%E3%83%AA%E3%83%B3%E3%82%B0%E3%81%99%E3%82%8B)を使用します。
- TailwindのPreflightリセットスタイルのうち、必要な部分を復元します。

### Tailwindを使用して新しいプロジェクトを作成する <a id="tailwindを使用して新しいプロジェクトを作成する"></a>

`create astro`を使用して、Tailwind CSSが組み込まれた新しいStarlightプロジェクトを開始します。
<!-- tab: npm -->

```sh
npm create astro@latest -- --template starlight/tailwind
```
<!-- tab: pnpm -->

```sh
pnpm create astro --template starlight/tailwind
```
<!-- tab: Yarn -->

```sh
yarn create astro --template starlight/tailwind
```

### Tailwindを既存のプロジェクトに追加する <a id="tailwindを既存のプロジェクトに追加する"></a>

既存のStarlightサイトにTailwind CSSを追加する場合は、以下の手順に従ってください。
1. 以下のコマンドを実行し、ターミナルの指示に従って、プロジェクトにTailwindをセットアップします。
[npm](#tab-panel-1-0)[pnpm](#tab-panel-1-1)[Yarn](#tab-panel-1-2)`npx astro add tailwind``pnpm astro add tailwind``yarn astro add tailwind`
2. StarlightのTailwind互換パッケージをインストールします。
[npm](#tab-panel-2-0)[pnpm](#tab-panel-2-1)[Yarn](#tab-panel-2-2)`npm install @astrojs/starlight-tailwind``pnpm add @astrojs/starlight-tailwind``yarn add @astrojs/starlight-tailwind`
3. Astroによって生成された`src/styles/global.css`ファイルの内容を、Starlightとの互換性のために以下のように置き換えます。

このTailwindテーマの設定は、Starlightの[カスケードレイヤー](#%E3%82%AB%E3%82%B9%E3%82%B1%E3%83%BC%E3%83%89%E3%83%AC%E3%82%A4%E3%83%A4%E3%83%BC)の順序を定義し、StarlightのTailwind補完CSSをインポートし、Tailwindのテーマとユーティリティスタイルをインポートします。プロジェクトで追加のTailwindの設定が必要な場合は、[「Tailwindの設定を複数使用する」](#tailwind%E3%81%AE%E8%A8%AD%E5%AE%9A%E3%82%92%E8%A4%87%E6%95%B0%E4%BD%BF%E7%94%A8%E3%81%99%E3%82%8B)セクションを参照してください。

*src/styles/global.css*

```css
@layer base, starlight, theme, components, utilities;
@import '@astrojs/starlight-tailwind';@import 'tailwindcss/theme.css' layer(theme);@import 'tailwindcss/utilities.css' layer(utilities);
```
4. Starlightの設定を更新して、`customCss`配列の最初のアイテムとしてTailwind CSSのファイルを追加します。

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';import tailwindcss from '@tailwindcss/vite';
export default defineConfig({  integrations: [    starlight({      title: 'Tailwindを使ったドキュメント',      customCss: [        // Tailwindのベーススタイルへのパス        './src/styles/global.css',      ],    }),  ],  vite: { plugins: [tailwindcss()] },});
```

### StarlightをTailwindでスタイリングする <a id="starlightをtailwindでスタイリングする"></a>

[Tailwindを使用して新しいStarlightプロジェクトを作成した](#tailwind%E3%82%92%E4%BD%BF%E7%94%A8%E3%81%97%E3%81%A6%E6%96%B0%E3%81%97%E3%81%84%E3%83%97%E3%83%AD%E3%82%B8%E3%82%A7%E3%82%AF%E3%83%88%E3%82%92%E4%BD%9C%E6%88%90%E3%81%99%E3%82%8B)場合、または[既存のStarlightプロジェクトにTailwindを追加した](#tailwind%E3%82%92%E6%97%A2%E5%AD%98%E3%81%AE%E3%83%97%E3%83%AD%E3%82%B8%E3%82%A7%E3%82%AF%E3%83%88%E3%81%AB%E8%BF%BD%E5%8A%A0%E3%81%99%E3%82%8B)場合、Starlightは`src/styles/global.css`ファイルにある[Tailwindテーマの設定値](https://tailwindcss.com/docs/theme)を使用してUIをスタイリングします。
以下のCSSカスタムプロパティが設定されている場合、Starlightのデフォルトスタイルが上書きされます。
- `--color-accent-*` — リンクと現在のアイテムのハイライトに使用されます
- `--color-gray-*` — 背景色とボーダーに使用されます
- `--font-sans` — UIとコンテンツのテキストに使用されます
- `--font-mono` — コード例に使用されます

*src/styles/global.css*

```css
@layer base, starlight, theme, components, utilities;
@import '@astrojs/starlight-tailwind';@import 'tailwindcss/theme.css' layer(theme);@import 'tailwindcss/utilities.css' layer(utilities);
@theme {  /* 好みのテキストフォント。Starlightはデフォルトでシステムフォントスタックを使用します。 */  --font-sans: 'Atkinson Hyperlegible';  /* 好みのコードフォント。Starlightはデフォルトでシステムの等幅フォントを使用します。 */  --font-mono: 'IBM Plex Mono';  /* 好みのアクセントカラー。インディゴはStarlightのデフォルトに最も近い色です。 */  --color-accent-50: var(--color-indigo-50);  --color-accent-100: var(--color-indigo-100);  --color-accent-200: var(--color-indigo-200);  --color-accent-300: var(--color-indigo-300);  --color-accent-400: var(--color-indigo-400);  --color-accent-500: var(--color-indigo-500);  --color-accent-600: var(--color-indigo-600);  --color-accent-700: var(--color-indigo-700);  --color-accent-800: var(--color-indigo-800);  --color-accent-900: var(--color-indigo-900);  --color-accent-950: var(--color-indigo-950);  /* 好みのグレースケール。ZincはStarlightのデフォルトに最も近い色です。 */  --color-gray-50: var(--color-zinc-50);  --color-gray-100: var(--color-zinc-100);  --color-gray-200: var(--color-zinc-200);  --color-gray-300: var(--color-zinc-300);  --color-gray-400: var(--color-zinc-400);  --color-gray-500: var(--color-zinc-500);  --color-gray-600: var(--color-zinc-600);  --color-gray-700: var(--color-zinc-700);  --color-gray-800: var(--color-zinc-800);  --color-gray-900: var(--color-zinc-900);  --color-gray-950: var(--color-zinc-950);}
```

### Tailwindの設定を複数使用する <a id="tailwindの設定を複数使用する"></a>

Tailwindの設定を複数使用することで、サイトの各部分に異なるスタイルを適用できます。[Starlightをサブパスで使用する](/ja/manual-setup/#%E3%82%B5%E3%83%96%E3%83%91%E3%82%B9%E3%81%B8%E3%81%AEstarlight%E3%81%AE%E8%BF%BD%E5%8A%A0)場合や、サイトに[カスタムページ](/ja/guides/pages/#%E3%82%AB%E3%82%B9%E3%82%BF%E3%83%A0%E3%83%9A%E3%83%BC%E3%82%B8)を追加する場合などに便利です。たとえば、カスタムページではTailwindのPreflightリセットスタイルを使用しつつ、StarlightページにはStarlightの互換レイヤーを適用したい場合があるでしょう。
以下のTailwind CSSの設定は、プラグインや追加設定なしでTailwindをセットアップするもので、非Starlightのページの出発点として使用できます。
*src/styles/custom-pages-tailwind.css*

```css
/* StarlightのCSSなしでTailwindを読み込む */@import 'tailwindcss';
```

1. Starlightページには、[「Tailwindを既存のプロジェクトに追加する」](#tailwind%E3%82%92%E6%97%A2%E5%AD%98%E3%81%AE%E3%83%97%E3%83%AD%E3%82%B8%E3%82%A7%E3%82%AF%E3%83%88%E3%81%AB%E8%BF%BD%E5%8A%A0%E3%81%99%E3%82%8B)に従って、好みのTailwind CSSの設定を適用します。
2. その他のページには、好みのTailwind CSSの設定をインポートして適用します。これは通常、レイアウトコンポーネントで行われ、そのレイアウトを共有するすべてのページでTailwindのスタイルを使用できるようになります。

*src/layouts/CustomPageLayout.astro*

```text
---import '../styles/custom-pages-tailwind.css';---
```

Tailwindテーマの設定について詳しくは、[Tailwind CSSのドキュメント](https://tailwindcss.com/docs/theme)を参照してください。
## テーマの設定 <a id="テーマの設定"></a>

Starlightのカラーテーマは、デフォルトのカスタムプロパティを上書きしてコントロールできます。これらの変数はUI全体で使用されます。テキストと背景色にはグレーシェードが使用され、リンクとナビゲーションの現在のアイテムをハイライトするためにはアクセントカラーが使用されます。
### テーマカラーエディタ <a id="テーマカラーエディタ"></a>

以下のスライダーを使用して、Starlightのアクセントカラーとグレーカラーのパレットを変更してみましょう。ダークとライトのプレビューエリアには、結果となる色の組み合わせが表示されます。また、このページ自体も合わせて更新されるため、変更内容をプレビューできます。
コントラストレベルオプションで、WCAGによる[色のコントラスト基準](https://developer.mozilla.org/en-US/docs/Web/Accessibility/Understanding_WCAG/Perceivable/Color_contrast)から満たしたいものを指定します。
変更内容に満足できたら、以下のCSSまたはTailwindコードをコピーしてプロジェクトで使用します。
プリセット
<!-- tab: CSS -->
<!-- tab: Tailwind -->