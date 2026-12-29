---
title: カード | Starlight
source_url: https://starlight.astro.build/ja/components/cards
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:55.059417Z'
content_hash: dff2c13cdc53e7ec7979eeeedb946d0b4bf1726e6c0fe5b8c0a390617d2d35b5
breadcrumbs: []
parent: null
order: 317
license: null
---

# カード <a id="_top"></a>

Starlightのスタイルに合わせてコンテンツをボックス内に表示するには、`<Card>`コンポーネントを使用します。
*プレビュー*

衛星
イオ、エウロパ、ガニメデ
## インポート <a id="インポート"></a>

```tsx
import { Card } from '@astrojs/starlight/components';
```

## 使用方法 <a id="使用方法"></a>

`<Card>`コンポーネントを使用してカードを表示し、カードの[`title`](#title)を提供します。
<!-- tab: MDX -->

```javascript
import { Card } from '@astrojs/starlight/components';
<Card title="これをチェック">強調したい興味深いコンテンツ。</Card>
```
<!-- tab: Markdoc -->

```javascript
{% card title="これをチェック" %}強調したい興味深いコンテンツ。{% /card %}
```
*プレビュー*

これをチェック
強調したい興味深いコンテンツ。
### カードにアイコンを追加する <a id="カードにアイコンを追加する"></a>

[Starlightの組み込みアイコン](/ja/reference/icons/#%E3%81%99%E3%81%B9%E3%81%A6%E3%81%AE%E3%82%A2%E3%82%A4%E3%82%B3%E3%83%B3)の名前を[`icon`](#icon)属性に設定して、カードにアイコンを含めることができます。
<!-- tab: MDX -->

```javascript
import { Card } from '@astrojs/starlight/components';
<Card title="恒星" icon="star">  シリウス、ベガ、ベテルギウス</Card>
```
<!-- tab: Markdoc -->

```javascript
{% card title="恒星" icon="star" %}シリウス、ベガ、ベテルギウス{% /card %}
```
*プレビュー*

恒星
シリウス、ベガ、ベテルギウス
### カードをグループ化する <a id="カードをグループ化する"></a>

[`<CardGrid>`](/ja/components/card-grids/)コンポーネントを使用してグループ化することで、十分なスペースがある場合に複数のカードを並べて表示できます。
例については、[“カードのグループ化”](/ja/components/card-grids/#%E3%82%AB%E3%83%BC%E3%83%89%E3%82%92%E3%82%B0%E3%83%AB%E3%83%BC%E3%83%97%E5%8C%96%E3%81%99%E3%82%8B)ガイドを参照してください。
## `<Card>` プロパティ <a id="card-プロパティ"></a>

**実装:** [`Card.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Card.astro)
`<Card>`コンポーネントは以下のプロパティを受け入れます：
### `title` <a id="title"></a>

**必須**  

**型:** `string`
表示するカードのタイトル。
### `icon` <a id="icon"></a>

**型:** `string`
カードには[Starlightの組み込みアイコン](/ja/reference/icons/#%E3%81%99%E3%81%B9%E3%81%A6%E3%81%AE%E3%82%A2%E3%82%A4%E3%82%B3%E3%83%B3)の名前に設定された`icon`属性を含めることができます。