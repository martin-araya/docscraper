---
title: タブ | Starlight
source_url: https://starlight.astro.build/ja/components/tabs
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:31.376297Z'
content_hash: 8b8c02a42e7af455482b5e3e317e53c69d386fb86447c8a7bcc3957ccea0896c
breadcrumbs: []
parent: null
order: 324
license: null
---

# タブ <a id="_top"></a>

タブインターフェースを作成するには、`<Tabs>`と`<TabItem>`コンポーネントを使用します。
タブは、ユーザーが複数のオプションのうち1つだけを見る必要がある場合に、同等の情報をグループ化するのに便利です。
*プレビュー*

<!-- tab: 星 -->
シリウス、ベガ、ベテルギウス
<!-- tab: 衛星 -->
イオ、エウロパ、ガニメデ

## インポート <a id="インポート"></a>

```tsx
import { Tabs, TabItem } from '@astrojs/starlight/components';
```

## 使用方法 <a id="使用方法"></a>

`<Tabs>`と`<TabItem>`コンポーネントを使用してタブインターフェースを表示します。
各`<TabItem>`には、ユーザーに表示される[`label`](#label)が必要です。
<!-- tab: MDX -->

```javascript
import { Tabs, TabItem } from '@astrojs/starlight/components';
<Tabs>  <TabItem label="星">シリウス、ベガ、ベテルギウス</TabItem>  <TabItem label="衛星">イオ、エウロパ、ガニメデ</TabItem></Tabs>
```
<!-- tab: Markdoc -->

```javascript
{% tabs %}{% tabitem label="星" %}シリウス、ベガ、ベテルギウス{% /tabitem %}
{% tabitem label="衛星" %}イオ、エウロパ、ガニメデ{% /tabitem %}{% /tabs %}
```
*プレビュー*

<!-- tab: 星 -->
シリウス、ベガ、ベテルギウス
<!-- tab: 衛星 -->
イオ、エウロパ、ガニメデ

### タブを同期させる <a id="タブを同期させる"></a>

複数のタブグループを同期させるには、[`syncKey`](#synckey)属性を追加します。
ページ上のすべての`<Tabs>`に同じ`syncKey`値を設定すると、同じアクティブなラベルが表示されます。
これにより、読者は一度選択（例: オペレーティングシステムやパッケージマネージャー）すると、その選択がページを移動しても保持されます。
関連するタブを同期させるには、各`<Tabs>`コンポーネントに同じ`syncKey`プロパティを追加し、同じ`<TabItem>`ラベルを使用してください。
<!-- tab: MDX -->

```javascript
import { Tabs, TabItem } from '@astrojs/starlight/components';
_いくつかの星:_
<Tabs syncKey="constellations">  <TabItem label="オリオン座">ベラトリックス、リゲル、ベテルギウス</TabItem>  <TabItem label="ふたご座">ポルックス、カストルA、カストルB</TabItem></Tabs>
_いくつかのエキソプラネット:_
<Tabs syncKey="constellations">  <TabItem label="オリオン座">HD 34445 b、グリーゼ 179 b、Wasp-82 b</TabItem>  <TabItem label="ふたご座">ポルックスb、HAT-P-24b、HD 50554 b</TabItem></Tabs>
```
<!-- tab: Markdoc -->

```text
_いくつかの星:_
{% tabs syncKey="constellations" %}{% tabitem label="オリオン座" %}ベラトリックス、リゲル、ベテルギウス{% /tabitem %}
{% tabitem label="ふたご座" %}ポルックス、カストルA、カストルB{% /tabitem %}{% /tabs %}
_いくつかのエキソプラネット:_
{% tabs syncKey="constellations" %}{% tabitem label="オリオン座" %}HD 34445 b、グリーゼ 179 b、Wasp-82 b{% /tabitem %}
{% tabitem label="ふたご座" %}ポルックスb、HAT-P-24b、HD 50554 b{% /tabitem %}{% /tabs %}
```
*プレビュー*

*いくつかの星:*
<!-- tab: オリオン座 -->
ベラトリックス、リゲル、ベテルギウス
<!-- tab: ふたご座 -->
ポルックス、カストルA、カストルB

*いくつかのエキソプラネット:*
<!-- tab: オリオン座 -->
HD 34445 b、グリーゼ 179 b、Wasp-82 b
<!-- tab: ふたご座 -->
ポルックスb、HAT-P-24b、HD 50554 b

### タブにアイコンを追加する <a id="タブにアイコンを追加する"></a>

[`icon`](#icon)属性を使用してタブ項目にアイコンを追加し、[Starlightの組み込みアイコン](/ja/reference/icons/#%E3%81%99%E3%81%B9%E3%81%A6%E3%81%AE%E3%82%A2%E3%82%A4%E3%82%B3%E3%83%B3)の名前を指定して、ラベルの横にアイコンを表示します。
<!-- tab: MDX -->

```javascript
import { Tabs, TabItem } from '@astrojs/starlight/components';
<Tabs>  <TabItem label="星" icon="star">    シリウス、ベガ、ベテルギウス  </TabItem>  <TabItem label="衛星" icon="moon">    イオ、エウロパ、ガニメデ  </TabItem></Tabs>
```
<!-- tab: Markdoc -->

```javascript
{% tabs %}{% tabitem label="星" icon="star" %}シリウス、ベガ、ベテルギウス{% /tabitem %}
{% tabitem label="衛星" icon="moon" %}イオ、エウロパ、ガニメデ{% /tabitem %}{% /tabs %}
```
*プレビュー*

<!-- tab: 星 -->

シリウス、ベガ、ベテルギウス
<!-- tab: 衛星 -->

イオ、エウロパ、ガニメデ
## `<Tabs>` プロパティ <a id="tabs-プロパティ"></a>

**実装:** [`Tabs.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Tabs.astro)
`<Tabs>`コンポーネントは複数の`<TabItem>`コンポーネントをグループ化し、以下のプロパティを受け付けます。
### `syncKey` <a id="synckey"></a>

**型:** `string`
複数のページにわたってタブグループを同期させるためのキー。
## `<TabItem>` プロパティ <a id="tabitem-プロパティ"></a>

**実装:** [`TabItem.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/TabItem.astro)
タブは複数のタブ項目から構成され、それぞれ以下のプロパティを持ちます。
### `label` <a id="label"></a>

**必須**  

**型:** `string`
タブ項目には、タブに表示されるテキストを指定する`label`属性が必要です。
### `icon` <a id="icon"></a>

**型:** `string`
各タブ項目には、ラベルの横に表示される[Starlightに組み込まれたアイコン](/ja/reference/icons/#%E3%81%99%E3%81%B9%E3%81%A6%E3%81%AE%E3%82%A2%E3%82%A4%E3%82%B3%E3%83%B3)を指定する`icon`属性を設定できます。