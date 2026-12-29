---
title: 入門 | Starlight
source_url: https://starlight.astro.build/ja/getting-started
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:13.828308Z'
content_hash: 564cb63c8017422d71a4d1d8cfeda7c433c2ad815ee8d53752445e46080ad7ae
breadcrumbs: []
parent: null
order: 327
license: null
---

# 入門 <a id="_top"></a>

Starlightは、[Astro](https://astro.build)の上に構築された、フル機能のドキュメント向けテーマです。このガイドは、あなたが新しいプロジェクトを始める手助けをします。既存のAstroプロジェクトにStarlightを追加するには、[手動セットアップの手順](/ja/manual-setup/)を参照してください。
## クイックスタート <a id="クイックスタート"></a>

### 新しいプロジェクトの作成 <a id="新しいプロジェクトの作成"></a>

ターミナルで以下のコマンドを実行し、Astro + Starlightの新しいプロジェクトを作成します。
<!-- tab: npm -->

```sh
npm create astro@latest -- --template starlight
```
<!-- tab: pnpm -->

```sh
pnpm create astro --template starlight
```
<!-- tab: Yarn -->

```sh
yarn create astro --template starlight
```

これにより、サイトに必要なすべてのファイルと設定が含まれた、新しい[プロジェクトディレクトリ](/ja/guides/project-structure/)が作成されます。
### 開発用サーバーの起動 <a id="開発用サーバーの起動"></a>

ローカルで作業する場合、[Astroの開発サーバー](https://docs.astro.build/ja/reference/cli-reference/#astro-dev)により作業内容のプレビューができ、また変更を加えるとブラウザが自動的に更新されます。
プロジェクトのディレクトリ内で以下のコマンドを実行して、開発サーバーを起動します。
<!-- tab: npm -->

```sh
npm run dev
```
<!-- tab: pnpm -->

```sh
pnpm dev
```
<!-- tab: Yarn -->

```sh
yarn dev
```

ターミナルにローカルプレビューのURLが表示されます。このURLを開くと、サイトを閲覧できます。
### コンテンツの追加 <a id="コンテンツの追加"></a>

Starlightに新しいコンテンツを追加したり、既存のファイルを追加したりする準備ができました！
`src/content/docs/`ディレクトリにMarkdownファイルを作成することで、サイトに新しいページを追加できます。
ファイルベースのルーティングや、MDXとMarkdocファイルのサポートについて、詳しくは[「ページ」](/ja/guides/pages/)ガイドを参照してください。
### 次のステップ <a id="次のステップ"></a>

- **設定:** [「Starlightのカスタマイズ」](/ja/guides/customization/)で、よく使われるオプションについて学びましょう。
- **ナビゲーション:** [「サイドバーのナビゲーション」](/ja/guides/sidebar/)ガイドで、サイドバーを設定しましょう。
- **コンポーネント:** [「コンポーネント」](/ja/components/using-components/)ガイドで、カードやタブなどの組み込みコンポーネントを確認しましょう。
- **拡張:** [「プラグイン」](/ja/resources/plugins/)や[「テーマ」](/ja/resources/themes/)のカタログで、コミュニティ製のアドオンを探してみましょう。
- **デプロイ:** Astroドキュメントの[「サイトのデプロイ」](https://docs.astro.build/ja/guides/deploy/)ガイドを参考に、あなたの作品を公開しましょう。

## Starlightを更新する <a id="starlightを更新する"></a>

StarlightはAstroインテグレーションです。ターミナルで以下のコマンドを実行すると、他のAstroパッケージと一緒にStarlightを更新できます。
<!-- tab: npm -->

```sh
npx @astrojs/upgrade
```
<!-- tab: pnpm -->

```sh
pnpm dlx @astrojs/upgrade
```
<!-- tab: Yarn -->

```sh
yarn dlx @astrojs/upgrade
```

[Starlightのチェンジログ](https://github.com/withastro/starlight/blob/main/packages/starlight/CHANGELOG.md)から、各リリースでおこなわれた変更の全リストを確認できます。
## Starlightのトラブルシューティング <a id="starlightのトラブルシューティング"></a>

[プロジェクト設定](/ja/reference/configuration/)と[個別ページのフロントマターの設定](/ja/reference/frontmatter/)のリファレンスページを確認して、Starlightサイトが正しく設定され、正常に動作していることを確認してください。コンテンツの追加やStarlightサイトのカスタマイズについては、サイドバーにあるガイドを参照してください。
これらのドキュメントで答えが見つからない場合は、Astroに関してより詳細に記述されている[Astroドキュメント](https://docs.astro.build)を参照してください。Starlightテーマの下でAstroがどのように動作しているかを理解することで、疑問が解消されるかもしれません。
また、[GitHub上でStarlightのIssue](https://github.com/withastro/starlight/issues)を確認したり、[AstroのDiscord](https://astro.build/chat/)で活発でフレンドリーなコミュニティに助けを求めることもできます！`#support`フォーラムに「starlight」タグを付けて質問を投稿したり、`#starlight`専用のチャンネルにアクセスして、現在の開発などについて議論しましょう！