---
title: コンポーネントのオーバーライド | Starlight
source_url: https://starlight.astro.build/ja/guides/overriding-components
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:16.828853Z'
content_hash: ab981e68e33f626ec2766752ac35ed65b24b78d9d8685bb992028eeb2f81244b
breadcrumbs: []
parent: null
order: 332
license: null
---

# コンポーネントのオーバーライド <a id="_top"></a>

StarlightのデフォルトのUIと設定オプションは、柔軟に設計されており、さまざまなコンテンツで機能します。Starlightのデフォルトの見た目の大部分は、[CSS](/ja/guides/css-and-tailwind/)と[設定オプション](/ja/guides/customization/)によりカスタマイズできます。
デフォルトの内容に満足できない場合には、デフォルトのコンポーネントを拡張したり、オーバーライドしたり（完全に置き換えたり）するためのカスタムコンポーネントを作成することも可能です。
## いつオーバーライドするか <a id="いつオーバーライドするか"></a>

以下の場合、Starlightのデフォルトコンポーネントをオーバーライドすると便利です。
- [カスタムCSS](/ja/guides/css-and-tailwind/)では不可能な方法で、StarlightのUIの見た目を部分的に変更したい場合。
- StarlightのUIの動作を部分的に変更したい場合。
- Starlightの既存のUIに別のUIを追加したい場合。

## オーバーライドの方法 <a id="オーバーライドの方法"></a>

1. オーバーライドしたいStarlightコンポーネントを選択します。コンポーネントの完全なリストは、[オーバーライドリファレンス](/ja/reference/overrides/)にあります。

この例では、ページのナビゲーションバーに表示される、Starlightの[`SocialIcons`](/ja/reference/overrides/#socialicons)コンポーネントをオーバーライドします。
2. Starlightのコンポーネントを置き換えるAstroコンポーネントを作成します。この例では、連絡先のリンクをレンダリングします。

*src/components/EmailLink.astro*

```text
---const email = '[email protected]';---
<a href=`mailto:${email}`>メールしてね</a>
```
3. `astro.config.mjs`の[`components`](/ja/reference/configuration/#components)設定オプションで、カスタムコンポーネントを使用するようStarlightに指示します。

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'オーバーライドを設定したドキュメント',      components: {        // デフォルトの`SocialIcons`コンポーネントをオーバーライドします。        SocialIcons: './src/components/EmailLink.astro',      },    }),  ],});
```

## 組み込みコンポーネントを再利用する <a id="組み込みコンポーネントを再利用する"></a>

StarlightのデフォルトのUIコンポーネントを、自分で作ったものと同じように使うことができます。これにより、Starlightの基本的なUIをデザインとしてすべて保持しながら、そこに別のUIを追加することができます。
以下の例は、デフォルトの`SocialIcons`コンポーネントと一緒に、メールリンクをレンダリングするカスタムコンポーネントです。
*src/components/EmailLink.astro*

```text
---import Default from '@astrojs/starlight/components/SocialIcons.astro';---
<a href="mailto:[email protected]">メールしてね</a><Default><slot /></Default>
```

カスタムコンポーネント内で組み込みコンポーネントをレンダリングする場合は、デフォルトコンポーネント内に[`<slot />`](https://docs.astro.build/ja/basics/astro-components/#%E3%82%B9%E3%83%AD%E3%83%83%E3%83%88)を追加します。これにより、コンポーネントに子要素が渡された場合、Astroがそれらをどこにレンダリングするかを知ることができます。
[名前付きスロット](https://docs.astro.build/ja/basics/astro-components/#%E5%90%8D%E5%89%8D%E4%BB%98%E3%81%8D%E3%82%B9%E3%83%AD%E3%83%83%E3%83%88)を含む[`PageFrame`](/ja/reference/overrides/#pageframe)や[`TwoColumnContent`](/ja/reference/overrides/#twocolumncontent)コンポーネントを再利用する場合は、これらのスロットを[受け渡す](https://docs.astro.build/ja/basics/astro-components/#%E3%82%B9%E3%83%AD%E3%83%83%E3%83%88%E3%81%AE%E5%8F%97%E3%81%91%E6%B8%A1%E3%81%97)必要があります。
以下の例は、受け渡しが必要な`right-sidebar`という名前付きスロットを含む`TwoColumnContent`コンポーネントを再利用するカスタムコンポーネントです。
*src/components/CustomContent.astro*

```text
---import Default from '@astrojs/starlight/components/TwoColumnContent.astro';---
<Default>  <slot />  <slot name="right-sidebar" slot="right-sidebar" /></Default>
```

## ページデータを使用する <a id="ページデータを使用する"></a>

Starlightコンポーネントをオーバーライドすると、現在のページのすべてのデータを含むグローバルな[`starlightRoute`オブジェクト](/ja/guides/route-data/)にアクセスできます。これらの値を使用して、コンポーネントテンプレートのレンダリング方法を制御することができます。
以下の例では、[`PageTitle`](/ja/reference/overrides/#pagetitle)の代替コンポーネントが、コンテンツのフロントマターに設定された現在のページのタイトルを表示します。
*src/components/Title.astro*

```text
---const { title } = Astro.locals.starlightRoute.entry.data;---
<h1 id="_top">{title}</h1>
<style>  h1 {    font-family: 'Comic Sans';  }</style>
```

利用可能なすべてのプロパティについて、詳しくは[ルートデータリファレンス](/ja/reference/route-data/)を参照してください。
### 特定ページのみでのオーバーライド <a id="特定ページのみでのオーバーライド"></a>

コンポーネントのオーバーライドはすべてのページに適用されます。ただし、`starlightRoute`の値を使用して条件に応じてレンダリングすることで、カスタムUIを表示するタイミング、StarlightのデフォルトUIを表示するタイミング、あるいはまったく別のものを表示するタイミングを決定することができます。
以下は、Starlightの[`Footer`](/ja/reference/overrides/#footer)をオーバーライドするコンポーネントの例です。ホームページでのみ「Starlightで作成 🌟」と表示し、それ以外のすべてのページではデフォルトのフッターを表示します。
*src/components/ConditionalFooter.astro*

```text
---import Default from '@astrojs/starlight/components/Footer.astro';
const isHomepage = Astro.locals.starlightRoute.id === '';---
{isHomepage ? <footer>Starlightで作成 🌟</footer> : <Default><slot /></Default>}
```

条件付きレンダリングについて、詳しくは[Astroのテンプレート構文ガイド](https://docs.astro.build/ja/basics/astro-syntax/#%E5%8B%95%E7%9A%84html)を参照してください。