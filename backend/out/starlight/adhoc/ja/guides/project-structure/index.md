---
title: ディレクトリ構成 | Starlight
source_url: https://starlight.astro.build/ja/guides/project-structure
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:46.930024Z'
content_hash: 5207f7be81ca188c5f6f3f79ae16af79c8ccd24f27f56efa9de5dd17a05aa8a0
breadcrumbs: []
parent: null
order: 334
license: null
---

# ディレクトリ構成 <a id="_top"></a>

このガイドでは、Starlightプロジェクトの構成と、プロジェクト内のさまざまなファイルの役割について説明します。
Starlightプロジェクトは、基本的に他のAstroプロジェクトと同じファイル・ディレクトリ構成に従います。詳細については、[Astroのディレクトリ構成のドキュメント](https://docs.astro.build/ja/basics/project-structure/)を参照してください。
## ファイルとディレクトリ <a id="ファイルとディレクトリ"></a>

- `astro.config.mjs` — Astroの設定ファイルで、ここにStarlightのインテグレーションや設定を記述します。
- `src/content.config.ts` — コンテンツコレクションの設定ファイルで、Starlightのフロントマタースキーマをプロジェクトに追加します。
- `src/content/docs/` — コンテンツのファイルが置かれます。Starlightは、このディレクトリ内の各`.md`、`.mdx`、`.mdoc`ファイルを、サイトのページへと変換します。
- `src/content/i18n/`（任意） — [国際化](/ja/guides/i18n/)をサポートするための翻訳データが置かれます。
- `src/` — プロジェクトの他のソースコードやファイル（コンポーネント、スタイル、画像など）が置かれます。
- `public/` — Astroによって処理されない静的アセット（フォント、ファビコン、PDFなど）が置かれます。

## プロジェクトの中身の例 <a id="プロジェクトの中身の例"></a>

Starlightプロジェクトのディレクトリは、次のようになります。
- 

> **public/**

  - favicon.svg
- 

> **src/**

  - 

> **assets/**

    - logo.svg
    - screenshot.jpg
  - 

> **components/**

    - CustomButton.astro
    - InteractiveWidget.jsx
  - 

> **content/**

    - 

> **docs/**

      - 

> **guides/**

        - 01-getting-started.md
        - 02-advanced.md
      - index.mdx
  - content.config.ts
- astro.config.mjs
- package.json
- tsconfig.json