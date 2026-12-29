---
title: サイドバーのナビゲーション | Starlight
source_url: https://starlight.astro.build/ja/guides/sidebar
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:03.403628Z'
content_hash: 408a4173c09400ba28275455d1026e23cb25354e61eb1978170a1a4b4a9ac356
breadcrumbs: []
parent: null
order: 336
license: null
---

# サイドバーのナビゲーション <a id="_top"></a>

サイドバーはユーザーがサイト内を移動するための主要な方法の1つであるため、サイドバーを整理することは良いドキュメントの鍵となります。Starlightでは、サイドバーのレイアウトとコンテンツをカスタマイズするためのオプション一式を提供しています。
## デフォルトのサイドバー <a id="デフォルトのサイドバー"></a>

Starlightはデフォルトで、ドキュメントのファイルシステム構造に基づいてサイドバーを自動的に生成します。その際、各ファイルの`title`プロパティをサイドバーのエントリとして使用します。
たとえば以下のファイル構造があるとします。
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - 

> **constellations/**

        - andromeda.md
        - orion.md
      - 

> **stars/**

        - betelgeuse.md

すると以下のサイドバーが自動的に生成されます。
- 

> **星座**

  - [アンドロメダ座](#_)
  - [オリオン座](#_)
- 

> **星**

  - [ベテルギウス](#_)

自動生成されるサイドバーについては、[自動生成されるリンク](#%E8%87%AA%E5%8B%95%E7%94%9F%E6%88%90%E3%81%95%E3%82%8C%E3%82%8B%E3%83%AA%E3%83%B3%E3%82%AF)のセクションで詳しく説明します。
## リンクとリンクグループを追加する <a id="リンクとリンクグループを追加する"></a>

サイドバーのリンクと（折りたたみ可能なヘッダー内の）リンクグループを設定するには、`astro.config.mjs`で[`starlight.sidebar`](/ja/reference/configuration/#sidebar)プロパティを使用します。
リンクとグループを組み合わせることで、さまざまなサイドバーレイアウトを作成できます。
### 内部リンク <a id="内部リンク"></a>

`slug`プロパティをもつオブジェクトを使用して、`src/content/docs/`内のページへのリンクを追加します。デフォルトでは、リンク先ページのタイトルがラベルとして使用されます。
たとえば、以下の設定があるとします。
```js
starlight({  sidebar: [    { slug: 'constellations/andromeda' },    { slug: 'constellations/orion' },  ],});
```

そして以下のファイル構造であるとします。
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - 

> **constellations/**

        - andromeda.md
        - orion.md

すると以下のサイドバーが生成されます。
- [アンドロメダ座](#_)
- [オリオン座](#_)

リンク先ページのフロントマターから推測される値をオーバーライドするには、`label`、[`translations`](#%E5%9B%BD%E9%9A%9B%E5%8C%96)、[`attrs`](#%E3%82%AB%E3%82%B9%E3%82%BF%E3%83%A0html%E5%B1%9E%E6%80%A7)プロパティを追加します。
ページのフロントマターからサイドバーの表示を制御する方法について、詳しくは[「自動生成されるリンクのカスタマイズ」](#%E8%87%AA%E5%8B%95%E7%94%9F%E6%88%90%E3%81%95%E3%82%8C%E3%82%8B%E3%83%AA%E3%83%B3%E3%82%AF%E3%82%92%E3%83%95%E3%83%AD%E3%83%B3%E3%83%88%E3%83%9E%E3%82%BF%E3%83%BC%E3%81%A7%E3%82%AB%E3%82%B9%E3%82%BF%E3%83%9E%E3%82%A4%E3%82%BA%E3%81%99%E3%82%8B)を参照してください。
#### 内部リンクの省略記法 <a id="内部リンクの省略記法"></a>

内部リンクは、ページのスラグを文字列として渡すだけの省略記法でも指定できます。
たとえば、以下の設定は上記の`slug`を使用した設定と同等です。
```js
starlight({  sidebar: ['constellations/andromeda', 'constellations/orion'],});
```

### その他のリンク <a id="その他のリンク"></a>

`label`と`link`プロパティをもつオブジェクトを使用して、外部ページやドキュメント以外のページへのリンクを追加します。
```js
starlight({  sidebar: [    // サイト内のドキュメント以外のページへのリンク。    { label: '流星商店', link: '/shop/' },    // NASAのウェブサイトへの外部リンク。    { label: 'NASA', link: 'https://www.nasa.gov/' },  ],});
```

上の設定により、以下のサイドバーが生成されます。
- [流星商店](#_)
- [NASA](https://www.nasa.gov/)

### グループ <a id="グループ"></a>

折りたたみ可能な見出しの下に関連するリンクをグループ化することで、サイドバーに構造を追加できます。グループには、リンクと他のサブグループを含められます。
`label`と`items`プロパティをもつオブジェクトを使用して、グループを追加します。`label`はグループの見出しとして使用されます。`items`配列にリンクまたはサブグループを追加します。
```js
starlight({  sidebar: [    // 「星座」というラベルのリンクグループ。    {      label: '星座',      items: [        'constellations/carina',        'constellations/centaurus',        // 季節の星座の入れ子になったリンクグループ。        {          label: '季節の星座',          items: [            'constellations/andromeda',            'constellations/orion',            'constellations/ursa-minor',          ],        },      ],    },  ],});
```

上の設定により、以下のサイドバーが生成されます。
- 

> **星座**

  - [りゅうこつ座](#_)
  - [ケンタウルス座](#_)
  - 

> **季節の星座**

    - [アンドロメダ座](#_)
    - [オリオン座](#_)
    - [こぐま座](#_)

### 自動生成されるリンク <a id="自動生成されるリンク"></a>

Starlightはドキュメントのディレクトリに基づいて、サイドバーのリンクを自動的に生成できます。これはグループ内のサイドバー項目を手動で入力したくない場合に便利です。
デフォルトでは、ページはファイルの[`id`](/ja/reference/route-data/#id)に従ってアルファベット順に並べ替えられます。
`autogenerate`プロパティをもつオブジェクトを使用して、自動生成されるリンクを追加します。`autogenerate`の設定には、サイドバーのエントリに使用する`directory`を指定する必要があります。たとえば、以下のように設定したとします。
```js
starlight({  sidebar: [    {      label: '星座',      // constellationsディレクトリのリンクを自動生成します。      items: [{ autogenerate: { directory: 'constellations' } }],    },  ],});
```

そして以下のファイル構造があるとします。
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - 

> **constellations/**

        - carina.md
        - centaurus.md
        - 

> **seasonal/**

          - andromeda.md

すると以下のサイドバーが生成されます。
- 

> **星座**

  - [りゅうこつ座](#_)
  - [ケンタウルス座](#_)
  - 

> **seasonal**

    - [アンドロメダ座](#_)

## 自動生成されるリンクをフロントマターでカスタマイズする <a id="自動生成されるリンクをフロントマターでカスタマイズする"></a>

個々のページで[`sidebar`フロントマターフィールド](/ja/reference/frontmatter/#sidebar)を使用して、自動生成されるリンクをカスタマイズできます。
フロントマターのサイドバーオプションにより、[カスタムラベル](/ja/reference/frontmatter/#label)の設定、[カスタム属性](/ja/reference/frontmatter/#attrs)の使用、リンクへの[バッジ](/ja/reference/frontmatter/#badge)の追加、サイドバーのリンクの[非表示](/ja/reference/frontmatter/#hidden)、[独自のソート順](/ja/reference/frontmatter/#order)の定義が可能です。
*src/content/docs/example.md*

```md
---title: 私のページsidebar:  # このリンクのカスタムラベルを設定します  label: カスタムサイドバーラベル  # このリンクの順番をカスタマイズします（数字が小さいほど上に表示されます）  order: 2  # このリンクにバッジを追加します  badge:    text: 新規    variant: tip---
```

上記のフロントマターを設定したページを含む、自動生成されるリンクをもつグループは、以下のサイドバーを生成します。
- 

> **ガイド**

  - [ページ](#_)
  - [カスタムサイドバーラベル新規](#_)
  - [別のページ](#_)

## バッジ <a id="バッジ"></a>

リンクとグループには、ラベルの横にバッジを表示するための`badge`プロパティも含められます。
```js
starlight({  sidebar: [    {      label: '星',      items: [        // 「超巨星」バッジ付きのリンク。        {          slug: 'stars/persei',          badge: '超巨星',        },      ],    },    // 「要更新」バッジ付きのグループ。    {      label: '衛星',      badge: '要更新',      items: [{ autogenerate: { directory: 'moons' } }],    },  ],});
```

上の設定により、以下のサイドバーが生成されます。
- 

> **星**

  - [ペルセウス座超巨星](#_)
- 

> **衛星要更新**

  - [イオ](#_)
  - [エウロパ](#_)
  - [ガニメデ](#_)

### バッジのバリアントとカスタムスタイル <a id="バッジのバリアントとカスタムスタイル"></a>

`text`と`variant`、`class`プロパティをもつオブジェクトを使用して、バッジのスタイルをカスタマイズできます。
`text`は表示するコンテンツ、たとえば「新規」などを表わします。デフォルトでは、バッジにはサイトのアクセントカラーが使用されます。組み込みのバッジスタイルを使用するには、`variant`プロパティを`note`、`tip`、`danger`、`caution`、`success`のいずれかに設定します。
また、`class`プロパティにCSSクラス名を設定することで、カスタムバッジスタイルを作成することも可能です。
```js
starlight({  sidebar: [    {      label: '星',      items: [        // 黄色の「準備中」バッジ付きのリンク。        {          slug: 'stars/sirius',          badge: { text: '準備中', variant: 'caution' },        },      ],    },  ],});
```

上の設定により、以下のサイドバーが生成されます。
- 

> **星**

  - [シリウス準備中](#_)

詳しくは、[バッジの使用とカスタマイズ](/ja/components/badges/#%E4%BD%BF%E7%94%A8%E6%96%B9%E6%B3%95)を参照してください。
## カスタムHTML属性 <a id="カスタムhtml属性"></a>

リンク要素にカスタムのHTML属性を追加するには、`attrs`プロパティを使用します。
以下の例では、リンクが新しいタブで開かれるよう、`attrs`を使用して`target="_blank"`属性を追加しています。また、リンクのラベルにカスタムの`style`属性を適用して斜体にします。
```js
starlight({  sidebar: [    {      label: 'リソース',      items: [        // 新しいタブで開かれる、NASAのウェブサイトへの外部リンク。        {          label: 'NASA',          link: 'https://www.nasa.gov/',          attrs: { target: '_blank', style: 'font-style: italic' },        },      ],    },  ],});
```

上の設定により、以下のサイドバーが生成されます。
- 

> **リソース**

  - [NASA](https://www.nasa.gov/)

### 自動生成されるリンクのカスタムHTML属性 <a id="自動生成されるリンクのカスタムhtml属性"></a>

`autogenerate`設定で`attrs`プロパティを定義することで、[自動生成されるリンク](#%E8%87%AA%E5%8B%95%E7%94%9F%E6%88%90%E3%81%95%E3%82%8C%E3%82%8B%E3%83%AA%E3%83%B3%E3%82%AF)のすべてのHTML属性をカスタマイズできます。個々のページでは[`sidebar.attrs`フロントマターフィールド](/ja/reference/frontmatter/#attrs)を使用してカスタム属性を指定でき、これは`autogenerate.attrs`設定とマージされます。
たとえば、以下の設定があるとします。
```js
starlight({  sidebar: [    {      autogenerate: {        // 'constellations'ディレクトリのリンクを自動生成します。        directory: 'constellations',        // 自動生成されるすべてのリンクラベルを斜体にします。        attrs: { style: 'font-style: italic' },      },    },  ],});
```

そして以下のファイル構造があるとします。
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - 

> **constellations/**

        - carina.md
        - centaurus.md
        - 

> **seasonal/**

          - andromeda.md

すると、自動生成されるすべてのリンクが斜体になった以下のサイドバーが生成されます。
- [りゅうこつ座](#_)
- [ケンタウルス座](#_)
- 

> **seasonal**

  - [アンドロメダ座](#_)

## 国際化 <a id="国際化"></a>

リンクやグループのラベルをサポート対象の言語向けに翻訳するには、リンクやグループのエントリに`translations`プロパティを使用します。[BCP-47](https://www.w3.org/International/questions/qa-choosing-language-tags)の言語タグ、たとえば`"en"`、`"ar"`、`"zh-CN"`をキーとして、翻訳されたラベルを値として指定します。`label`プロパティは、デフォルトのロケールと、翻訳がない言語に対して使用されます。
```js
starlight({  sidebar: [    {      label: '星座',      translations: {        'pt-BR': 'Constelações',      },      items: [        {          label: 'アンドロメダ座',          translations: {            'pt-BR': 'Andrômeda',          },          slug: 'constellations/andromeda',        },        {          label: 'さそり座',          translations: {            'pt-BR': 'Escorpião',          },          slug: 'constellations/scorpius',        },      ],    },  ],});
```

ブラジルポルトガル語でドキュメントを閲覧すると、以下のサイドバーが生成されます。
- 

> **Constelação**

  - [Andrômeda](#_)
  - [Escorpião](#_)

### 内部リンクの国際化 <a id="内部リンクの国際化"></a>

[内部リンク](#%E5%86%85%E9%83%A8%E3%83%AA%E3%83%B3%E3%82%AF)は、デフォルトでコンテンツのフロントマターの翻訳されたページタイトルを自動的に使用します。
```js
starlight({  sidebar: [    {      label: '星座',      translations: {        'pt-BR': 'Constelações',      },      items: [        { slug: 'constellations/andromeda' },        { slug: 'constellations/scorpius' },      ],    },  ],});
```

ブラジルポルトガル語でドキュメントを閲覧すると、以下のサイドバーが生成されます。
- 

> **Constelações**

  - [Andrômeda](#_)
  - [Escorpião](#_)

多言語サイトでは、`slug`の値にURLの言語部分は含まれません。たとえば、`en/intro`と`pt-br/intro`にページがある場合、サイドバーを設定する際のスラグは`intro`となります。
### バッジの国際化 <a id="バッジの国際化"></a>

[バッジ](#%E3%83%90%E3%83%83%E3%82%B8)の`text`プロパティは、文字列か、多言語サイトの場合はロケールごとの値をもつオブジェクトを指定できます。オブジェクト形式を使用する場合、キーは[BCP-47](https://www.w3.org/International/questions/qa-choosing-language-tags)タグ（`en`、`ar`、`zh-CN`など）である必要があります。
```js
starlight({  sidebar: [    {      label: '星座',      translations: {        'pt-BR': 'Constelações',      },      items: [        {          slug: 'constellations/andromeda',          badge: {            text: {              ja: '新規',              'pt-BR': 'Novo',            },          },        },      ],    },  ],});
```

ブラジルポルトガル語でドキュメントを閲覧すると、以下のサイドバーが生成されます。
- 

> **Constelações**

  - [AndrômedaNovo](#_)

## グループを折りたたむ <a id="グループを折りたたむ"></a>

`collapsed`プロパティを`true`に設定することで、リンクのグループをデフォルトで折りたためます。
```js
starlight({  sidebar: [    {      label: '星座',      // デフォルトでグループを折りたたみます。      collapsed: true,      items: ['constellations/andromeda', 'constellations/orion'],    },  ],});
```

上の設定により、以下のサイドバーが生成されます。
- 

> **星座**

  - [アンドロメダ座](#_)
  - [オリオン座](#_)

[自動生成されるサブグループ](#%E8%87%AA%E5%8B%95%E7%94%9F%E6%88%90%E3%81%95%E3%82%8C%E3%82%8B%E3%83%AA%E3%83%B3%E3%82%AF)も、`autogenerate.collapsed`プロパティを`true`に設定することで、デフォルトで折りたためます。
```js
starlight({  sidebar: [    {      label: 'Constellations',      items: [        {          autogenerate: {            directory: 'constellations',            // 自動生成されるサブグループをデフォルトで折りたたみます。            collapsed: true,          },        },      ],    },  ],});
```

上の設定により、以下のサイドバーが生成されます。
- 

> **星座**

  - [りゅうこつ座](#_)
  - [ケンタウルス座](#_)
  - 

> **seasonal**

    - [アンドロメダ座](#_)