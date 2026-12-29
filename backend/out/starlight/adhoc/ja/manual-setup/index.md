---
title: 手動セットアップ | Starlight
source_url: https://starlight.astro.build/ja/manual-setup
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:04.408269Z'
content_hash: 5fe17af9469ffa98cdd3cd1067352a4e8d670f2b8dfb925ff9a75a3050970d89
breadcrumbs: []
parent: null
order: 338
license: null
---

# 手動セットアップ <a id="_top"></a>

[入門](/ja/getting-started/#%E6%96%B0%E3%81%97%E3%81%84%E3%83%97%E3%83%AD%E3%82%B8%E3%82%A7%E3%82%AF%E3%83%88%E3%81%AE%E4%BD%9C%E6%88%90)で述べたように、新しいStarlightサイトを作成する最も簡単な方法は、`create astro`を使用することです。このガイドでは、既存のAstroプロジェクトにStarlightを追加する方法について説明します。
## Starlightをセットアップする <a id="starlightをセットアップする"></a>

このガイドを進めるには、[既存のAstroプロジェクト](https://docs.astro.build/ja/install-and-setup/)が必要です。
### Starlightインテグレーションの追加 <a id="starlightインテグレーションの追加"></a>

Starlightは[Astroのインテグレーション](https://docs.astro.build/ja/guides/integrations-guide/)です。プロジェクトのルートディレクトリで`astro add`コマンドを実行してサイトに追加します。
<!-- tab: npm -->

```sh
npx astro add starlight
```
<!-- tab: pnpm -->

```sh
pnpm astro add starlight
```
<!-- tab: Yarn -->

```sh
yarn astro add starlight
```

これにより、必要な依存関係がインストールされ、Astro設定ファイルの`integrations`配列にStarlightが追加されます。
### インテグレーションの設定 <a id="インテグレーションの設定"></a>

Starlightインテグレーションの設定は、`astro.config.mjs`ファイルでおこないます。
まずは`title`を追加してみましょう。
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: '私の楽しいドキュメントサイト',    }),  ],});
```

他の利用可能なオプションについては、[Starlightの設定リファレンス](/ja/reference/configuration/)を参照してください。
### コンテンツコレクションの設定 <a id="コンテンツコレクションの設定"></a>

StarlightはAstroの[コンテンツコレクション](https://docs.astro.build/ja/guides/content-collections/)の上に構築されています。この設定は`src/content.config.ts`ファイルでおこないます。
コンテンツの設定ファイルを作成または更新し、Starlightの[`docsLoader`](/ja/reference/configuration/#docsloader)と[`docsSchema`](/ja/reference/configuration/#docsschema)を使用する`docs`コレクションを追加します。
*src/content.config.ts*

```js
import { defineCollection } from 'astro:content';import { docsLoader } from '@astrojs/starlight/loaders';import { docsSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),};
```

Starlightは、v4までの従来のコンテンツコレクション機能の一部を保持する[`legacy.collectionsBackwardsCompat`フラグ](https://docs.astro.build/ja/reference/legacy-flags/#collectionsbackwardscompat)もサポートしています。これは既存のAstroプロジェクトがあり、v5.0で導入されたContent Layer APIへ移行するために、既存のコレクション設定を現状から変更できない場合に役立ちます。
### コンテンツの追加 <a id="コンテンツの追加"></a>

以上でStarlightの設定は完了し、コンテンツを追加する準備が整いました！
`src/content/docs/`ディレクトリを作成し、`index.md`ファイルを追加します。これが新しいサイトのホームページになります。
*src/content/docs/index.md*

```md
---title: 私のドキュメントdescription: Starlightで作成されたこのドキュメントサイトで、私のプロジェクトについてもっと学びましょう。---
ようこそ私のプロジェクトへ！
```

Starlightはファイルベースのルーティングを使用しています。そのため、`src/content/docs/`にあるMarkdown、MDX、Markdocファイルはすべて、サイトのページへと変換されます。フロントマターのメタデータ（上記の例では`title`と`description`フィールド）により、各ページの表示方法を変更できます。利用可能なオプションについては、[フロントマターのリファレンス](/ja/reference/frontmatter/)を参照してください。
## 既存サイトのためのヒント <a id="既存サイトのためのヒント"></a>

既存のAstroプロジェクトがある場合は、Starlightを使用して、サイトにドキュメントセクションを迅速に追加できます。
### サブパスへのStarlightの追加 <a id="サブパスへのstarlightの追加"></a>

Starlightのすべてのページをサブパスに追加するには、ドキュメントのコンテンツを`src/content/docs/`のサブディレクトリに配置します。
たとえば、Starlightのページがすべて`/guides/`で始まる場合は、コンテンツを`src/content/docs/guides/`ディレクトリに追加します。
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - 

> ****guides/****

        - guide.md
        - index.md
  - 

> **pages/**

    - …
- astro.config.mjs

将来的には、`src/content/docs/`内にネストされたディレクトリを必要としないよう、このユースケースに対するサポートを改善する予定です。
### StarlightとSSR <a id="starlightとssr"></a>

SSRを有効にするには、Astroドキュメントの「[オンデマンドレンダリングアダプター](https://docs.astro.build/ja/guides/on-demand-rendering/)」ガイドに従い、Starlightプロジェクトにサーバーアダプターを追加します。
Starlightによって生成されるドキュメントページは、プロジェクトの出力モードに関係なくデフォルトでプリレンダリングされます。Starlightページのプリレンダリングを無効にするには、[`prerender`設定オプション](/ja/reference/configuration/#prerender)を`false`に設定します。