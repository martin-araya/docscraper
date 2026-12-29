---
title: 環境に優しいドキュメント | Starlight
source_url: https://starlight.astro.build/ja/environmental-impact
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:29.842286Z'
content_hash: 8d814e10e75aaf6bfdf16a7d4912c5a132ee10b2ca5a78deb1108609ff72c567
breadcrumbs: []
parent: null
order: 326
license: null
---

# 環境に優しいドキュメント <a id="_top"></a>

ウェブ産業が気候に与える影響は、世界の炭素排出量の[2％](https://www.sciencefocus.com/science/what-is-the-carbon-footprint-of-the-internet/)から[4％](https://www.bbc.com/future/article/20200305-why-your-internet-habits-are-not-as-clean-as-you-think)であり、航空業界の排出量にほぼ匹敵すると推定されています。ウェブサイトの生態学的影響の計算には多くの複雑な要因がありますが、このガイドではドキュメントサイトの環境への負荷を減らすためのいくつかのヒントを紹介します。
幸いなことに、Starlightを選ぶことは素晴らしいスタートです。Website Carbon Calculatorによると、このサイトは[テスト対象のウェブページの98％よりもクリーン](https://www.websitecarbon.com/website/starlight-astro-build-getting-started/)であり、ページ訪問あたり0.01gのCO₂を生成します。
## ページの重さ <a id="ページの重さ"></a>

ウェブページが転送するデータが多いほど、より多くのエネルギー資源が必要になります。2023年4月現在、[HTTPアーカイブのデータ](https://httparchive.org/reports/state-of-the-web)によると、中央値のウェブページでは、ユーザーは2,000KB以上のデータをダウンロードする必要がありました。
Starlightは、可能な限り軽量なページを作成します。たとえば、初回訪問時にユーザーがダウンロードする圧縮データは50KB未満であり、HTTPアーカイブの中央値のわずか2.5％にすぎません。優れたキャッシュ戦略により、後続のナビゲーションのダウンロードは10KB程度に抑えられます。
### 画像 <a id="画像"></a>

Starlightは優れたベースラインを提供しますが、ドキュメントページに追加した画像はページの重さを急速に増加させます。Starlightは、Astroの[最適化されたアセットサポート](https://docs.astro.build/ja/guides/images/)を使用して、MarkdownとMDXファイル内のローカル画像を最適化します。
### UIコンポーネント <a id="uiコンポーネント"></a>

ReactやVueなどのUIフレームワークで作成されたコンポーネントを使うと、大量のJavaScriptがページに追加される可能性があります。StarlightはAstro上に構築されており、[Astroアイランド](https://docs.astro.build/ja/concepts/islands/)のおかげで、このようなコンポーネントがデフォルトで**ロードするクライアントサイドJavaScriptはゼロ**となります。
### キャッシュ <a id="キャッシュ"></a>

キャッシュは、ブラウザがすでにダウンロードしたデータをどのくらいの期間保存して再利用するかを制御するために使用されます。優れたキャッシュ戦略は、コンテンツが変更されたときにユーザーができるだけ早く新しいコンテンツを取得することを保証し、また変更されていないときに同じコンテンツを何度も無駄にダウンロードするのを避けます。
キャッシュを設定する最も一般的な方法は、[`Cache-Control` HTTPヘッダー](https://csswizardry.com/2019/03/cache-control-for-civilians/)を使用するものです。Starlightを使用する場合、`/_astro/`ディレクトリ内のすべてに対し長めのキャッシュ時間を設定できます。このディレクトリには、CSS、JavaScript、その他のバンドルされたアセットが含まれており、安全に永続的なキャッシュを設定できるため、不要なダウンロードを減らすことができます。
```plaintext
Cache-Control: public, max-age=604800, immutable
```

キャッシュの設定方法は、ウェブホストによって異なります。たとえば、Vercelは設定不要でこのキャッシュ戦略を適用しますが、Netlifyではプロジェクトに`public/_headers`ファイルを追加することで[Netlify用カスタムヘッダー](https://docs.netlify.com/routing/headers/)を設定できます。
```plaintext
/_astro/*  Cache-Control: public  Cache-Control: max-age=604800  Cache-Control: immutable
```

## 電力消費 <a id="電力消費"></a>

ウェブページをどのようにビルドするかは、ユーザーのデバイス上で実行するために必要な電力に影響します。Starlightは、最小限のJavaScriptを使用することで、ユーザーの携帯電話、タブレット、そしてコンピューターがページをロードしてレンダリングするために必要な処理量を削減します。
アナリティクスのトラッキングスクリプトのような機能や、ビデオ埋め込みのようなJavaScriptを多用するコンテンツを追加すると、ページの電力消費量が増加する可能性があるため注意してください。アナリティクスが必要な場合は、[Cabin](https://withcabin.com/)、[Fathom](https://usefathom.com/)、あるいは[Plausible](https://plausible.io/)のような軽量なオプションを選択することを検討してください。YouTubeやVimeoのような埋め込みは、[ユーザーの操作に応じて動画をロードする](https://web.dev/iframe-lazy-loading/)ことで改善できます。[`astro-embed`](https://www.npmjs.com/package/astro-embed)のようなパッケージは、一般的なサービスに対し有効です。
## ホスティング <a id="ホスティング"></a>

ウェブページをホスティングする場所は、あなたのドキュメントサイトがどれだけ環境に優しいかどうかに大きく影響します。データセンターやサーバーファームは、高い電力消費や水の集中的な使用など、生態系に大きな影響を与える可能性があります。
再生可能エネルギーを使用するホストを選択すれば、サイトの炭素排出量を少なくできます。[Green Web Directory](https://www.thegreenwebfoundation.org/directory/)は、ホスティング会社を見つけるのに役立つツールの1つです。
## 比較 <a id="比較"></a>

他のドキュメントフレームワークとの比較に興味がありますか？[Website Carbon Calculator](https://www.websitecarbon.com/)を用いた以下のテストでは、異なるツールで作成された類似のページを比較しています。
```mermaid
block-beta
columns 3
  h_0["<b>フレームワーク</b>"]
  h_1["<b>ページ訪問ごとのCO₂</b>"]
  h_2["<b>評価</b>"]
  c_0_0["Starlight"]
  c_0_1["0.01g"]
  c_0_2["A+"]
  c_1_0["VitePress"]
  c_1_1["0.04g"]
  c_1_2["A+"]
  c_2_0["Read the Docs"]
  c_2_1["0.04g"]
  c_2_2["A"]
  c_3_0["docsify"]
  c_3_1["0.04g"]
  c_3_2["A"]
  c_4_0["Sphinx"]
  c_4_1["0.04g"]
  c_4_2["A"]
  c_5_0["mdBook"]
  c_5_1["0.05g"]
  c_5_2["A"]
  c_6_0["Vocs"]
  c_6_1["0.05g"]
  c_6_2["A"]
  c_7_0["MkDocs"]
  c_7_1["0.08g"]
  c_7_2["A"]
  c_8_0["Fumadocs"]
  c_8_1["0.09g"]
  c_8_2["B"]
  c_9_0["Docusaurus"]
  c_9_1["0.09g"]
  c_9_2["B"]
  c_10_0["Nextra"]
  c_10_1["0.10g"]
  c_10_2["B"]
  c_11_0["Docus"]
  c_11_1["0.11g"]
  c_11_2["B"]
  c_12_0["GitBook"]
  c_12_1["0.44g"]
  c_12_2["F"]
  c_13_0["Mintlify"]
  c_13_1["0.73g"]
  c_13_2["F"]
```

| フレームワーク | ページ訪問ごとのCO₂ | 評価 |
|---|---|---|
| [Starlight](https://www.websitecarbon.com/website/starlight-astro-build-getting-started/) | 0.01g | A+ |
| [VitePress](https://www.websitecarbon.com/website/vitepress-dev-guide-what-is-vitepress/) | 0.04g | A+ |
| [Read the Docs](https://www.websitecarbon.com/website/docs-readthedocs-io-en-stable-index-html/) | 0.04g | A |
| [docsify](https://www.websitecarbon.com/website/docsify-js-org/) | 0.04g | A |
| [Sphinx](https://www.websitecarbon.com/website/sphinx-doc-org-en-master-usage-quickstart-html/) | 0.04g | A |
| [mdBook](https://www.websitecarbon.com/website/rust-lang-github-io-mdbook/) | 0.05g | A |
| [Vocs](https://www.websitecarbon.com/website/vocs-dev-docs/) | 0.05g | A |
| [MkDocs](https://www.websitecarbon.com/website/mkdocs-org-getting-started/) | 0.08g | A |
| [Fumadocs](https://www.websitecarbon.com/website/fumadocs-dev-docs-ui/) | 0.09g | B |
| [Docusaurus](https://www.websitecarbon.com/website/docusaurus-io-docs/) | 0.09g | B |
| [Nextra](https://www.websitecarbon.com/website/nextra-site-docs-docs-theme-start/) | 0.10g | B |
| [Docus](https://www.websitecarbon.com/website/docus-dev-en-getting-started-project-structure/) | 0.11g | B |
| [GitBook](https://www.websitecarbon.com/website/gitbook-com-docs/) | 0.44g | F |
| [Mintlify](https://www.websitecarbon.com/website/mintlify-com-docs-quickstart/) | 0.73g | F |


データは2026年4月21日に収集されたものです。リンクをクリックすると、最新の数値が表示されます。
## その他のリソース <a id="その他のリソース"></a>

### ツール <a id="ツール"></a>

- [Website Carbon Calculator](https://www.websitecarbon.com/)
- [GreenFrame](https://greenframe.io/)
- [Ecograder](https://ecograder.com/)
- [WebPageTest Carbon Control](https://www.webpagetest.org/carbon-control/)

### 記事と講演 <a id="記事と講演"></a>

- [“Building a greener web”](https://youtu.be/EfPoOt7T5lg)、Michelle Barkerによる講演
- [“Sustainable Web Development Strategies Within An Organization”](https://www.smashingmagazine.com/2022/10/sustainable-web-development-strategies-organization/)、Michelle Barkerによる記事
- [“A sustainable web for everyone”](https://2021.stateofthebrowser.com/speakers/tom-greenwood/)、Tom Greenwoodによる講演
- [“How Web Content Can Affect Power Usage”](https://webkit.org/blog/8970/how-web-content-can-affect-power-usage/)、Benjamin PoulainとSimon Fraserによる記事