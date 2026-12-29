---
title: コード | Starlight
source_url: https://starlight.astro.build/ja/components/code
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:05.476761Z'
content_hash: a948dabab0db06033355b64e36b7c99cd19cb6285502f934c8581b88a6c00f28
breadcrumbs: []
parent: null
order: 318
license: null
---

# コード <a id="_top"></a>

`<Code>`コンポーネントは、シンタックスハイライトされたコードをレンダリングします。
これは、[Markdownのコードブロック](/ja/guides/authoring-content/#%E3%82%B3%E3%83%BC%E3%83%89%E3%83%96%E3%83%AD%E3%83%83%E3%82%AF)を使用できない場合、例えば、ファイルやデータベース、APIから取得したデータを表示する場合に便利です。
*プレビュー*

*example.md*

```md
## ようこそ
**宇宙**からこんにちは！
```

## インポート <a id="インポート"></a>

```tsx
import { Code } from '@astrojs/starlight/components';
```

## 使用方法 <a id="使用方法"></a>

外部ソースから取得したコードを表示する場合などに、`<Code>`コンポーネントを使用してシンタックスハイライトされたコードをレンダリングします。
完全な使用方法と利用可能なプロパティのリストについては、[Expressive Codeの「Codeコンポーネント」ドキュメント](https://expressive-code.com/key-features/code-component/)を参照してください。
<!-- tab: MDX -->

```javascript
import { Code } from '@astrojs/starlight/components';
export const exampleCode = `console.log('これはファイルやCMSから来る可能性がある！');`;export const fileName = 'example.js';export const highlights = ['ファイル', 'CMS'];
<Code code={exampleCode} lang="js" title={fileName} mark={highlights} />
```
<!-- tab: Markdoc -->

```javascript
{% code   code="console.log('これはファイルやCMSから来る可能性がある！');"   lang="js"   title="example.js"   meta="'ファイル' 'CMS'" /%}
```
*プレビュー*

*example.js*

```js
console.log('これはファイルやCMSから来る可能性がある！');
```

### インポートしたコードを表示する <a id="インポートしたコードを表示する"></a>

MDXファイルやAstroコンポーネント内で、[Viteの`?raw`インポートサフィックス](https://ja.vite.dev/guide/assets#importing-asset-as-string)を使用して、任意のコードファイルを文字列としてインポートできます。
その後、このインポートした文字列を`<Code>`コンポーネントに渡して、ページにコードを表示することができます。
*src/content/docs/example.mdx*

```javascript
import { Code } from '@astrojs/starlight/components';import importedCode from '/tsconfig.json?raw';
<Code code={importedCode} lang="json" title="tsconfig.json" />
```
*プレビュー*

*tsconfig.json*

```json
{  "extends": "astro/tsconfigs/strict",  "include": [".astro/types.d.ts", "**/*"],  "exclude": ["dist"]}
```

## `<Code>` プロパティ <a id="code-プロパティ"></a>

**実装:** [`Code.astro`](https://github.com/expressive-code/expressive-code/blob/main/packages/astro-expressive-code/components/Code.astro)
`<Code>`コンポーネントは、[Expressive Codeの「Codeコンポーネント」ドキュメント](https://expressive-code.com/key-features/code-component/#available-props)に記載されているすべてのプロパティを受け付けます。