---
title: Project Structure | Starlight
source_url: https://starlight.astro.build/fa/guides/project-structure
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:09.298784Z'
content_hash: 9a029f2d69e311f9fcf87afdcb9e63f5f2be8e2c725e3b9e59b9223bbb8939de
breadcrumbs: []
parent: null
order: 143
license: null
---

# Project Structure <a id="_top"></a>

این محتوا هنوز به زبان شما در دسترس نیست.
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