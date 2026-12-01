---
title: Themes | EmDash
source_url: https://docs.emdashcms.com/themes/overview
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:20.692997Z'
content_hash: 05df35ec2f6ac701d3edf9220f3a792778d50cb48019df1ed66f8b52f3d9a47b
breadcrumbs: []
parent: null
order: 90
license: null
---

# Themes <a id="_top"></a>

An EmDash theme is a complete Astro project distributed as a `create-astro` template. It contains the public routes and components, EmDash runtime configuration, and an optional seed file for the site’s initial content model.
There is no runtime theme package or template hierarchy. After scaffolding, the theme files belong to the site and can be edited directly.
## Theme contents <a id="theme-contents"></a>
[Section titled “Theme contents”](#theme-contents)

Current EmDash templates use these paths:
*Template structure*

```text
astro.config.mjspackage.jsonseed/└── seed.jsonsrc/├── components/├── layouts/├── live.config.ts├── pages/└── styles/
```

- `astro.config.mjs` configures server output, the deployment adapter, EmDash, the database, and storage.
- `src/live.config.ts` registers the `_emdash` live collection.
- `src/pages/` defines public routes.
- `seed/seed.json` can declare initial collections, fields, settings, taxonomies, bylines, menus, redirects, widget areas, sections, and sample content.
- `package.json#emdash.seed` points to the seed file.

The blank template deliberately has no user seed and falls back to EmDash’s built-in default seed. The other current templates point to `seed/seed.json`.
## Install a template <a id="install-a-template"></a>
[Section titled “Install a template”](#install-a-template)

The following command scaffolds the Node blog template:
*Terminal window*

```bash
npm create astro@latest -- --template @emdash-cms/template-blog
```

Use the corresponding `-cloudflare` package for a Cloudflare Workers project:
*Terminal window*

```bash
npm create astro@latest -- --template @emdash-cms/template-blog-cloudflare
```

Current template packages include:
```mermaid
block-beta
columns 3
  h_0["<b>Purpose</b>"]
  h_1["<b>Node</b>"]
  h_2["<b>Cloudflare</b>"]
  c_0_0["Empty project shell"]
  c_0_1["`@emdash-cms/template-blank`"]
  c_0_2["No current counterpart"]
  c_1_0["Basic pages site"]
  c_1_1["`@emdash-cms/template-starter`"]
  c_1_2["`@emdash-cms/template-starter-cloudflare`"]
  c_2_0["Posts, pages, categories, tags, and widgets"]
  c_2_1["`@emdash-cms/template-blog`"]
  c_2_2["`@emdash-cms/template-blog-cloudflare`"]
  c_3_0["Project portfolio"]
  c_3_1["`@emdash-cms/template-portfolio`"]
  c_3_2["`@emdash-cms/template-portfolio-cloudflare`"]
  c_4_0["Marketing pages composed from versioned blocks"]
  c_4_1["`@emdash-cms/template-marketing`"]
  c_4_2["`@emdash-cms/template-marketing-cloudflare`"]
```

| Purpose | Node | Cloudflare |
|---|---|---|
| Empty project shell | `@emdash-cms/template-blank` | No current counterpart |
| Basic pages site | `@emdash-cms/template-starter` | `@emdash-cms/template-starter-cloudflare` |
| Posts, pages, categories, tags, and widgets | `@emdash-cms/template-blog` | `@emdash-cms/template-blog-cloudflare` |
| Project portfolio | `@emdash-cms/template-portfolio` | `@emdash-cms/template-portfolio-cloudflare` |
| Marketing pages composed from versioned blocks | `@emdash-cms/template-marketing` | `@emdash-cms/template-marketing-cloudflare` |


After scaffolding, install dependencies and start the generated site:
*Terminal window*

```bash
cd my-sitenpm installnpm run dev
```

Open `http://localhost:4321/_emdash/admin`. The first visit redirects to setup, where you enter the site identity and administrator details. When the selected template has sample entries, the wizard also lets you include or omit them. Including them is useful while evaluating the design because the routes have realistic content to render.
## First setup <a id="first-setup"></a>
[Section titled “First setup”](#first-setup)

EmDash reads the seed at build time. It looks in this order:
1. `.emdash/seed.json`.
2. The path in `package.json#emdash.seed`.
3. `seed/seed.json`.
4. The built-in default seed when no user seed is found.

On the first admin visit, the setup wizard shows seed metadata and lets the administrator choose whether to include sample content. It applies the seed to an empty database and records setup completion. Later starts do not reapply the seed to an existing site.
## Customize the installed site <a id="customize-the-installed-site"></a>
[Section titled “Customize the installed site”](#customize-the-installed-site)

Edit the generated project directly:
- Change route files in `src/pages/`.
- Change shared markup in `src/layouts/` and `src/components/`.
- Change the initial model in `seed/seed.json` before first setup.
- Manage an existing site’s model under **Content Types** in the admin.

Use [Creating themes](/themes/creating-themes/) to prepare a reusable template and [Seed files](/themes/seed-files/) for the complete seed contract.