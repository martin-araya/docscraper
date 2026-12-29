---
title: フロントマター | Starlight
source_url: https://starlight.astro.build/ja/reference/frontmatter
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:09.799200Z'
content_hash: 41cba23ebfa6bdc310df90c9ed4021faf82cd510db7b51458df0e3e4adb583f0
breadcrumbs: []
parent: null
order: 340
license: null
---

# フロントマター <a id="_top"></a>

Starlightでは、フロントマターに値を設定することで、MarkdownとMDXのページを個別にカスタマイズできます。たとえば通常のページでは、`title`と`description`フィールドを設定します。
*src/content/docs/example.md*

```md
---title: このプロジェクトについてdescription: 私が取り組んでいるプロジェクトについてもっと知る。---
概要ページへようこそ！
```

## フロントマターのフィールド <a id="フロントマターのフィールド"></a>

### `title`（必須） <a id="title必須"></a>

**type:** `string`
すべてのページにタイトルを指定する必要があります。これは、ページの上部、ブラウザのタブ、およびページのメタデータとして表示されます。
### `description` <a id="description"></a>

**type:** `string`
ページに関する説明文はページのメタデータとして使用され、また検索エンジンやソーシャルメディアのプレビューでも使用されます。
### `slug` <a id="slug"></a>

**type**: `string`
ページのスラグを上書きします。詳しくは、Astroドキュメントの[「カスタムIDの定義」](https://docs.astro.build/ja/guides/content-collections/#defining-custom-ids)を参照してください。
### `editUrl` <a id="editurl"></a>

**type:** `string | boolean`
を上書きします。`false`を設定して特定のページの「ページを編集」リンクを無効にするか、あるいはこのページのコンテンツを編集する代替URLを指定します。
### `head` <a id="head"></a>

**type:** [`HeadConfig[]`](/ja/reference/configuration/#headconfig)
フロントマターの`head`フィールドを使用して、ページの`<head>`にタグを追加できます。これにより、カスタムスタイル、メタデータ、またはその他のタグを単一のページに追加できます。[グローバルの`head`オプション](/ja/reference/configuration/#head)と同様です。
*src/content/docs/example.md*

```md
---title: 私たちについてhead:  # カスタム<title>タグを使う  - tag: title    content: カスタムのタイトル---
```

### `tableOfContents` <a id="tableofcontents"></a>

**type:** `false | { minHeadingLevel?: number; maxHeadingLevel?: number; }`
[グローバルの`tableOfContents`設定](/ja/reference/configuration/#tableofcontents)を上書きします。表示したい見出しのレベルをカスタマイズするか、あるいは`false`に設定して目次を非表示とします。
*src/content/docs/example.md*

```md
---title: 目次にH2のみを表示するページtableOfContents:  minHeadingLevel: 2  maxHeadingLevel: 2---
```

*src/content/docs/example.md*

```md
---title: 目次のないページtableOfContents: false---
```

### `template` <a id="template"></a>

**type:** `'doc' | 'splash'`  

**default:** `'doc'`
ページのレイアウトテンプレートを設定します。ページはデフォルトで`'doc'`レイアウトを使用します。ランディングページ向けにサイドバーのない幅広のレイアウトを使用するには、`'splash'`を設定します。
### `hero` <a id="hero"></a>

**type:** [`HeroConfig`](#heroconfig)
ヒーローコンポーネントをページの上部に追加します。`template: splash`との相性が良いでしょう。
リポジトリからの画像の読み込みなど、よく使われるオプションの設定例は以下となります。
*src/content/docs/example.md*

```md
---title: 私のホームページtemplate: splashhero:  title: '私のプロジェクト: 最高品質を、最速で'  tagline: 瞬く間に月まで一往復。  image:    alt: キラリと光る、鮮やかなロゴ    file: ../../assets/logo.png  actions:    - text: もっと知りたい      link: /getting-started/      icon: right-arrow    - text: GitHubで見る      link: https://github.com/astronaut/my-project      icon: external      variant: minimal      attrs:        rel: me---
```

ライトモードとダークモードで、異なるバージョンのヒーロー画像を表示できます。
*src/content/docs/example.md*

```md
---hero:  image:    alt: キラリと光る、鮮やかなロゴ    dark: ../../assets/logo-dark.png    light: ../../assets/logo-light.png---
```

#### `HeroConfig` <a id="heroconfig"></a>

```ts
interface HeroConfig {  title?: string;  tagline?: string;  image?:    | {        // リポジトリ内の画像への相対パス。        file: string;        // この画像を支援技術からアクセス可能にするための代替テキスト。        alt?: string;      }    | {        // ダークモードで使用する、リポジトリ内の画像への相対パス。        dark: string;        // ライトモードで使用する、リポジトリ内の画像への相対パス。        light: string;        // この画像を支援技術からアクセス可能にするための代替テキスト。        alt?: string;      }    | {        // 画像のスロットに使用する生のHTML。        // カスタムの`<img>`タグやインラインの`<svg>`などが使えます。        html: string;      };  actions?: Array<{    text: string;    link: string;    variant?: 'primary' | 'secondary' | 'minimal';    icon?: string;    attrs?: Record<string, string | number | boolean>;  }>;}
```

### `banner` <a id="banner"></a>

**type:** `{ content: string }`
ページの上部にお知らせ用のバナーを表示します。
`content`の値には、リンクやその他のコンテンツ用のHTMLを含められます。たとえば以下のページでは、`example.com`へのリンクを含むバナーを表示しています。
*src/content/docs/example.md*

```md
---title: バナーを含むページbanner:  content: |    素晴らしいサイトをリリースしました！    <a href="https://example.com">確認してみてください</a>---
```

### `lastUpdated` <a id="lastupdated"></a>

**type:** `Date | boolean`
[グローバルの`lastUpdated`オプション](/ja/reference/configuration/#lastupdated)を上書きします。日付を指定する場合は有効な[YAMLタイムスタンプ](https://yaml.org/type/timestamp.html)である必要があり、ページのGit履歴に保存されている日付を上書きします。
*src/content/docs/example.md*

```md
---title: 最終更新日をカスタマイズしたページlastUpdated: 2022-08-09---
```

### `prev` <a id="prev"></a>

**type:** `boolean | string | { link?: string; label?: string }`
[グローバルの`pagination`オプション](/ja/reference/configuration/#pagination)を上書きします。文字列を指定すると生成されるリンクテキストが置き換えられ、オブジェクトを指定するとリンクとテキストの両方を上書きできます。
*src/content/docs/example.md*

```md
---# 前のページへのリンクを非表示にするprev: false---
```

*src/content/docs/example.md*

```md
---# 前のページへのリンクテキストを上書きするprev: チュートリアルを続ける---
```

*src/content/docs/example.md*

```md
---# 前のページへのリンクとテキストを上書きするprev:  link: /unrelated-page/  label: その他のページをチェックする---
```

### `next` <a id="next"></a>

**type:** `boolean | string | { link?: string; label?: string }`
次のページへのリンクに対して、[`prev`](#prev)と同様の設定ができます。
*src/content/docs/example.md*

```md
---# 次のページへのリンクを非表示にするnext: false---
```

### `pagefind` <a id="pagefind"></a>

**type:** `boolean`  

**default:** `true`
ページを[Pagefind](https://pagefind.app/)の検索インデックスに含めるかどうかを設定します。ページを検索結果から除外するには、`false`に設定します。
*src/content/docs/example.md*

```md
---# このページを検索インデックスから外すpagefind: false---
```

### `draft` <a id="draft"></a>

**type:** `boolean`  

**default:** `false`
このページをドラフトとしてマークし、[本番ビルド](https://docs.astro.build/ja/reference/cli-reference/#astro-build)から除外するかどうかを設定します。ページをドラフトとしてマークし、開発中にのみ表示するには`true`に設定します。
*src/content/docs/example.md*

```md
---# 本番ビルドからこのページを除外しますdraft: true---
```

ドラフトページはビルド出力に含まれないため、[スラグ](/ja/guides/sidebar/#%E5%86%85%E9%83%A8%E3%83%AA%E3%83%B3%E3%82%AF)を使用してサイトのサイドバー設定に直接追加することはできません。[自動生成されるサイドバーリンク](/ja/guides/sidebar/#%E8%87%AA%E5%8B%95%E7%94%9F%E6%88%90%E3%81%95%E3%82%8C%E3%82%8B%E3%83%AA%E3%83%B3%E3%82%AF)に使用されるディレクトリ内のドラフトページは、本番ビルドでは自動的に除外されます。
### `sidebar` <a id="sidebar"></a>

**type:** [`SidebarConfig`](#sidebarconfig)
自動生成されるリンクのグループを使用している際に、[サイドバー](/ja/reference/configuration/#sidebar)にページをどのように表示するかを設定します。
#### `SidebarConfig` <a id="sidebarconfig"></a>

```ts
interface SidebarConfig {  label?: string;  order?: number;  hidden?: boolean;  badge?: string | BadgeConfig;  attrs?: Record<string, string | number | boolean | undefined>;}
```

#### `label` <a id="label"></a>

**type:** `string`  

**default:** ページの[`title`](#title%E5%BF%85%E9%A0%88)
自動生成されるリンクのグループ内に表示される、ページのサイドバー上でのラベルを設定します。
*src/content/docs/example.md*

```md
---title: このプロジェクトについてsidebar:  label: 概要---
```

#### `order` <a id="order"></a>

**type:** `number`
自動生成されるリンクのグループをソートする際の、このページの順番を設定します。小さな数値ほどリンクグループの上部に表示されます。
*src/content/docs/example.md*

```md
---title: 最初に表示するページsidebar:  order: 1---
```

#### `hidden` <a id="hidden"></a>

**type:** `boolean`
**default:** `false`
自動生成されるサイドバーのグループにこのページを含めないようにします。
*src/content/docs/example.md*

```md
---title: 自動生成されるサイドバーで非表示にするページsidebar:  hidden: true---
```

#### `badge` <a id="badge"></a>

**type:** `string | BadgeConfig`
自動生成されるリンクのグループに表示されたとき、サイドバーのページにバッジを追加します。文字列を使用すると、バッジはデフォルトのアクセントカラーで表示されます。オプションで、`text`と`variant`、`class`フィールドをもつ[`BadgeConfig`オブジェクト](/ja/reference/configuration/#badgeconfig)を渡してバッジをカスタマイズできます。
*src/content/docs/example.md*

```md
---title: バッジを含むページsidebar:  # サイトのアクセントカラーに合わせたデフォルトのバリアントを使用します  badge: New---
```

*src/content/docs/example.md*

```md
---title: バッジを含むページsidebar:  badge:    text: 実験的    variant: caution---
```

#### `attrs` <a id="attrs"></a>

**type:** `Record<string, string | number | boolean | undefined>`
自動生成されるリンクのグループ内に表示されるサイドバーのページリンクに追加するHTML属性。このページが属する自動生成グループに[`autogenerate.attrs`](/ja/guides/sidebar/#%E8%87%AA%E5%8B%95%E7%94%9F%E6%88%90%E3%81%95%E3%82%8C%E3%82%8B%E3%83%AA%E3%83%B3%E3%82%AF%E3%81%AE%E3%82%AB%E3%82%B9%E3%82%BF%E3%83%A0html%E5%B1%9E%E6%80%A7)が設定されている場合、フロントマターの属性はグループの属性とマージされます。
*src/content/docs/example.md*

```md
---title: 新しいタブで開くページsidebar:  # 新しいタブでページを開きます  attrs:    target: _blank---
```

## フロントマタースキーマをカスタマイズする <a id="フロントマタースキーマをカスタマイズする"></a>

Starlightの`docs`コンテンツコレクションのフロントマタースキーマは、`docsSchema()`ヘルパーを使用して`src/content.config.ts`で設定されています。
*src/content.config.ts*

```ts
import { defineCollection } from 'astro:content';import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';import { docsSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),};
```

コンテンツコレクションのスキーマについて詳しくは、Astroドキュメントの[「コレクションスキーマの定義」](https://docs.astro.build/ja/guides/content-collections/#defining-the-collection-schema)を参照してください。
`docsSchema()`は以下のオプションを受け取ります。
### `extend` <a id="extend"></a>

**type:** ZodスキーマまたはZodスキーマを返す関数  

**default:** `z.object({})`
`docsSchema()`のオプションで`extend`を設定すると、Starlightのスキーマを追加のフィールドで拡張できます。値は[Zodスキーマ](https://docs.astro.build/ja/guides/content-collections/#zod%E3%81%AB%E3%82%88%E3%82%8B%E3%83%87%E3%83%BC%E3%82%BF%E5%9E%8B%E3%81%AE%E5%AE%9A%E7%BE%A9)である必要があります。
次の例では、`description`を必須にするために厳し目の型を指定し、さらにオプションの`category`フィールドを新規追加しています。
*src/content.config.ts*

```ts
import { defineCollection } from 'astro:content';import { z } from 'astro/zod';import { docsLoader } from '@astrojs/starlight/loaders';import { docsSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({    loader: docsLoader(),    schema: docsSchema({      extend: z.object({        // 組み込みのフィールドをオプションから必須に変更します。        description: z.string(),        // 新しいフィールドをスキーマに追加します。        category: z.enum(['tutorial', 'guide', 'reference']).optional(),      }),    }),  }),};
```

[Astroの`image()`ヘルパー](https://docs.astro.build/ja/guides/images/#%E3%82%B3%E3%83%B3%E3%83%86%E3%83%B3%E3%83%84%E3%82%B3%E3%83%AC%E3%82%AF%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%A8%E7%94%BB%E5%83%8F)を利用するには、拡張したスキーマを返す関数を使用します。
*src/content.config.ts*

```ts
import { defineCollection } from 'astro:content';import { z } from 'astro/zod';import { docsLoader } from '@astrojs/starlight/loaders';import { docsSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({    loader: docsLoader(),    schema: docsSchema({      extend: ({ image }) => {        return z.object({          // ローカルの画像へと解決されるフィールドを追加します。          cover: image(),        });      },    }),  }),};
```