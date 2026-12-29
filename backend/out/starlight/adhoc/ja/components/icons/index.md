---
title: アイコン | Starlight
source_url: https://starlight.astro.build/ja/components/icons
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:40.919762Z'
content_hash: 895355f9a0669374728b13dc29a916225f8a9943beea41cec5a80a18acb5103f
breadcrumbs: []
parent: null
order: 320
license: null
---

# アイコン <a id="_top"></a>

Starlightの[組み込みアイコンセット](/ja/reference/icons/#%E3%81%99%E3%81%B9%E3%81%A6%E3%81%AE%E3%82%A2%E3%82%A4%E3%82%B3%E3%83%B3)からアイコンを表示するには、`<Icon>`コンポーネントを使用します。
*プレビュー*

## インポート <a id="インポート"></a>

```tsx
import { Icon } from '@astrojs/starlight/components';
```

## 使用方法 <a id="使用方法"></a>

`<Icon>`コンポーネントを使用してアイコンを表示します。アイコンには[`name`](#name)が必要で、これは[Starlightの組み込みアイコン](/ja/reference/icons/#%E3%81%99%E3%81%B9%E3%81%A6%E3%81%AE%E3%82%A2%E3%82%A4%E3%82%B3%E3%83%B3)のいずれかに設定されます。また、オプションでスクリーンリーダー向けに[`label`](#label)を追加して文脈を提供することができます。
<!-- tab: MDX -->

```javascript
import { Icon } from '@astrojs/starlight/components';
<Icon name="star" /><Icon name="starlight" label="Starlightのロゴ" />
```
<!-- tab: Markdoc -->

```javascript
{% icon name="star" /%}{% icon name="starlight" label="Starlightのロゴ" /%}
```
*プレビュー*

### アイコンのカスタマイズ <a id="アイコンのカスタマイズ"></a>

[`size`](#size)や[`color`](#color)属性を使用して、CSS単位やカラーバリューを使ってアイコンの外観を調整できます。また、[`class`](#class)属性を使用してカスタムCSSクラスをアイコンに追加することができます。
<!-- tab: MDX -->

```javascript
import { Icon } from '@astrojs/starlight/components';
<Icon name="star" color="goldenrod" size="2rem" /><Icon name="rocket" color="var(--sl-color-text-accent)" />
```
<!-- tab: Markdoc -->

```javascript
{% icon name="star" color="goldenrod" size="2rem" /%}{% icon name="rocket" color="var(--sl-color-text-accent)" /%}
```
*プレビュー*

## `<Icon>` プロパティ <a id="icon-プロパティ"></a>

**実装:** [`Icon.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Icon.astro)
`<Icon>`コンポーネントは以下のプロパティを受け付けます。
### `name` <a id="name"></a>

**必須**  

**型:** [`StarlightIcon`](/ja/reference/icons/#starlighticon-%E5%9E%8B)
表示するアイコンの名前を[Starlightの組み込みアイコン](/ja/reference/icons/#%E3%81%99%E3%81%B9%E3%81%A6%E3%81%AE%E3%82%A2%E3%82%A4%E3%82%B3%E3%83%B3)の1つに設定します。
### `label` <a id="label"></a>

**型:** `string`
スクリーンリーダーなどの支援技術に文脈を提供するためのオプションのラベル。
`label`が設定されていない場合、アイコンは支援技術から完全に隠されます。この場合、アイコンがなくても文脈が理解できることを確認してください。例えば、アイコンのみが含まれるリンクには、アクセシビリティを確保するために`label`属性が**必ず**含まれている必要がありますが、リンクにテキストが含まれ、アイコンが純粋に装飾的なものである場合は、`label`を省略することが理にかなっています。
### `size` <a id="size"></a>

**型:** `string`
CSS単位でアイコンのサイズを指定します。
### `color` <a id="color"></a>

**型:** `string`
CSSカラーバリューを使用してアイコンの色を指定します。
### `class` <a id="class"></a>

**型:** `string`
アイコンにカスタムCSSクラスを追加します。