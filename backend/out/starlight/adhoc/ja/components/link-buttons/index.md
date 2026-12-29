---
title: リンクボタン | Starlight
source_url: https://starlight.astro.build/ja/components/link-buttons
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:32.695151Z'
content_hash: 51652fb7b615a1575b1304bc7d2ce53df7089cebcee6f57bda48205e886aa907
breadcrumbs: []
parent: null
order: 321
license: null
---

# リンクボタン <a id="_top"></a>

視覚的に目立つコールトゥアクションリンクを表示するには、`<LinkButton>`コンポーネントを使用します。
*プレビュー*
[ドキュメントを読む](/ja/getting-started/)

## インポート <a id="インポート"></a>

```tsx
import { LinkButton } from '@astrojs/starlight/components';
```

## 使用方法 <a id="使用方法"></a>

`<LinkButton>`コンポーネントを使用して、視覚的に目立つコールトゥアクションリンクを表示します。
リンクボタンは、ユーザーを最も関連性の高いコンテンツやアクションにつなげるために便利で、ランディングページなどでよく使用されます。
`<LinkButton>`には[`href`](#href)属性が必要です。
オプションとして、[`variant`](#variant)属性を使用して、ボタンの外観をカスタマイズできます。`variant`属性には`primary`（デフォルト）、`secondary`、`minimal`のいずれかを指定できます。
<!-- tab: MDX -->

```javascript
import { LinkButton } from '@astrojs/starlight/components';
<LinkButton href="/ja/getting-started/">始めましょう</LinkButton><LinkButton href="/ja/reference/configuration/" variant="secondary">  設定リファレンス</LinkButton>
```
<!-- tab: Markdoc -->

```javascript
{% linkbutton href="/ja/getting-started/" %}始めましょう{% /linkbutton %}
{% linkbutton href="/ja/reference/configuration/" variant="secondary" %}設定リファレンス{% /linkbutton %}
```
*プレビュー*
[始めましょう](/ja/getting-started/)
[設定リファレンス](/ja/reference/configuration/)

### リンクボタンにアイコンを追加する <a id="リンクボタンにアイコンを追加する"></a>

[`icon`](#icon)属性を使用して、リンクボタンにアイコンを追加できます。これは、[Starlightの組み込みアイコン](/ja/reference/icons/#%E3%81%99%E3%81%B9%E3%81%A6%E3%81%AE%E3%82%A2%E3%82%A4%E3%82%B3%E3%83%B3)の名前を指定します。
[`iconPlacement`](#iconplacement)属性を使用すると、アイコンをテキストの前に配置することができ、デフォルトでは`end`（後ろ）ですが、`start`（前）に設定できます。
<!-- tab: MDX -->

```javascript
import { LinkButton } from '@astrojs/starlight/components';
<LinkButton  href="https://docs.astro.build/ja/"  variant="secondary"  icon="external"  iconPlacement="start">  Astroに関連するドキュメント</LinkButton>
```
<!-- tab: Markdoc -->

```javascript
{% linkbutton   href="https://docs.astro.build/ja/"   variant="secondary"   icon="external"   iconPlacement="start" %}Astroに関連するドキュメント{% /linkbutton %}
```
*プレビュー*
[Astroに関連するドキュメント](https://docs.astro.build/ja/)

## `<LinkButton>` プロパティ <a id="linkbutton-プロパティ"></a>

**実装:** [`LinkButton.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/LinkButton.astro)
`<LinkButton>`コンポーネントは以下のプロパティを受け付け、[他の`<a>`要素の属性](https://developer.mozilla.org/ja/docs/Web/HTML/Element/a)も使用できます。
### `href` <a id="href"></a>

**必須**  

**型:** `string`
リンクボタンが指すURL。
### `variant` <a id="variant"></a>

**型:** `'primary' | 'secondary' | 'minimal'`  

**デフォルト:** `'primary'`
リンクボタンの外観。
`primary`はテーマのアクセントカラーを使用して目立つコールトゥアクションリンクを作成し、`secondary`はそれほど目立たないリンク、`minimal`は最小限のスタイルのリンクを作成します。
### `icon` <a id="icon"></a>

**型:** `string`
リンクボタンにアイコンを含めるための属性。これは[Starlightの組み込みアイコン](/ja/reference/icons/#%E3%81%99%E3%81%B9%E3%81%A6%E3%81%AE%E3%82%A2%E3%82%A4%E3%82%B3%E3%83%B3)の名前を指定します。
### `iconPlacement` <a id="iconplacement"></a>

**型:** `'start' | 'end'`  

**デフォルト:** `'end'`
アイコンの配置をテキストの前後どちらにするかを指定します。