---
title: ステップ | Starlight
source_url: https://starlight.astro.build/ja/components/steps
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:20.928069Z'
content_hash: bce01d3984e837fae2106656f4e721eef11587c35827fd591f22217d00a21fbf
breadcrumbs: []
parent: null
order: 323
license: null
---

# ステップ <a id="_top"></a>

タスクの番号付きリストをスタイル設定してステップバイステップのガイドを作成するには、`<Steps>`コンポーネントを使用します。
*プレビュー*

1. 新しいStarlightプロジェクトを作成します:
[npm](#tab-panel-0-0)[pnpm](#tab-panel-0-1)[Yarn](#tab-panel-0-2)`npm create astro@latest -- --template starlight``pnpm create astro --template starlight``yarn create astro --template starlight`
2. 最初のドキュメントページを書きます。

## インポート <a id="インポート"></a>

```tsx
import { Steps } from '@astrojs/starlight/components';
```

## 使用方法 <a id="使用方法"></a>

`<Steps>`コンポーネントを使用して、タスクの番号付きリストをスタイル設定します。
各ステップを明確に強調する必要がある、より複雑なステップバイステップガイドに役立ちます。
`<Steps>`で標準のMarkdownの順序付きリストを囲みます。
通常のMarkdown構文はすべて`<Steps>`内で適用されます。
<!-- tab: MDX -->

```javascript
import { Steps } from '@astrojs/starlight/components';
<Steps>
1. コンポーネントをMDXファイルにインポートします:
   ``` js   import { Steps } from '@astrojs/starlight/components';   ```
2. 順序付きリストのアイテムを`<Steps>`で囲みます。
</Steps>
```
<!-- tab: Markdoc -->

```javascript
{% steps %}
1. コンポーネントをMDXファイルにインポートします:
   ``` js   import { Steps } from '@astrojs/starlight/components';   ```
2. 順序付きリストのアイテムを`<Steps>`で囲みます。
{% /steps %}
```
*プレビュー*

1. コンポーネントをMDXファイルにインポートします:

```js
import { Steps } from '@astrojs/starlight/components';
```
2. 順序付きリストのアイテムを`<Steps>`で囲みます。

## `<Steps>` プロパティ <a id="steps-プロパティ"></a>

**実装:** [`Steps.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Steps.astro)
`<Steps>`コンポーネントはプロパティを受け付けません。