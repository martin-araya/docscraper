---
title: ページ | Starlight
source_url: https://starlight.astro.build/ja/guides/pages
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:31.208736Z'
content_hash: cef0ef45b58152ddfbca4fddfd4becf07033a4c85042c9b0fc56727ae91c85a5
breadcrumbs: []
parent: null
order: 333
license: null
---

# ページ <a id="_top"></a>

Starlightは、Markdownのフロントマターにより提供される柔軟なオプションを使用して、コンテンツに基づいてサイトのHTMLページを生成します。さらにStarlightプロジェクトは、[Astroの強力なページ生成ツール](https://docs.astro.build/ja/basics/astro-pages/)に完全にアクセスできます。このガイドでは、Starlightのページ生成の仕組みについて説明します。
## コンテンツページ <a id="コンテンツページ"></a>

### ファイルフォーマット <a id="ファイルフォーマット"></a>

Starlightは、設定なしでMarkdownとMDXによってコンテンツを作成できます。Markdocのサポートを追加するには、[Markdocガイド](/ja/guides/authoring-content/#markdoc)に従ってください。
### ページの追加 <a id="ページの追加"></a>

`.md`または`.mdx`ファイルを`src/content/docs/`に作成することで、サイトに新しいページを追加できます。サブフォルダを使用してファイルを整理し、複数のパスセグメントを作成できます。
たとえば次のファイル構造は、`example.com/hello-world`と`example.com/reference/faq`にページを生成します。
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - hello-world.md
      - 

> **reference/**

        - faq.md

### 型安全なフロントマター <a id="型安全なフロントマター"></a>

すべてのStarlightページは、ページの表示方法を制御するためのカスタマイズ可能な[共通のフロントマタープロパティ](/ja/reference/frontmatter/)を共有しています。
```md
---title: こんにちは、世界！description: これは私のStarlight製サイトのページです---
```

何か重要なことを忘れてしまっていても、Starlightがあなたに教えてくれるでしょう。
## カスタムページ <a id="カスタムページ"></a>

発展的なユースケースとしては、`src/pages/`ディレクトリを作成しておこなうカスタムページの追加があります。`src/pages/`ディレクトリは[Astroのファイルベースルーティング](https://docs.astro.build/ja/basics/astro-pages/#%E3%83%95%E3%82%A1%E3%82%A4%E3%83%AB%E3%83%99%E3%83%BC%E3%82%B9%E3%83%AB%E3%83%BC%E3%83%86%E3%82%A3%E3%83%B3%E3%82%B0)を使用しており、他のページフォーマットに加えて`.astro`ファイルをサポートしています。これは、完全にカスタムのレイアウトでページを作成したり、異なるデータソースからページを生成する必要がある場合に役立ちます。
たとえば以下のプロジェクトは、`src/content/docs/`のMarkdownコンテンツと、`src/pages/`のAstroとHTMLルートを混在させています。
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - hello-world.md
  - 

> **pages/**

    - custom.astro
    - archived.html

詳しくは[Astroドキュメントの「ページ」ガイド](https://docs.astro.build/ja/basics/astro-pages/)を参照してください。
### カスタムページでStarlightのデザインを使用する <a id="カスタムページでstarlightのデザインを使用する"></a>

カスタムページでStarlightのデザインを使用するには、ページコンテンツを[`<StarlightPage>`コンポーネント](#starlightpage%E3%82%B3%E3%83%B3%E3%83%9D%E3%83%BC%E3%83%8D%E3%83%B3%E3%83%88)でラップします。これは、コンテンツを動的に生成したいものの、Starlightのデザインも使用したいような場合に役立ちます。
StarlightのMarkdownアンカーリンクのスタイルと同じアンカーリンクを見出しに追加するには、カスタムページで[`<AnchorHeading>`コンポーネント](#anchorheading%E3%82%B3%E3%83%B3%E3%83%9D%E3%83%BC%E3%83%8D%E3%83%B3%E3%83%88)を使用します。
*src/pages/custom-page/example.astro*

```text
---import StarlightPage from '@astrojs/starlight/components/StarlightPage.astro';import AnchorHeading from '@astrojs/starlight/components/AnchorHeading.astro';import CustomComponent from './CustomComponent.astro';---
<StarlightPage frontmatter={{ title: '私のカスタムページ' }}>  <p>これはカスタムコンポーネントを用いたカスタムページです:</p>  <CustomComponent />
  <AnchorHeading level="2" id="learn-more">詳しく学ぶ</AnchorHeading>  <p>    <a href="https://starlight.astro.build/">      Starlightのドキュメントで詳しく読む    </a>  </p></StarlightPage>
```

#### `<StarlightPage>`コンポーネント <a id="starlightpageコンポーネント"></a>

`<StarlightPage />`コンポーネントは、Starlightのレイアウトとスタイルを使用してページ全体のコンテンツをレンダリングします。
```text
---import StarlightPage from '@astrojs/starlight/components/StarlightPage.astro';---
<StarlightPage frontmatter={{ title: '私のカスタムページ' }}>  <!-- カスタムページのコンテンツ --></StarlightPage>
```

`<StarlightPage />`コンポーネントは以下のpropsを受け付けます。
##### `frontmatter` <a id="frontmatter"></a>

**必須**  

**type:** `StarlightPageFrontmatter`
ページの[フロントマタープロパティ](/ja/reference/frontmatter/)を設定します。これは、Markdownページのフロントマターと同様です。[`title`](/ja/reference/frontmatter/#title%E5%BF%85%E9%A0%88)プロパティは必須ですが、その他のプロパティは任意です。
以下のプロパティはMarkdownのフロントマターと異なります。
- [`slug`](/ja/reference/frontmatter/#slug)プロパティはサポートされておらず、カスタムページのURLに基づいて自動的に設定されます。
- オプションは、編集リンクを表示するためのURLが必要です。
- [自動生成されるリンクグループ](/ja/reference/configuration/#sidebar)にページを表示する方法をカスタマイズするための[`sidebar`](/ja/reference/frontmatter/#sidebar)フロントマタープロパティは利用できません。`<StarlightPage />`コンポーネントを使用するページはコレクションの一部ではなく、自動生成されるサイドバーグループには追加できません。
- [`draft`](/ja/reference/frontmatter/#draft)オプションは、ページがドラフトであることを[通知](/ja/reference/overrides/#draftcontentnotice)するだけで、自動的に本番ビルドから除外されるわけではありません。

##### `sidebar` <a id="sidebar"></a>

**type:** [`SidebarItem[]`](/ja/reference/configuration/#sidebaritem)  

**default:** [グローバルな`sidebar`設定値](/ja/reference/configuration/#sidebar)に基づき生成されるサイドバー
ページにカスタムのサイトナビゲーションサイドバーを設定します。未設定の場合、ページはデフォルトのグローバルサイドバーを使用します。
たとえば以下のページは、ホームページへのリンクとその他のカスタムページへのリンクグループにより、デフォルトのサイドバーをオーバーライドします。
```text
<StarlightPage  frontmatter={{ title: 'オリオン座' }}  sidebar={[    { label: 'ホーム', link: '/' },    {      label: '星座',      items: [        { label: 'アンドロメダ座', link: '/andromeda/' },        { label: 'オリオン座', link: '/orion/' },        { label: 'こぐま座', link: '/ursa-minor/', badge: 'スタブ' },      ],    },  ]}  >何らかのコンテンツ。</StarlightPage>
```

サイドバーをカスタマイズするための利用可能なオプションについては、[「サイドバーのナビゲーション」](/ja/guides/sidebar/)ガイドを参照してください。
##### `hasSidebar` <a id="hassidebar"></a>

**type:** `boolean`  

**default:** [`frontmatter.template`](/ja/reference/frontmatter/#template)が`'splash'`の場合は`false`、それ以外の場合は`true`
ページにサイドバーを表示するかどうかを制御します。
##### `headings` <a id="headings"></a>

**type:** `{ depth: number; slug: string; text: string }[]`  

**default:** `[]`
ページのすべての見出しの配列を指定します。指定された場合、Starlightはこれらの見出しからページの目次を生成します。
##### `dir` <a id="dir"></a>

**type:** `'ltr' | 'rtl'`  

**default:** 現在のロケールの記述方向
ページのコンテンツを記述する方向を設定します。
##### `lang` <a id="lang"></a>

**type:** `string`  

**default:** 現在のロケールの言語
`en`や`zh-CN`、`pt-BR`など、ページのBCP-47言語タグを設定します。
##### `isFallback` <a id="isfallback"></a>

**type:** `boolean`  

**default:** `false`
現在の言語に対する翻訳がない結果、ページが[フォールバックコンテンツ](/ja/guides/i18n/#%E3%83%95%E3%82%A9%E3%83%BC%E3%83%AB%E3%83%90%E3%83%83%E3%82%AF%E3%82%B3%E3%83%B3%E3%83%86%E3%83%B3%E3%83%84)を使用しているかどうかを示します。
#### `<AnchorHeading>`コンポーネント <a id="anchorheadingコンポーネント"></a>

`<AnchorHeading />`コンポーネントは、StarlightのMarkdownスタイルと同じクリック可能なアンカーリンク付きのHTML見出し要素をレンダリングします。
```text
---import AnchorHeading from '@astrojs/starlight/components/AnchorHeading.astro';---
<AnchorHeading level="2" id="sub-heading">小見出し</AnchorHeading>
```

このコンポーネントは、以下のpropsに加えて、任意の有効な[グローバルHTML属性](https://developer.mozilla.org/ja/docs/Web/HTML/Global_attributes)を受け付けます。
##### `level` <a id="level"></a>

**必須**  

**type:** `1 | 2 | 3 | 4 | 5 | 6`
レンダリングする見出しレベルを指定します。たとえば、`level="1"`は`<h1>`要素をレンダリングします。
##### `id` <a id="id"></a>

**必須**  

**type:** `string`
この見出しのユニークなIDを指定します。レンダリングされる見出しの`id`属性として使用され、アンカーアイコンはこのIDにリンクします。