---
title: 補足情報 | Starlight
source_url: https://starlight.astro.build/ja/components/asides
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:14.604628Z'
content_hash: ca114299bbf36be237c268e8299bd556c363d5bcb7d7e7c29da0e20efa7549ff
breadcrumbs: []
parent: null
order: 314
license: null
---

# 補足情報 <a id="_top"></a>

ページのメインコンテンツの横に補足情報を表示するには、`<Aside>`コンポーネントを使用します。
*プレビュー*

## インポート <a id="インポート"></a>

```tsx
import { Aside } from '@astrojs/starlight/components';
```

## 使用方法 <a id="使用方法"></a>

`<Aside>`コンポーネントを使用して補足情報（「アドモニション」や「コールアウト」とも呼ばれる）を表示します。
`<Aside>`にはオプションの[`type`](#type)属性があり、これによって補足情報の色、アイコン、およびデフォルトのタイトルが制御されます。
<!-- tab: MDX -->

```javascript
import { Aside } from '@astrojs/starlight/components';
<Aside>補足情報のコンテンツ。</Aside>
<Aside type="caution">注意が必要なコンテンツ。</Aside>
<Aside type="tip">
補足情報には他のコンテンツも対応しています。
``` js// たとえば、コードスニペットなど。```
</Aside>
<Aside type="danger">パスワードを誰にも教えないでください。</Aside>
```
<!-- tab: Markdoc -->

```javascript
{% aside %}補足情報のコンテンツ。{% /aside %}
{% aside type="caution" %}注意が必要なコンテンツ。{% /aside %}
{% aside type="tip" %}補足情報には他のコンテンツも対応しています。
``` js// たとえば、コードスニペットなど。```{% /aside %}
{% aside type="danger" %}パスワードを誰にも教えないでください。{% /aside %}
```
*プレビュー*

Starlightは、`<Aside>`コンポーネントの代替として、MarkdownとMDXで補足情報をレンダリングするためのカスタム構文も提供しています。
カスタム構文の詳細については、[“MarkdownでのContent作成”](/ja/guides/authoring-content/#%E8%A3%9C%E8%B6%B3%E6%83%85%E5%A0%B1)ガイドを参照してください。
### カスタムタイトルの使用 <a id="カスタムタイトルの使用"></a>

[`title`](#title)属性を使用して、デフォルトの補足情報タイトルを上書きできます。
<!-- tab: MDX -->

```javascript
import { Aside } from '@astrojs/starlight/components';
<Aside type="caution" title="注意してください！">  カスタムタイトル*付きの*警告補足情報。</Aside>
```
<!-- tab: Markdoc -->

```javascript
{% aside type="caution" title="注意してください！" %}カスタムタイトル*付きの*警告補足情報。{% /aside %}
```
*プレビュー*

### カスタムアイコンの使用 <a id="カスタムアイコンの使用"></a>

[`icon`](#icon)属性を使用して、デフォルトの補足情報アイコンを上書きできます。  

値には、[Starlightの組み込みアイコン](/ja/reference/icons/#%E3%81%99%E3%81%B9%E3%81%A6%E3%81%AE%E3%82%A2%E3%82%A4%E3%82%B3%E3%83%B3)の名前を指定します。
<!-- tab: MDX -->

```javascript
import { Aside } from '@astrojs/starlight/components';
<Aside type="tip" icon="starlight">  カスタムアイコン*付きの*ヒント補足情報。</Aside>
```
<!-- tab: Markdoc -->

```javascript
{% aside type="tip" icon="starlight" %}カスタムアイコン*付きの*ヒント補足情報。{% /aside %}
```
*プレビュー*

## `<Aside>` プロパティ <a id="aside-プロパティ"></a>

**実装:** [`Aside.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Aside.astro)
`<Aside>`コンポーネントは以下のプロパティを受け入れます：
### `type` <a id="type"></a>

**型:** `'note' | 'tip' | 'caution' | 'danger'`  

**デフォルト:** `'note'`
表示する補足情報のタイプ：
- `note`補足情報（デフォルト）は青色で、情報アイコンを表示します。
- `tip`補足情報は紫色で、ロケットアイコンを表示します。
- `caution`補足情報は黄色で、三角形の警告アイコンを表示します。
- `danger`補足情報は赤色で、八角形の警告アイコンを表示します。

### `title` <a id="title"></a>

**型:** `string`
補足情報に表示するタイトル。
`title`が設定されていない場合、現在の補足情報に`type`のデフォルトタイトルが使用されます。
### `icon` <a id="icon"></a>

**型:** [`StarlightIcon`](/ja/reference/icons/#starlighticon-%E5%9E%8B)
補足情報に`icon`属性を設定して、[Starlightの組み込みアイコン](/ja/reference/icons/#%E3%81%99%E3%81%B9%E3%81%A6%E3%81%AE%E3%82%A2%E3%82%A4%E3%82%B3%E3%83%B3)の名前を指定できます。