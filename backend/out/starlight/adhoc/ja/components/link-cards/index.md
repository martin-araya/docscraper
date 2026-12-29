---
title: リンクカード | Starlight
source_url: https://starlight.astro.build/ja/components/link-cards
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:01.401977Z'
content_hash: 71941e4fbd894cf44129667f25bd8c88e3c8980353b0ef035fc01108a0e13490
breadcrumbs: []
parent: null
order: 322
license: null
---

# リンクカード <a id="_top"></a>

異なるページへのリンクを目立たせて表示するには、`<LinkCard>`コンポーネントを使用します。
*プレビュー*
[Starlightのカスタマイズ](/ja/guides/customization/)カスタムスタイル、フォントなどを使用して、Starlightサイトを自分のものにする方法を学びます。

## インポート <a id="インポート"></a>

```tsx
import { LinkCard } from '@astrojs/starlight/components';
```

## 使用方法 <a id="使用方法"></a>

`<LinkCard>`コンポーネントを使用して、リンクを目立たせて表示します。
各`<LinkCard>`には[`title`](#title)と[`href`](#href)属性が必要です。
<!-- tab: MDX -->

```javascript
import { LinkCard } from '@astrojs/starlight/components';
<LinkCard title="Markdownの作成" href="/ja/guides/authoring-content/" />
```
<!-- tab: Markdoc -->

```javascript
{% linkcard title="Markdownの作成" href="/ja/guides/authoring-content/" /%}
```
*プレビュー*
[Markdownの作成](/ja/guides/authoring-content/)

### リンクの説明を追加する <a id="リンクの説明を追加する"></a>

[`description`](#description)属性を使用して、リンクカードに短い説明を追加します。
<!-- tab: MDX -->

```javascript
import { LinkCard } from '@astrojs/starlight/components';
<LinkCard  title="国際化"  href="/ja/guides/i18n/"  description="複数の言語をサポートするようにStarlightを設定します。"/>
```
<!-- tab: Markdoc -->

```javascript
{% linkcard   title="国際化"   href="/ja/guides/i18n/"   description="複数の言語をサポートするようにStarlightを設定します。" /%}
```
*プレビュー*
[国際化](/ja/guides/i18n/)複数の言語をサポートするようにStarlightを設定します。

### リンクカードをグループ化する <a id="リンクカードをグループ化する"></a>

[`<CardGrid>`](/ja/components/card-grids/)コンポーネントを使用してグループ化することで、十分なスペースがある場合に複数のリンクカードを並べて表示できます。
例については、[“リンクカードのグループ化”](/ja/components/card-grids/#%E3%83%AA%E3%83%B3%E3%82%AF%E3%82%AB%E3%83%BC%E3%83%89%E3%82%92%E3%82%B0%E3%83%AB%E3%83%BC%E3%83%97%E5%8C%96%E3%81%99%E3%82%8B)ガイドを参照してください。
## `<LinkCard>` プロパティ <a id="linkcard-プロパティ"></a>

**実装:** [`LinkCard.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/LinkCard.astro)
`<LinkCard>`コンポーネントは、以下のプロパティおよび他のすべての[`<a>`要素の属性](https://developer.mozilla.org/ja/docs/Web/HTML/Element/a)を受け入れます：
### `title` <a id="title"></a>

**必須**  

**型:** `string`
表示するリンクカードのタイトル。
### `href` <a id="href"></a>

**必須**  

**型:** `string`
カードが操作されたときにリンクするURL。
### `description` <a id="description"></a>

**型:** `string`
タイトルの下に表示するオプションの説明。