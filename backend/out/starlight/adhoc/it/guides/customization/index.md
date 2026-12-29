---
title: Customizing Starlight | Starlight
source_url: https://starlight.astro.build/it/guides/customization
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:59.030258Z'
content_hash: 51cae19657bceaa081c4e85b6560ee489a66e2e452f2f643c3d09a6ccf41e7a3
breadcrumbs: []
parent: null
order: 294
license: null
---

# Customizing Starlight <a id="_top"></a>

Questi contenuti non sono ancora disponibili nella tua lingua.
Starlight provides sensible default styling and features, so you can get started quickly with no configuration needed.
When you want to start customizing the look and feel of your Starlight site, this guide has you covered.
## Add your logo <a id="add-your-logo"></a>

Adding a custom logo to the site header is a quick way to add your individual branding to a Starlight site.
1. Add your logo image file to the `src/assets/` directory:
src/
assets/
**my-logo.svg**content/…astro.config.mjs
2. Add the path to your logo as Starlight’s [`logo.src`](/reference/configuration/#logo) option in `astro.config.mjs`:

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Docs With My Logo',      logo: {        src: './src/assets/my-logo.svg',      },    }),  ],});
```

By default, the logo will be displayed alongside your site’s `title`.
If your logo image already includes the site title, you can visually hide the title text by setting the `replacesTitle` option.
The `title` text will still be included for screen readers so that the header remains accessible.
```js
starlight({  title: 'Docs With My Logo',  logo: {    src: './src/assets/my-logo.svg',    replacesTitle: true,  },}),
```

### Light and dark logo variants <a id="light-and-dark-logo-variants"></a>

You can display different versions of your logo in light and dark modes.
1. Add an image file for each variant to `src/assets/`:
src/
assets/
**light-logo.svg****dark-logo.svg**content/…astro.config.mjs
2. Add the path to your logo variants as the `light` and `dark` options instead of `src` in `astro.config.mjs`:

```js
starlight({  title: 'Docs With My Logo',  logo: {    light: './src/assets/light-logo.svg',    dark: './src/assets/dark-logo.svg',  },}),
```

## Enable sitemap <a id="enable-sitemap"></a>

Starlight has built-in support for generating a sitemap. Enable sitemap generation by setting your URL as `site` in `astro.config.mjs`:
*astro.config.mjs*

```js
export default defineConfig({  site: 'https://stargazers.club',  integrations: [starlight({ title: 'Site with sitemap' })],});
```

Learn how to [add a sitemap link to `robots.txt`](https://docs.astro.build/en/guides/integrations-guide/sitemap/#sitemap-link-in-robotstxt) in the Astro Docs.
## Page layout <a id="page-layout"></a>

By default, Starlight pages use a layout with a global navigation sidebar and a table of contents that shows the current page headings.
You can apply a wider page layout without sidebars by setting [`template: splash`](/reference/frontmatter/#template) in a page’s frontmatter.
This works particularly well for landing pages and you can see it in action on the [homepage of this site](/).
*src/content/docs/index.md*

```md
---title: My Landing Pagetemplate: splash---
```

## Table of contents <a id="table-of-contents"></a>

Starlight displays a table of contents on each page to make it easier for readers to jump to the heading they are looking for.
You can customize — or even disable — the table of contents globally in the Starlight integration or on a page-by-page basis in frontmatter.
By default, `<h2>` and `<h3>` headings are included in the table of contents. Change which headings levels to include site-wide using the `minHeadingLevel` and `maxHeadingLevel` options in your [global `tableOfContents`](/reference/configuration/#tableofcontents). Override these defaults on an individual page by adding the corresponding [frontmatter `tableOfContents`](/reference/frontmatter/#tableofcontents) properties:
<!-- tab: Frontmatter -->

```md
---title: Page with only H2s in the table of contentstableOfContents:  minHeadingLevel: 2  maxHeadingLevel: 2---
```
<!-- tab: Global config -->

```js
defineConfig({  integrations: [    starlight({      title: 'Docs with custom table of contents config',      tableOfContents: { minHeadingLevel: 2, maxHeadingLevel: 2 },    }),  ],});
```

Disable the table of contents entirely by setting the `tableOfContents` option to `false`:
<!-- tab: Frontmatter -->

```md
---title: Page without a table of contentstableOfContents: false---
```
<!-- tab: Global config -->

```js
defineConfig({  integrations: [    starlight({      title: 'Docs with table of contents disabled globally',      tableOfContents: false,    }),  ],});
```

## Social links <a id="social-links"></a>

Starlight has built-in support for adding links to your social media accounts to the site header via the [`social`](/reference/configuration/#social) option in the Starlight integration.
Each entry in the `social` array must be an object with three properties:
- `icon`: one of Starlight’s [built-in icons](/reference/icons/), e.g. `"github"`.
- `label`: an accessible label for the link, e.g. `"GitHub"`.
- `href`: the URL for the link, e.g. `"https://github.com/withastro/starlight"`.

The following example adds links to the Astro Discord chat and the Starlight GitHub repository:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Docs With Social Links',      social: [        { icon: 'discord', label: 'Discord', href: 'https://astro.build/chat' },        {          icon: 'github',          label: 'GitHub',          href: 'https://github.com/withastro/starlight',        },      ],    }),  ],});
```

## Edit links <a id="edit-links"></a>

Starlight can display an “Edit page” link in each page’s footer.
This makes it easy for a reader to find the file to edit to improve your docs.
For open-source projects in particular, this can help encourage contributions from your community.
To enable edit links, set  to the URL used to edit your repository in the Starlight integration config.
The value of `editLink.baseUrl` will be prepended to the path to the current page to form the full edit link.
Common patterns include:
- GitHub: `https://github.com/USER_NAME/REPO_NAME/edit/BRANCH_NAME/`
- GitLab: `https://gitlab.com/USER_NAME/REPO_NAME/-/edit/BRANCH_NAME/`

If your Starlight project is not in the root of your repository, include the path to the project at the end of the base URL.
This example shows the edit link configured for the Starlight docs, which live in the `docs/` subdirectory on the `main` branch of the `withastro/starlight` repository on GitHub:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Docs With Edit Links',      editLink: {        baseUrl: 'https://github.com/withastro/starlight/edit/main/docs/',      },    }),  ],});
```

## Custom 404 page <a id="custom-404-page"></a>

Starlight sites display a simple 404 page by default.
You can customize this by adding a `404.md` (or `404.mdx`) file to your `src/content/docs/` directory:
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - **404.md**
      - index.md
- astro.config.mjs

You can use all of Starlight’s page layout and customization techniques in your 404 page. For example, the default 404 page uses the [`splash` template](#page-layout) and [`hero`](/reference/frontmatter/#hero) component in frontmatter:
*src/content/docs/404.md*

```md
---title: '404'template: splasheditUrl: falsehero:  title: '404'  tagline: Page not found. Check the URL or try using the search bar.---
```

### Disabling the default 404 page <a id="disabling-the-default-404-page"></a>

If your project requires an entirely customized 404 layout, you can create a `src/pages/404.astro` route and set the [`disable404Route`](/reference/configuration/#disable404route) config option to disable Starlight’s default route:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Docs With Custom 404',      disable404Route: true,    }),  ],});
```

## Custom fonts <a id="custom-fonts"></a>

By default, Starlight uses sans-serif fonts available on a user’s local device for all text.
This ensures documentation loads quickly in a font that is familiar to each user, without requiring extra bandwidth to download large font files.
If you must add a custom font to your Starlight site, you can set up fonts to use in custom CSS files or with any other [Astro styling technique](https://docs.astro.build/en/guides/styling/).
### Set up fonts <a id="set-up-fonts"></a>

If you already have font files, follow the [local set-up guide](#set-up-local-font-files).
To use Google Fonts, follow the [Fontsource set-up guide](#set-up-a-fontsource-font).
#### Set up local font files <a id="set-up-local-font-files"></a>

1. Add your font files to a `src/fonts/` directory and create an empty `font-face.css` file:
src/
content/…fonts/
**CustomFont.woff2****font-face.css**astro.config.mjs
2. Add an [`@font-face` declaration](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face) for each of your fonts in `src/fonts/font-face.css`.
Use a relative path to the font file in the `url()` function.

*src/fonts/font-face.css*

```css
@font-face {  font-family: 'Custom Font';  /* Use a relative path to the local font file in `url()`. */  src: url('./CustomFont.woff2') format('woff2');  font-weight: normal;  font-style: normal;  font-display: swap;}
```
3. Add the path to your `font-face.css` file to Starlight’s `customCss` array in `astro.config.mjs`:

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Docs With a Custom Typeface',      customCss: [        // Relative path to your @font-face CSS file.        './src/fonts/font-face.css',      ],    }),  ],});
```

#### Set up a Fontsource font <a id="set-up-a-fontsource-font"></a>

The [Fontsource](https://fontsource.org/) project simplifies using Google Fonts and other open-source fonts.
It provides npm modules you can install for the fonts you want to use and includes ready-made CSS files to add to your project.
1. Find the font you want to use in [Fontsource’s catalog](https://fontsource.org/).
This example will use [IBM Plex Serif](https://fontsource.org/fonts/ibm-plex-serif).
2. Install the package for your chosen font.
You can find the package name by clicking “Install” on the Fontsource font page.
[npm](#tab-panel-2-0)[pnpm](#tab-panel-2-1)[Yarn](#tab-panel-2-2)`npm install @fontsource/ibm-plex-serif``pnpm add @fontsource/ibm-plex-serif``yarn add @fontsource/ibm-plex-serif`
3. Add Fontsource CSS files to Starlight’s `customCss` array in `astro.config.mjs`:

Fontsource ships multiple CSS files for each font. See the [Fontsource documentation](https://fontsource.org/docs/getting-started/install#4-weights-and-styles) on including different weights and styles to understand which to use.

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Docs With a Custom Typeface',      customCss: [        // Fontsource files for to regular and semi-bold font weights.        '@fontsource/ibm-plex-serif/400.css',        '@fontsource/ibm-plex-serif/600.css',      ],    }),  ],});
```

### Use fonts <a id="use-fonts"></a>

To apply the font you set up to your site, use your chosen font’s name in a [custom CSS file](/guides/css-and-tailwind/#custom-css-styles).
For example, to override Starlight’s default font everywhere, set the `--sl-font` custom property:
*src/styles/custom.css*

```css
:root {  --sl-font: 'IBM Plex Serif', serif;}
```

You can also write more targeted CSS if you want to apply your font more selectively.
For example, to only set a font on the main content, but not the sidebars:
*src/styles/custom.css*

```css
main {  font-family: 'IBM Plex Serif', serif;}
```

Follow the [custom CSS instructions](/guides/css-and-tailwind/#custom-css-styles) to add your styles to your site.