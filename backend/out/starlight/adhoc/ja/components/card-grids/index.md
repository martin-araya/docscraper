---
title: カードグリッド | Starlight
source_url: https://starlight.astro.build/ja/components/card-grids
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:33.804332Z'
content_hash: e852b4017f5ef01158e5a2785de1716c688d23496eb9f9fbe62df1f3f10ac3a5
breadcrumbs: []
parent: null
order: 316
license: null
---

# カードグリッド <a id="_top"></a>

複数の[`<Card>`](/ja/components/cards/)または[`<LinkCard>`](/ja/components/link-cards/)コンポーネントをグリッドにラップするには、`<CardGrid>`コンポーネントを使用します。
*プレビュー*

恒星
シリウス、ベガ、ベテルギウス
衛星
イオ、エウロパ、ガニメデ
## インポート <a id="インポート"></a>

```tsx
import { CardGrid } from '@astrojs/starlight/components';
```

## 使用方法 <a id="使用方法"></a>

### カードをグループ化する <a id="カードをグループ化する"></a>

`<CardGrid>`コンポーネントを使用してグループ化することで、十分なスペースがある場合に複数の[`<Card>`](/ja/components/cards/)コンポーネントを並べて表示します。
<!-- tab: MDX -->

```javascript
import { Card, CardGrid } from '@astrojs/starlight/components';
<CardGrid>  <Card title="これをチェック" icon="open-book">    強調したい興味深いコンテンツ。  </Card>  <Card title="その他の機能" icon="information">    共有したいその他の情報。  </Card></CardGrid>
```
<!-- tab: Markdoc -->

```javascript
{% cardgrid %}{% card title="これをチェック" icon="open-book" %}強調したい興味深いコンテンツ。{% /card %}
{% card title="その他の機能" icon="information" %}共有したいその他の情報。{% /card %}{% /cardgrid %}
```
*プレビュー*

これをチェック
強調したい興味深いコンテンツ。
その他の機能
共有したいその他の情報。
### リンクカードをグループ化する <a id="リンクカードをグループ化する"></a>

`<CardGrid>`コンポーネントを使用してグループ化することで、十分なスペースがある場合に複数の[`<LinkCard>`](/ja/components/link-cards/)コンポーネントを並べて表示します。
<!-- tab: MDX -->

```javascript
import { LinkCard, CardGrid } from '@astrojs/starlight/components';
<CardGrid>  <LinkCard title="Markdownの作成" href="/ja/guides/authoring-content/" />  <LinkCard title="コンポーネント" href="/ja/components/using-components/" /></CardGrid>
```
<!-- tab: Markdoc -->

```javascript
{% cardgrid %}{% linkcard title="Markdownの作成" href="/ja/guides/authoring-content/" /%}
{% linkcard title="コンポーネント" href="/ja/components/using-components/" /%}{% /cardgrid %}
```
*プレビュー*
[Markdownの作成](/ja/guides/authoring-content/)
[コンポーネント](/ja/components/using-components/)

### カードをずらす <a id="カードをずらす"></a>

視覚的な興味を加えるために、`<CardGrid>`コンポーネントに[`stagger`](#%E3%82%AB%E3%83%BC%E3%83%89%E3%82%92%E3%81%9A%E3%82%89%E3%81%99)属性を追加してグリッドの2列目を垂直方向にずらします。
この属性は、プロジェクトの主要な機能を表示するホームページで便利です。
<!-- tab: MDX -->

```javascript
import { Card, CardGrid } from '@astrojs/starlight/components';
<CardGrid stagger>  <Card title="これをチェック" icon="open-book">    強調したい興味深いコンテンツ。  </Card>  <Card title="その他の機能" icon="information">    共有したいその他の情報。  </Card></CardGrid>
```
<!-- tab: Markdoc -->

```javascript
{% cardgrid stagger=true %}{% card title="これをチェック" icon="open-book" %}強調したい興味深いコンテンツ。{% /card %}
{% card title="その他の機能" icon="information" %}共有したいその他の情報。{% /card %}{% /cardgrid %}
```
*プレビュー*

これをチェック
強調したい興味深いコンテンツ。
その他の機能
共有したいその他の情報。
## `<CardGrid>` プロパティ <a id="cardgrid-プロパティ"></a>

**実装:** [`CardGrid.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/CardGrid.astro)
`<CardGrid>`コンポーネントは以下のプロパティを受け入れます：
### `stagger` <a id="stagger"></a>

**型:** `boolean`
グリッド内のカードをずらすかどうかを定義します。