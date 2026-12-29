---
title: コンポーネントの使用 | Starlight
source_url: https://starlight.astro.build/ja/components/using-components
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:30.360130Z'
content_hash: e4d1369a70ad302d54c3dc766e31fa356633ff7ae5384d33620aecf61ea1fbd9
breadcrumbs: []
parent: null
order: 325
license: null
---

# コンポーネントの使用 <a id="_top"></a>

コンポーネントを使用すると、UIの一部やスタイリングを一貫して簡単に再利用できます。例えば、リンクカードやYouTube埋め込みなどが挙げられます。Starlightは[MDX](https://mdxjs.com/)と[Markdoc](https://markdoc.dev/)ファイルでのコンポーネントの使用をサポートしており、またよく使う共通コンポーネントも複数提供しています。
[Astro Docsでコンポーネントの作成方法についてさらに学ぶ](https://docs.astro.build/ja/basics/astro-components/)。
## MDXでコンポーネントを使用する <a id="mdxでコンポーネントを使用する"></a>

コンポーネントを使用するには、MDXファイルにインポートし、JSXタグとしてレンダリングします。見た目はHTMLタグに似ていますが、`import`文で指定した名前に合わせて先頭が大文字で始まります。
*src/content/docs/example.mdx*

```text
---title: 私のドキュメントへようこそ---
import { Icon } from '@astrojs/starlight/components';import CustomCard from '../../components/CustomCard.astro';
<Icon name="open-book" />
<CustomCard>  コンポーネントには**ネストされたコンテンツ**も含められます。</CustomCard>
```

StarlightはAstroを基盤としているため、MDXファイルでは、[AstroがサポートしているUIフレームワーク（React、Preact、Svelte、Vue、Solid、Alpine）](https://docs.astro.build/ja/guides/framework-components/)で作成したコンポーネントを利用できます。詳しくは、Astroドキュメントの[MDXでコンポーネントを使用する](https://docs.astro.build/ja/guides/integrations-guide/mdx/#mdx%E3%81%A7%E3%82%B3%E3%83%B3%E3%83%9D%E3%83%BC%E3%83%8D%E3%83%B3%E3%83%88%E3%82%92%E4%BD%BF%E7%94%A8%E3%81%99%E3%82%8B)を参照してください。
## Markdocでコンポーネントを使用する <a id="markdocでコンポーネントを使用する"></a>

[Markdocのセットアップガイド](/ja/guides/authoring-content/#markdoc)に従って、Markdocでコンテンツを作成するためのサポートを追加してください。
Starlight Markdocプリセットを使用すると、Markdocの`{% %}`タグ構文でStarlightの組み込みコンポーネントを使用できます。MDXとは異なり、Markdocではコンポーネントをインポートする必要がありません。以下の例では、MarkdocファイルでStarlightの[カードコンポーネント](/ja/components/cards/)をレンダリングしています。
*src/content/docs/example.mdoc*

```text
---title: 私のドキュメントへようこそ---
{% card title="星" icon="star" %}シリウス、ベガ、ベテルギウス{% /card %}
```

Markdocファイルでのコンポーネントの使用方法についての詳細は、[AstroのMarkdocインテグレーションドキュメント](https://docs.astro.build/ja/guides/integrations-guide/markdoc/#%E3%82%B3%E3%83%B3%E3%83%9D%E3%83%BC%E3%83%8D%E3%83%B3%E3%83%88%E3%81%AE%E3%83%AC%E3%83%B3%E3%83%80%E3%83%AA%E3%83%B3%E3%82%B0)を参照してください。
## 組み込みコンポーネント <a id="組み込みコンポーネント"></a>

Starlightは、一般的なドキュメントのユースケースに対応した組み込みコンポーネントを提供しています。これらのコンポーネントは、MDXファイルでは`@astrojs/starlight/components`パッケージから、Markdocファイルでは[Starlight Markdocプリセット](/ja/guides/authoring-content/#markdoc)から利用できます。
利用可能なコンポーネントの一覧と使用方法については、サイドバーを参照してください。
## Starlightのスタイルとの互換性 <a id="starlightのスタイルとの互換性"></a>

Starlightは、Markdownコンテンツにデフォルトのスタイリングを適用します。例えば、要素間にマージンを追加します。これらのスタイルがコンポーネントの外観と競合する場合は、`not-content`クラスをコンポーネントに設定して無効化できます。
*src/components/Example.astro*

```text
<div class="not-content">  <p>Starlightのデフォルトのコンテンツスタイリングの影響を受けません。</p></div>
```

## コンポーネントのprops <a id="コンポーネントのprops"></a>

`astro/types`の[`ComponentProps`](https://docs.astro.build/ja/guides/typescript/#component-props)型を使用すると、コンポーネント自体が`Props`をエクスポートしていない場合でも、コンポーネントが受け取れる`Props`を参照できます。これは、既存のコンポーネントをラップしたり拡張したりする際に便利です。
以下の例では、`ComponentProps`を使用してStarlight組み込みの`Badge`コンポーネントが受け取るpropsの型を取得しています。
*src/components/Example.astro*

```text
---import type { ComponentProps } from 'astro/types';import { Badge } from '@astrojs/starlight/components';
type BadgeProps = ComponentProps<typeof Badge>;---
```