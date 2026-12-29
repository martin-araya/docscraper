---
title: ルートデータ | Starlight
source_url: https://starlight.astro.build/ja/reference/route-data
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:08.508171Z'
content_hash: ae119c536e06f987c91f2ee5b97b23a129a30078ad374fc9a395f395db486942
breadcrumbs: []
parent: null
order: 344
license: null
---

# ルートデータ <a id="_top"></a>

Starlightのルートデータオブジェクトには、現在のページに関する情報が含まれています。Starlightのデータモデルがどのように機能するかについては、[「ルートデータ」ガイド](/ja/guides/route-data/) を参照してください。
Astroコンポーネント内では、`Astro.locals.starlightRoute`からルートデータにアクセスできます。
*src/components/Custom.astro*

```text
---const { hasSidebar } = Astro.locals.starlightRoute;---
```

[ルートミドルウェア](/ja/guides/route-data/#%E3%83%AB%E3%83%BC%E3%83%88%E3%83%87%E3%83%BC%E3%82%BF%E3%81%AE%E3%82%AB%E3%82%B9%E3%82%BF%E3%83%9E%E3%82%A4%E3%82%BA)内では、ミドルウェア関数に渡されるcontextオブジェクトからルートデータにアクセスします。
*src/routeData.ts*

```ts
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';
export const onRequest = defineRouteMiddleware((context) => {  const { hasSidebar } = context.locals.starlightRoute;});
```

## `starlightRoute` <a id="starlightroute"></a>

`starlightRoute`オブジェクトは、以下のプロパティをもちます。
### `dir` <a id="dir"></a>

**型:** `'ltr' | 'rtl'`
ページの書字方向。
### `lang` <a id="lang"></a>

**型:** `string`
このページのロケールのBCP-47言語タグ。たとえば`en`、`zh-CN`、`pt-BR`など。
### `locale` <a id="locale"></a>

**型:** `string | undefined`
言語が配信されるベースパス。ルートロケールスラグの場合は`undefined`となります。
### `siteTitle` <a id="sitetitle"></a>

**型:** `string`
このページのロケールのサイトタイトル。
### `siteTitleHref` <a id="sitetitlehref"></a>

**型:** `string`
サイトタイトルの`href`属性の値。たとえば`/`など、ホームページへのリンクとなります。多言語サイトの場合、たとえば`/en/`や`/zh-cn/`など、現在のロケールが含まれます。
### `id` <a id="id"></a>

**型:** `string`
このページのスラグ。
### `isFallback` <a id="isfallback"></a>

**型:** `boolean | undefined`
このページが現在の言語で未翻訳であり、デフォルトロケールのフォールバックコンテンツを使用している場合は`true`となります。多言語サイトでのみ使用されます。
### `entryMeta` <a id="entrymeta"></a>

**型:** `{ dir: 'ltr' | 'rtl'; lang: string }`
ページコンテンツのロケールメタデータ。ページがフォールバックコンテンツを使用している場合、トップレベルのロケール値とは異なる場合があります。
### `entry` <a id="entry"></a>

現在のページのAstroコンテンツコレクションのエントリー。`entry.data`には、現在のページのフロントマターの値が含まれます。
```ts
entry: {  data: {    title: string;    description: string | undefined;    // その他の値  }}
```

このオブジェクトの構造については、[Astroのコレクションエントリー型](https://docs.astro.build/ja/reference/modules/astro-content/#collectionentry)リファレンスを参照してください。
### `sidebar` <a id="sidebar"></a>

**型:** `Array<SidebarLink | SidebarGroup>`
ページのサイトナビゲーション用サイドバーのエントリー。
各エントリーは、サイドバーリンクまたはサイドバーグループのいずれかです。
#### `SidebarLink`型 <a id="sidebarlink型"></a>

サイドバーリンクのエントリーは、サイドバーに表示されるリンクを表わし、以下のプロパティをもちます。
##### `type` <a id="type"></a>

**型:** `'link'`
このエントリーがサイドバーリンクであることを示す型。
##### `label` <a id="label"></a>

**型:** `string`
リンクのテキスト。
##### `href` <a id="href"></a>

**型:** `string`
リンクが指すURL。
##### `isCurrent` <a id="iscurrent"></a>

**型:** `boolean`
リンクが現在のページを指している場合は`true`となります。
##### `attrs` <a id="attrs"></a>

**型:** `Record<string, string | number | boolean | undefined>`
レンダリングされる`<a>`要素に追加されるHTML属性。
##### `badge` <a id="badge"></a>

**型:** `{ text: string; variant: 'note' | 'danger' | 'success' | 'caution' | 'tip' | 'default'; class?: string } | undefined`
リンクラベルの隣に表示するバッジの設定（存在する場合）。詳細については、[`<Badge>`コンポーネントPropsのリファレンス](/ja/components/badges/#badge-%E3%83%97%E3%83%AD%E3%83%91%E3%83%86%E3%82%A3)を参照してください。
##### `autogenerate` <a id="autogenerate"></a>

**型:** `{ directory: string } | undefined`
[自動生成されたサイドバーエントリー](/ja/guides/sidebar/#%E8%87%AA%E5%8B%95%E7%94%9F%E6%88%90%E3%81%95%E3%82%8C%E3%82%8B%E3%83%AA%E3%83%B3%E3%82%AF)から作成されたリンクの場合、`directory`は設定された[`autogenerate.directory`](/ja/reference/configuration/#sidebar)の値と一致します。
[`sidebar`](/ja/reference/configuration/#sidebar)が設定されていない場合、Starlightはすべてのドキュメントページのエントリーを生成し、`directory`の値として空文字列（`''`）を使用します。
#### `SidebarGroup`型 <a id="sidebargroup型"></a>

サイドバーグループのエントリーは、サイドバーに表示されるリンクのグループを表わし、以下のプロパティをもちます。
##### `type` <a id="type-1"></a>

**型:** `'group'`
このエントリーがサイドバーグループであることを示す型。
##### `label` <a id="label-1"></a>

**型:** `string`
グループのテキスト。
##### `entries` <a id="entries"></a>

**型:** `Array<SidebarLink | SidebarGroup>`
このグループ内にネストされたサイドバーエントリー。リンクまたはグループのいずれかです。
##### `collapsed` <a id="collapsed"></a>

**型:** `boolean`
グループがデフォルトで折りたたまれているかどうか。
##### `badge` <a id="badge-1"></a>

**型:** `{ text: string; variant: 'note' | 'danger' | 'success' | 'caution' | 'tip' | 'default'; class?: string } | undefined`
グループラベルの隣に表示するバッジの設定（存在する場合）。詳細については、[`<Badge>`コンポーネントPropsのリファレンス](/ja/components/badges/#badge-%E3%83%97%E3%83%AD%E3%83%91%E3%83%86%E3%82%A3)を参照してください。
##### `autogenerate` <a id="autogenerate-1"></a>

**型:** `{ directory: string } | undefined`
[自動生成されたサイドバーエントリー](/ja/guides/sidebar/#%E8%87%AA%E5%8B%95%E7%94%9F%E6%88%90%E3%81%95%E3%82%8C%E3%82%8B%E3%83%AA%E3%83%B3%E3%82%AF)から作成されたグループの場合、`directory`は設定された[`autogenerate.directory`](/ja/reference/configuration/#sidebar)の値と一致します。
[`sidebar`](/ja/reference/configuration/#sidebar)が設定されていない場合、Starlightはすべてのドキュメントページのエントリーを生成し、`directory`の値として空文字列（`''`）を使用します。
### `hasSidebar` <a id="hassidebar"></a>

**型:** `boolean`
ページにサイドバーを表示するかどうか。
### `pagination` <a id="pagination"></a>

**型:** `{ prev: SidebarLink | undefined; next: SidebarLink | undefined }`
ページネーションの設定が有効な場合にサイドバーに表示される、前のページと次のページへのリンク。
### `toc` <a id="toc"></a>

**型:** `{ minHeadingLevel: number; maxHeadingLevel: number; items: TocItem[] } | undefined`
目次の設定が有効な場合、このページの目次。
### `headings` <a id="headings"></a>

**型:** `{ depth: number; slug: string; text: string }[]`
現在のページから抽出されたすべてのMarkdown見出しの配列。Starlightの設定オプションをもとに目次コンポーネントを作成したい場合は、[`toc`](#toc)を使用してください。
### `lastUpdated` <a id="lastupdated"></a>

**型:** `Date | undefined`
最終更新日の設定が有効な場合、このページが最後に更新された日時を表わすJavaScriptの`Date`オブジェクト。
### `editUrl` <a id="editurl"></a>

**型:** `URL | undefined`
ページの編集設定が有効な場合、このページを編集可能なアドレスの`URL`オブジェクト。
### `head` <a id="head"></a>

**型:** [`HeadConfig[]`](/ja/reference/configuration/#headconfig)
現在のページの`<head>`に含めるすべてのタグの配列。`<title>`や`<meta charset="utf-8">`などの重要なタグが含まれます。
## ユーティリティ <a id="ユーティリティ"></a>

### `defineRouteMiddleware()` <a id="defineroutemiddleware"></a>

ルートミドルウェアモジュールに型を付けるには、`defineRouteMiddleware()`ユーティリティを使用します。
*src/routeData.ts*

```ts
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';
export const onRequest = defineRouteMiddleware((context) => {  // ...});
```

### `StarlightRouteData`型 <a id="starlightroutedata型"></a>

Starlightのルートデータを扱うコードを書く場合は、`StarlightRouteData`型をインポートして`Astro.locals.starlightRoute`の型定義に合わせることができます。
以下の例では、`usePageTitleInTOC()`関数がルートデータを更新し、目次の最初の項目のラベルとして現在のページのタイトルを使用することで、デフォルトの「概要」ラベルを置き換えます。`StarlightRouteData`型により、ルートデータの変更が正しいかどうかを確認できます。
*src/route-utils.ts*

```ts
import type { StarlightRouteData } from '@astrojs/starlight/route-data';
export function usePageTitleInTOC(starlightRoute: StarlightRouteData) {  const overviewLink = starlightRoute.toc?.items[0];  if (overviewLink) {    overviewLink.text = starlightRoute.entry.data.title;  }}
```

この関数は次のようにルートミドルウェアから呼び出すことができます。
*src/route-middleware.ts*

```ts
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';import { usePageTitleInTOC } from './route-utils';
export const onRequest = defineRouteMiddleware((context) => {  usePageTitleInTOC(context.locals.starlightRoute);});
```