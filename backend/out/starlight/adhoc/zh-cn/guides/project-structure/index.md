---
title: 项目结构 | Starlight
source_url: https://starlight.astro.build/zh-cn/guides/project-structure
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:46.432289Z'
content_hash: 8f088d28825e4dd49ca7345e678c10df80009bccab44646628dea74f330b8ca9
breadcrumbs: []
parent: null
order: 597
license: null
---

# 项目结构 <a id="_top"></a>

本指南将向你展示 Starlight 项目的组织方式以及项目中的不同文件的作用。
Starlight 项目通常遵循与其他 Astro 项目相同的文件和目录结构。有关更多详细信息，请参阅 [Astro 的项目结构文档](https://docs.astro.build/zh-cn/basics/project-structure/)。
## 文件和目录 <a id="文件和目录"></a>

- `astro.config.mjs` — Astro 配置文件；包括 Starlight 集成和配置。
- `src/content.config.ts` — 内容集合配置文件；将 Starlight 的 frontmatter 模式添加到你的项目中。
- `src/content/docs/` — 内容文件。Starlight 将此目录中的每个 `.md`、`.mdx` 或 `.mdoc` 文件转换为站点上的一个页面。
- `src/content/i18n/` (可选) — 支持[国际化](/zh-cn/guides/i18n/)的翻译数据。
- `src/` — 项目的其他源代码和文档（组件、样式、图像等）。
- `public/` — 静态资源（字体、网站图标、PDF 等）不会被 Astro 处理。

## 示例项目内容 <a id="示例项目内容"></a>

一个 Starlight 项目目录可能如下所示：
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