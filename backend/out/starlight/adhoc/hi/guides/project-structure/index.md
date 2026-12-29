---
title: Project Structure | Starlight
source_url: https://starlight.astro.build/hi/guides/project-structure
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:15.127873Z'
content_hash: 6df528493071aafa064b3e4bdbcb06f97af517ca0e3d8673cafd923e9d4d29c3
breadcrumbs: []
parent: null
order: 226
license: null
---

# Project Structure <a id="_top"></a>

यह कंटेंट अभी तक आपकी भाषा में उपलब्ध नहीं है।
This guide will show you how a Starlight project is organized and what the different files in your project do.
Starlight projects generally follow the same file and directory structure as other Astro projects. See [Astro’s project structure documentation](https://docs.astro.build/en/basics/project-structure/) for more detail.
## Files and directories <a id="files-and-directories"></a>

- `astro.config.mjs` — The Astro configuration file; includes the Starlight integration and configuration.
- `src/content.config.ts` — Content collections configuration file; adds Starlight’s frontmatter schemas to your project.
- `src/content/docs/` — Content files. Starlight turns each `.md`, `.mdx` or `.mdoc` file in this directory into a page on your site.
- `src/content/i18n/` (optional) — Translation data to support [internationalization](/guides/i18n/).
- `src/` — Other source code and files (components, styles, images, etc.) for your project.
- `public/` — Static assets (fonts, favicon, PDFs, etc.) that will not be processed by Astro.

## Example project contents <a id="example-project-contents"></a>

A Starlight project directory might look like this:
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