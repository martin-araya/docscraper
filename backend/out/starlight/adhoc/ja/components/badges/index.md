---
title: バッジ | Starlight
source_url: https://starlight.astro.build/ja/components/badges
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:14.315914Z'
content_hash: 2d7ba1c6f3028612908fb89a740566a82fe568a859fd571334fd6494395a87c7
breadcrumbs: []
parent: null
order: 315
license: null
---

# バッジ <a id="_top"></a>

ステータスやカテゴリーのような小さな情報を表示するには、`<Badge>`コンポーネントを使用します。
*プレビュー*
新着

## インポート <a id="インポート"></a>

```tsx
import { Badge } from '@astrojs/starlight/components';
```

## 使用方法 <a id="使用方法"></a>

バッジを表示するには、`<Badge>`コンポーネントを使用し、表示したい内容を[`text`](#text)属性に渡します。
デフォルトでは、バッジはサイトのテーマのアクセントカラーを使用します。
組み込みのバッジカラーを使用するには、[`variant`](#variant)属性をサポートされている値のいずれかに設定します。
<!-- tab: MDX -->

```javascript
import { Badge } from '@astrojs/starlight/components';
- <Badge text="ノート" variant="note" />- <Badge text="成功" variant="success" />- <Badge text="ヒント" variant="tip" />- <Badge text="注意" variant="caution" />- <Badge text="危険" variant="danger" />
```
<!-- tab: Markdoc -->

```text
- {% badge text="ノート" variant="note" /%}- {% badge text="危険" variant="success" /%}- {% badge text="ヒント" variant="tip" /%}- {% badge text="注意" variant="caution" /%}- {% badge text="危険" variant="danger" /%}
```
*プレビュー*

- 
ノート

- 
成功

- 
ヒント

- 
注意

- 
危険


### 異なるサイズの使用 <a id="異なるサイズの使用"></a>

[`size`](#size)属性を使用してバッジのテキストサイズを制御します。
<!-- tab: MDX -->

```javascript
import { Badge } from '@astrojs/starlight/components';
- <Badge text="新着" size="small" />- <Badge text="新着かつ改良" size="medium" />- <Badge text="新着、改良、もっと大きく" size="large" />
```
<!-- tab: Markdoc -->

```text
- {% badge text="新着" size="small" /%}- {% badge text="新着かつ改良" size="medium" /%}- {% badge text="新着、改良、もっと大きく" size="large" /%}
```
*プレビュー*

- 
新着

- 
新着かつ改良

- 
新着、改良、もっと大きく


### バッジのカスタマイズ <a id="バッジのカスタマイズ"></a>

カスタムCSSを使用して、`class`や`style`などの他の`<span>`属性を使用してバッジをカスタマイズします。
<!-- tab: MDX -->

```javascript
import { Badge } from '@astrojs/starlight/components';
<Badge text="カスタム" variant="success" style={{ fontStyle: 'italic' }} />
```
<!-- tab: Markdoc -->

```javascript
{% badge text="カスタム" variant="success" style="font-style: italic;" /%}
```
*プレビュー*
カスタム

## `<Badge>` プロパティ <a id="badge-プロパティ"></a>

**実装:** [`Badge.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Badge.astro)
`<Badge>`コンポーネントは、以下のプロパティおよびその他の[`<span>`要素の属性](https://developer.mozilla.org/ja/docs/Web/HTML/Global_attributes)を受け付けます。
### `text` <a id="text"></a>

**必須**  

**型:** `string`
バッジに表示するテキスト内容。
### `variant` <a id="variant"></a>

**型:** `'note' | 'danger' | 'success' | 'caution' | 'tip' | 'default'`  

**デフォルト:** `'default'`
使用するバッジのカラーバリアント: `note` (青), `tip` (紫), `danger` (赤), `caution` (オレンジ), `success` (緑), または `default` (テーマのアクセントカラー)。
### `size` <a id="size"></a>

**型:** `'small' | 'medium' | 'large'`
表示するバッジのサイズを定義します。