---
title: Markdownでのコンテンツ作成 | Starlight
source_url: https://starlight.astro.build/ja/guides/authoring-content
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:31.151215Z'
content_hash: b17defcdb2606db394f2fc47a0f901fae8e7728a48274e71e49278cc59a1e654
breadcrumbs: []
parent: null
order: 328
license: null
---

# Markdownでのコンテンツ作成 <a id="_top"></a>

Starlightでは、`.md`ファイルにおいて[Markdown](https://daringfireball.net/projects/markdown/)構文のすべての機能を利用できます。また、タイトルや説明文（description）などのメタデータを定義するためのフロントマター[YAML](https://dev.to/paulasantamaria/introduction-to-yaml-125f)もサポートしています。
MDXやMarkdocを使用する場合、サポートされるMarkdownの機能や使用方法が異なることがあるため、[MDXドキュメント](https://mdxjs.com/docs/what-is-mdx/#markdown)や[Markdocドキュメント](https://markdoc.dev/docs/syntax)を必ず確認してください。
## フロントマター <a id="フロントマター"></a>

フロントマターに値を設定して、Starlightの個々のページをカスタマイズできます。フロントマターは、ファイル先頭の`---`によって区切られた区間に設定します。
*src/content/docs/example.md*

```md
---title: ページのタイトル---
ページのコンテンツは、2つ目の`---`の後に続きます。
```

すべてのページには、少なくとも`title`が必要です。利用可能なすべてのフィールドと、カスタムフィールドの追加方法については、[フロントマターのリファレンス](/ja/reference/frontmatter/)を参照してください。
## インラインスタイル <a id="インラインスタイル"></a>

テキストは**太字**、*斜体*、または~~取り消し線~~にできます。
```md
テキストは**太字**、_斜体_、または~~取り消し線~~にできます。
```

[別のページにリンク](/ja/getting-started/)できます。
```md
[別のページにリンク](/ja/getting-started/)できます。
```

バックティックで`インラインコード`を強調できます。
```md
バックティックで`インラインコード`を強調できます。
```

## 画像 <a id="画像"></a>

Starlightは、[Astro組み込みのアセット最適化機能](https://docs.astro.build/ja/guides/images/)を使用して画像を表示します。
MarkdownとMDXは、スクリーンリーダーや支援技術のための代替テキストを含む画像を表示するためのMarkdown構文をサポートしています。
![「astro」という単語を中心に据えた惑星と恒星のイラスト](https://raw.githubusercontent.com/withastro/docs/main/public/default-og-image.png)
```md
![「astro」という単語を中心に据えた惑星と恒星のイラスト](https://raw.githubusercontent.com/withastro/docs/main/public/default-og-image.png)
```

プロジェクトにローカルに保存されている画像についても、相対パスを使用して表示できます。
*src/content/docs/page-1.md*

```md
![宇宙空間に浮かぶロケット](../../assets/images/rocket.svg)
```

## 見出し <a id="見出し"></a>

見出しによりコンテンツを構造化できます。Markdownの見出しは、行の先頭にある`#`の数で示されます。
### ページコンテンツを構造化する方法 <a id="ページコンテンツを構造化する方法"></a>

Starlightは、ページタイトルをトップレベルの見出しとして自動的に使用し、また各ページの目次の先頭に「概要」という見出しを含めます。各ページを通常のテキストコンテンツで開始し、ページ上の見出しは`<h2>`以下を使用することをおすすめします。
```md
---title: Markdownガイドdescription: StarlightでのMarkdownの使い方---
このページでは、StarlightでMarkdownを使用する方法について説明します。
## インラインスタイル
## 見出し
```

### 見出しの自動アンカーリンク <a id="見出しの自動アンカーリンク"></a>

Markdownで見出しを使用するとアンカーリンクが自動的に付与されるため、ページの特定のセクションに直接リンクできます。
```md
---title: 私のページコンテンツdescription: Starlightの組み込みアンカーリンクの使い方---
## はじめに
同じページの下部にある[結論](#結論)にリンクできます。
## 結論
`https://my-site.com/page1/#はじめに`は、「はじめに」に直接移動します。
```

レベル2（`<h2>`）とレベル3（`<h3>`）の見出しは、ページの目次に自動的に表示されます。
Astroが見出しの`id`をどのように処理するかについて、詳しくは[Astroドキュメント](https://docs.astro.build/ja/guides/markdown-content/#%E8%A6%8B%E5%87%BA%E3%81%97id)を参照してください。
## 補足情報 <a id="補足情報"></a>

補足情報（「警告」や「吹き出し」とも呼ばれます）は、ページのメインコンテンツと並べて補助的な情報を表示するのに便利です。
Starlightは、補足情報をレンダリングするためのカスタムMarkdown構文を提供しています。補足情報のブロックは、コンテンツを囲む3つのコロン`:::`によって示し、`note`（注釈）、`tip`（ヒント）、`caution`（注意）、`danger`（危険）というタイプに設定できます。
他のMarkdownコンテンツを補足情報の中にネストできますが、補足情報は短く簡潔なコンテンツに最も適しています。
### 注釈 <a id="注釈"></a>

```md
:::noteStarlightは、[Astro](https://astro.build/)製のドキュメントサイト用ツールキットです。次のコマンドではじめられます。
``` shnpm create astro@latest -- --template starlight```
:::
```

### カスタムのタイトル <a id="カスタムのタイトル"></a>

補足情報のカスタムタイトルを、補足情報のタイプの後ろに角括弧で囲んで指定できます。たとえば`:::tip[ご存知でしたか？]`のようにできます。
```md
:::tip[ご存知でしたか？]Astroでは[「アイランドアーキテクチャ」](https://docs.astro.build/ja/concepts/islands/)を使用して、より高速なWebサイトを構築できます。:::
```

### カスタムの補足アイコン <a id="カスタムの補足アイコン"></a>

補足情報のタイプまたは[カスタムタイトル](#%E3%82%AB%E3%82%B9%E3%82%BF%E3%83%A0%E3%81%AE%E3%82%BF%E3%82%A4%E3%83%88%E3%83%AB)の後ろに波括弧でカスタムアイコンを指定できます。たとえば`:::tip{icon="heart"}`や`:::tip[ご存知でしたか？]{icon="heart"}`のようにできます。アイコン名は、[Starlightの組み込みアイコン](/ja/reference/icons/#%E3%81%99%E3%81%B9%E3%81%A6%E3%81%AE%E3%82%A2%E3%82%A4%E3%82%B3%E3%83%B3)の名前に設定する必要があります。
```md
:::tip{icon="heart"}Astroでは[「アイランドアーキテクチャ」](https://docs.astro.build/ja/concepts/islands/)を使用して、高速なWebサイトを構築できます。:::
```

### その他のタイプ <a id="その他のタイプ"></a>

注意（Caution）と危険（Danger）の補足は、ユーザーがつまずく可能性のある細かい点に注意を向けさせるのに役立ちます。もしこれらを多用しているとすれば、それはあなたがドキュメントを書いている対象の設計を見直す余地があることのサインかもしれません。
```md
:::cautionもしあなたが素晴らしいドキュメントサイトを望んでいないのであれば、[Starlight](/ja/)は不要かもしれません。:::
:::dangerStarlightの便利な機能のおかげで、ユーザーはより生産的になり、プロダクトはより使いやすくなるかもしれません。
- わかりやすいナビゲーション- ユーザーが設定可能なカラーテーマ- [国際化機能](/ja/guides/i18n/)
:::
```

## 引用 <a id="引用"></a>

>
> これは引用です。他の人の言葉やドキュメントを引用するときによく使われます。
> 引用は、各行の先頭に`>`を付けることで示されます。

```md
> これは引用です。他の人の言葉やドキュメントを引用するときによく使われます。>> 引用は、各行の先頭に`>`を付けることで示されます。
```

## コードブロック <a id="コードブロック"></a>

コードのブロックは、先頭と末尾に3つのバックティック`` ``` ``を持つブロックで示されます。コードブロックを開始するバックティックの後ろに、使用されているプログラミング言語を指定できます。
```js
// シンタックスハイライトされたJavascriptコード。var fun = function lang(l) {  dateformat.i18n = require('./lang/' + l);  return true;};
```

```md
``` js// シンタックスハイライトされたJavascriptコード。var fun = function lang(l) {  dateformat.i18n = require('./lang/' + l);  return true;};```
```

### Expressive Codeの機能 <a id="expressive-codeの機能"></a>

Starlightは、コードブロックのフォーマットを拡張するために[Expressive Code](https://expressive-code.com/)を使用しています。Expressive Codeのテキストマーカーとウィンドウフレームプラグインはデフォルトで有効になっています。コードブロックのレンダリングは、Starlightの[`expressiveCode`設定オプション](/ja/reference/configuration/#expressivecode)により設定できます。
#### テキストマーカー <a id="テキストマーカー"></a>

[Expressive Codeのテキストマーカー](https://expressive-code.com/key-features/text-markers/)をコードブロックの先頭で使うことで、コードブロックの特定の行や部分をハイライトできます。波括弧（`{ }`）を使って行全体をハイライトし、引用符を使ってテキストの文字列をハイライトします。
ハイライトのスタイルは3つあります。コードに注意を向けるための中立的なスタイル、挿入されたコードを示す緑色のスタイル、削除されたコードを示す赤色のスタイルです。テキストと行全体の両方を、デフォルトのマーカー、または`ins=`と`del=`を組み合わせてマークし、目的のハイライトを生成できます。
Expressive Codeには、コードサンプルの外観をカスタマイズするためのさまざまなオプションが用意されています。これらの多くは組み合わせることができ、非常に明快なコードサンプルを作成できます。利用可能な多くのオプションについては、[Expressive Codeのドキュメント](https://expressive-code.com/key-features/text-markers/#configuration)を確認してください。最も一般的な例をいくつか以下に示します。
- [行全体と行の範囲を`{ }`マーカーを使ってマークする](https://expressive-code.com/key-features/text-markers/#marking-full-lines--line-ranges):

[Markdown/MDX](#tab-panel-0-0)[Markdoc](#tab-panel-0-1)`` ```js {2-3}function demo() {  // この行（2行目）と次の行はハイライトされます  return 'このスニペットの3行目です';}``` ```` ```js {% meta="{2-3}" %}function demo() {  // この行（2行目）と次の行はハイライトされます  return 'このスニペットの3行目です';}``` ``

```js
function demo() {  // この行（2行目）と次の行はハイライトされます  return 'このスニペットの3行目です';}
```
- [`" "`マーカーまたは正規表現を使って選択されたテキストをマークする](https://expressive-code.com/key-features/text-markers/#marking-individual-text-inside-lines):

[Markdown/MDX](#tab-panel-1-0)[Markdoc](#tab-panel-1-1)`` ```js "個別の用語" /正規表現.*います/// 個別の用語もハイライトできますfunction demo() {  return '正規表現もサポートされています';}``` ```` ```js {% meta="'個別の用語' /正規表現.*います/" %}// 個別の用語もハイライトできますfunction demo() {  return '正規表現もサポートされています';}``` ``

```js
// 個別の用語もハイライトできますfunction demo() {  return '正規表現もサポートされています';}
```
- [追加、削除されたテキストや行を、`ins`と`del`でマークする](https://expressive-code.com/key-features/text-markers/#selecting-inline-marker-types-mark-ins-del):

[Markdown/MDX](#tab-panel-2-0)[Markdoc](#tab-panel-2-1)`` ```js "return true;" ins="挿入" del="削除"function demo() {  console.log('これらは挿入と削除のマーカーです');  // return文はデフォルトのマーカータイプを使用します  return true;}``` ```` ```js {% meta="'return true;' ins='挿入' del='削除'" %}function demo() {  console.log('これらは挿入と削除のマーカーです');  // return文はデフォルトのマーカータイプを使用します  return true;}``` ``

```js
function demo() {  console.log('これらは挿入と削除のマーカーです');  // return文はデフォルトのマーカータイプを使用します  return true;}
```
- [構文ハイライトと`diff`風の構文を組み合わせる](https://expressive-code.com/key-features/text-markers/#combining-syntax-highlighting-with-diff-like-syntax):

[Markdown/MDX](#tab-panel-3-0)[Markdoc](#tab-panel-3-1)`` ```diff lang="js"  function thisIsJavaScript() {    // このブロック全体はJavaScriptとしてハイライトされますが、    // diffマーカーの追加も可能です！-   console.log('削除される古いコード')+   console.log('新しいキラキラコード！')  }``` ```` ```diff {% meta="lang='js'" %}  function thisIsJavaScript() {    // このブロック全体はJavaScriptとしてハイライトされますが、    // diffマーカーの追加も可能です！-   console.log('削除される古いコード')+   console.log('新しいキラキラコード！')  }``` ``

```js
function thisIsJavaScript() {  // このブロック全体はJavaScriptとしてハイライトされますが、  // diffマーカーの追加も可能です！  console.log('削除される古いコード')  console.log('新しいキラキラコード！')}
```

#### フレームとタイトル <a id="フレームとタイトル"></a>

コードブロックをウィンドウのようなフレームの中にレンダリングできます。シェルスクリプト言語（`bash`や`sh`など）には、ターミナルウィンドウのようなフレームが使用されます。その他の言語は、タイトルを含んでいる場合、コードエディタスタイルのフレーム内に表示されます。
`title="..."`属性を、コードブロックの開始を表わすバックティックと言語識別子の後ろに続けて記述するか、コードの最初の行にファイル名コメントを記述することで、コードブロックにオプションでタイトルを設定できます。
- [Markdown/MDX](#tab-panel-4-0)[Markdoc](#tab-panel-4-1)`` ```js// my-test-file.jsconsole.log('Hello World!');``` ```` ```js// my-test-file.jsconsole.log('Hello World!');``` ``

*my-test-file.js*

```js
console.log('Hello World!');
```
- [Terminalウィンドウにタイトルを追加する](https://expressive-code.com/key-features/frames/#terminal-frames)

[Markdown/MDX](#tab-panel-5-0)[Markdoc](#tab-panel-5-1)`` ```bash title="依存関係のインストール中…"npm install``` ```` ```bash {% title="依存関係のインストール中…" %}npm install``` ``

*依存関係のインストール中…*

```bash
npm install
```
- [`frame="none"`によりウィンドウフレームを無効化する](https://expressive-code.com/key-features/frames/#overriding-frame-types)

[Markdown/MDX](#tab-panel-6-0)[Markdoc](#tab-panel-6-1)`` ```bash frame="none"echo "bash言語を使用していますが、これはターミナルとしてレンダリングされません"``` ```` ```bash {% frame="none" %}echo "bash言語を使用していますが、これはターミナルとしてレンダリングされません"``` ``

```bash
echo "bash言語を使用していますが、これはターミナルとしてレンダリングされません"
```

## Details <a id="details"></a>

Details（「ディスクロージャー」や「アコーディオン」とも呼ばれます）は、すぐには必要ないコンテンツを非表示にするのに便利です。ユーザーは短い要約をクリックして、コンテンツ全体を展開・表示できます。
Markdownコンテンツ内で標準のHTML要素[`<details>`](https://developer.mozilla.org/ja/docs/Web/HTML/Element/details)と[`<summary>`](https://developer.mozilla.org/ja/docs/Web/HTML/Element/summary)を使用して、ディスクロージャーウィジェットを作成できます。
`<details>`要素の中には、他のMarkdown構文をネストできます。
> **アンドロメダ座が最もよく見えるのはいつ、どこ？**

[アンドロメダ座](https://ja.wikipedia.org/wiki/%E3%82%A2%E3%83%B3%E3%83%89%E3%83%AD%E3%83%A1%E3%83%80%E5%BA%A7)は、北緯`+90°`から南緯`-40°`の間の緯度で、11月の夜空に最もよく見えます。
```md
<details><summary>アンドロメダ座が最もよく見えるのはいつ、どこ？</summary>
[アンドロメダ座](https://ja.wikipedia.org/wiki/アンドロメダ座)は、北緯`+90°`から南緯`-40°`の間の緯度で、11月の夜空に最もよく見えます。
</details>
```

## 脚注 <a id="脚注"></a>

[脚注](https://www.markdownguide.org/extended-syntax/#footnotes)は、コンテンツの流れを中断することなく、簡潔な参照や補足を追加するのに便利です。脚注は、ページの下部に集められた参照テキストへジャンプする、番号付きの上付きリンクとして表示されます。
脚注は、角括弧とキャレット、番号付き参照を使用して定義します。
```md
ここに脚注[^1]があり、その後にテキストが続きます。
[^1]: 参照内容。
```

## その他の一般的なMarkdown機能 <a id="その他の一般的なmarkdown機能"></a>

Starlightは、リストやテーブルなど、その他のMarkdown記法をすべてサポートしています。Markdownのすべての構文要素の概要については、[The Markdown GuideのMarkdownチートシート](https://www.markdownguide.org/cheat-sheet/)を参照してください。
## 高度なMarkdownとMDXの設定 <a id="高度なmarkdownとmdxの設定"></a>

Starlightは、Astroの[`markdown.processor`](https://docs.astro.build/ja/reference/configuration-reference/#markdownprocessor)設定を使用してMarkdownとMDXをレンダリングします。設定したプロセッサーにプラグインやオプションを渡すことで、カスタムの構文や動作をサポートできます。詳しくは、Astroドキュメントの[「Markdownプロセッサプラグイン」](https://docs.astro.build/ja/guides/markdown-content/#markdown%E3%83%97%E3%83%AD%E3%82%BB%E3%83%83%E3%82%B5%E3%83%97%E3%83%A9%E3%82%B0%E3%82%A4%E3%83%B3)を参照してください。
## Markdoc <a id="markdoc"></a>

Starlightは、実験的な[Astro Markdoc統合](https://docs.astro.build/ja/guides/integrations-guide/markdoc/)とStarlight Markdocプリセットを使用して、Markdocでのコンテンツ作成をサポートしています。
### Markdocで新しいプロジェクトを作成する <a id="markdocで新しいプロジェクトを作成する"></a>

`create astro`を使用して、Markdocが事前設定された新しいStarlightプロジェクトを開始します。
<!-- tab: npm -->

```sh
npm create astro@latest -- --template starlight/markdoc
```
<!-- tab: pnpm -->

```sh
pnpm create astro --template starlight/markdoc
```
<!-- tab: Yarn -->

```sh
yarn create astro --template starlight/markdoc
```

### 既存のプロジェクトにMarkdocを追加する <a id="既存のプロジェクトにmarkdocを追加する"></a>

既にStarlightサイトがあり、Markdocを追加したい場合は、以下の手順に従ってください。
1. AstroのMarkdoc統合を追加します。
[npm](#tab-panel-8-0)[pnpm](#tab-panel-8-1)[Yarn](#tab-panel-8-2)`npx astro add markdoc``pnpm astro add markdoc``yarn astro add markdoc`
2. Starlight Markdocプリセットをインストールします。
[npm](#tab-panel-9-0)[pnpm](#tab-panel-9-1)[Yarn](#tab-panel-9-2)`npm install @astrojs/starlight-markdoc``pnpm add @astrojs/starlight-markdoc``yarn add @astrojs/starlight-markdoc`
3. `markdoc.config.mjs`にMarkdoc設定ファイルを作成し、Starlight Markdocプリセットを使用します。

```js
import { defineMarkdocConfig } from '@astrojs/markdoc/config';import starlightMarkdoc from '@astrojs/starlight-markdoc';
export default defineMarkdocConfig({  extends: [starlightMarkdoc()],});
```

Markdocの構文と機能についてさらに学ぶには、[Markdocのドキュメント](https://markdoc.dev/docs/syntax)または[Astro Markdoc統合ガイド](https://docs.astro.build/ja/guides/integrations-guide/markdoc/)を参照してください。
### Markdocプリセットの設定 <a id="markdocプリセットの設定"></a>

`starlightMarkdoc()`プリセットは、以下の設定オプションを受け付けます。
#### `headingLinks` <a id="headinglinks"></a>

**type:** `boolean`  

**default:** `true`
見出しにクリック可能なアンカーリンクを付けてレンダリングするかどうかを制御します。MarkdownおよびMDXファイルに適用される[`markdown.headingLinks`](/ja/reference/configuration/#markdown)オプションと同等です。
```js
export default defineMarkdocConfig({  // デフォルトの見出しアンカーリンクのサポートを無効にする  extends: [starlightMarkdoc({ headingLinks: false })],});
```