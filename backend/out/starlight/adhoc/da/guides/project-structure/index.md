---
title: Project Structure | Starlight
source_url: https://starlight.astro.build/da/guides/project-structure
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:28.781054Z'
content_hash: b55f14fdf72c132b492e729037f4a92ce82fa6b4ce03a16fbafce102efb77bf1
breadcrumbs: []
parent: null
order: 34
license: null
---

# Project Structure <a id="_top"></a>

Dette indhold er ikke tilgængeligt i dit sprog endnu.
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