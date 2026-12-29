---
title: CSS & Styling | Starlight
source_url: https://starlight.astro.build/it/guides/css-and-tailwind
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:00.184762Z'
content_hash: 27b4c50e5f6ca97110fbbbe23c0b38361737e14057e6fffe3e0f064ec354f94f
breadcrumbs: []
parent: null
order: 293
license: null
---

# CSS & Styling <a id="_top"></a>

Questi contenuti non sono ancora disponibili nella tua lingua.
You can style your Starlight site with custom CSS files or use the Starlight Tailwind plugin.
For a quick way to change the default style of your site, check out [community themes](/resources/themes/).
## Custom CSS styles <a id="custom-css-styles"></a>

Customize the styles applied to your Starlight site by providing additional CSS files to modify or extend Starlight’s default styles.
1. Add a CSS file to your `src/` directory.
For example, you could set a wider default column width and larger text size for page titles:

*src/styles/custom.css*

```css
:root {  --sl-content-width: 50rem;  --sl-text-5xl: 3.5rem;}
```
2. Add the path to your CSS file to Starlight’s `customCss` array in `astro.config.mjs`:

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Docs With Custom CSS',      customCss: [        // Relative path to your custom CSS file        './src/styles/custom.css',      ],    }),  ],});
```

You can see all the CSS custom properties used by Starlight that you can set to customize your site in the [`props.css` file on GitHub](https://github.com/withastro/starlight/blob/main/packages/starlight/src/style/props.css).
### Cascade layers <a id="cascade-layers"></a>

Starlight uses [cascade layers](https://developer.mozilla.org/en-US/docs/Learn/CSS/Building_blocks/Cascade_layers) internally to manage the order of its styles.
This ensures a predictable CSS order and allows for simpler overrides.
Any custom unlayered CSS will override the default Starlight styles.
If you are using cascade layers, you can use [`@layer`](https://developer.mozilla.org/en-US/docs/Web/CSS/@layer) in your custom CSS to define the order of precedence for different layers relative to styles from the `starlight` layer:
*src/styles/custom.css*

```css
@layer my-reset, starlight, my-overrides;
```

The example above defines a custom layer named `my-reset`, applied before all Starlight layers, and another named `my-overrides`, applied after all Starlight layers.
Any styles in the `my-overrides` layer would take precedence over Starlight’s styles, but Starlight could still change styles set in the `my-reset` layer.
## Tailwind CSS <a id="tailwind-css"></a>

Tailwind CSS v4 support in Astro projects is provided by the [Tailwind Vite plugin](https://tailwindcss.com/docs/installation/using-vite).
Starlight provides complementary CSS to help configure Tailwind for compatibility with Starlight’s styles.
The Starlight Tailwind CSS applies the following configuration:
- Configures Tailwind’s `dark:` variants to work with Starlight’s dark mode.
- Uses Tailwind [theme colors and fonts](#styling-starlight-with-tailwind) in Starlight’s UI.
- Restores essential parts of Tailwind’s Preflight reset styles.

### Create a new project with Tailwind <a id="create-a-new-project-with-tailwind"></a>

Start a new Starlight project with Tailwind CSS pre-configured using `create astro`:
<!-- tab: npm -->

```sh
npm create astro@latest -- --template starlight/tailwind
```
<!-- tab: pnpm -->

```sh
pnpm create astro --template starlight/tailwind
```
<!-- tab: Yarn -->

```sh
yarn create astro --template starlight/tailwind
```

### Add Tailwind to an existing project <a id="add-tailwind-to-an-existing-project"></a>

If you already have a Starlight site and want to add Tailwind CSS, follow these steps.
1. Set up Tailwind in your project by running the following command and following the instructions in your terminal:
[npm](#tab-panel-1-0)[pnpm](#tab-panel-1-1)[Yarn](#tab-panel-1-2)`npx astro add tailwind``pnpm astro add tailwind``yarn astro add tailwind`
2. Install Starlight’s Tailwind compatibility package:
[npm](#tab-panel-2-0)[pnpm](#tab-panel-2-1)[Yarn](#tab-panel-2-2)`npm install @astrojs/starlight-tailwind``pnpm add @astrojs/starlight-tailwind``yarn add @astrojs/starlight-tailwind`
3. Replace the contents of the `src/styles/global.css` file scaffolded by Astro for compatibility with Starlight:

This Tailwind theme config defines Starlight’s [cascade layers](#cascade-layers) order, imports Starlight’s Tailwind complementary CSS, and imports Tailwind’s theme and utility styles.
If your project requires additional Tailwind configuration, check out the [“Use multiple Tailwind configurations”](#use-multiple-tailwind-configurations) section.

*src/styles/global.css*

```css
@layer base, starlight, theme, components, utilities;
@import '@astrojs/starlight-tailwind';@import 'tailwindcss/theme.css' layer(theme);@import 'tailwindcss/utilities.css' layer(utilities);
```
4. Update the Starlight config to add the Tailwind CSS file as the first item in the `customCss` array:

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';import tailwindcss from '@tailwindcss/vite';
export default defineConfig({  integrations: [    starlight({      title: 'Docs with Tailwind',      customCss: [        // Path to your Tailwind base styles:        './src/styles/global.css',      ],    }),  ],  vite: { plugins: [tailwindcss()] },});
```

### Styling Starlight with Tailwind <a id="styling-starlight-with-tailwind"></a>

When [creating a new Starlight project with Tailwind](#create-a-new-project-with-tailwind), or when [adding Tailwind to an existing Starlight project](#add-tailwind-to-an-existing-project), Starlight will use values from your [Tailwind theme config](https://tailwindcss.com/docs/theme) located in the `src/styles/global.css` file to style its UI.
If set, the following CSS custom properties will override Starlight’s default styles:
- `--color-accent-*` — used for links and current item highlighting
- `--color-gray-*` — used for background colors and borders
- `--font-sans` — used for UI and content text
- `--font-mono` — used for code examples

*src/styles/global.css*

```css
@layer base, starlight, theme, components, utilities;
@import '@astrojs/starlight-tailwind';@import 'tailwindcss/theme.css' layer(theme);@import 'tailwindcss/utilities.css' layer(utilities);
@theme {  /* Your preferred text font. Starlight uses a system font stack by default. */  --font-sans: 'Atkinson Hyperlegible';  /* Your preferred code font. Starlight uses system monospace fonts by default. */  --font-mono: 'IBM Plex Mono';  /* Your preferred accent color. Indigo is closest to Starlight’s defaults. */  --color-accent-50: var(--color-indigo-50);  --color-accent-100: var(--color-indigo-100);  --color-accent-200: var(--color-indigo-200);  --color-accent-300: var(--color-indigo-300);  --color-accent-400: var(--color-indigo-400);  --color-accent-500: var(--color-indigo-500);  --color-accent-600: var(--color-indigo-600);  --color-accent-700: var(--color-indigo-700);  --color-accent-800: var(--color-indigo-800);  --color-accent-900: var(--color-indigo-900);  --color-accent-950: var(--color-indigo-950);  /* Your preferred gray scale. Zinc is closest to Starlight’s defaults. */  --color-gray-50: var(--color-zinc-50);  --color-gray-100: var(--color-zinc-100);  --color-gray-200: var(--color-zinc-200);  --color-gray-300: var(--color-zinc-300);  --color-gray-400: var(--color-zinc-400);  --color-gray-500: var(--color-zinc-500);  --color-gray-600: var(--color-zinc-600);  --color-gray-700: var(--color-zinc-700);  --color-gray-800: var(--color-zinc-800);  --color-gray-900: var(--color-zinc-900);  --color-gray-950: var(--color-zinc-950);}
```

### Use multiple Tailwind configurations <a id="use-multiple-tailwind-configurations"></a>

Multiple Tailwind configurations can be used to apply different styles to different parts of your site, e.g. when [using Starlight at a subpath](/manual-setup/#use-starlight-at-a-subpath) or when adding [custom pages](/guides/pages/#custom-pages) to your site.
For example, you may want to use Tailwind’s Preflight reset styles in your custom pages, while still applying Starlight’s compatibility layer to Starlight pages.
The following Tailwind CSS configuration sets up Tailwind without any plugins or extra configuration and can be used as a starting point for non-Starlight pages:
*src/styles/custom-pages-tailwind.css*

```css
/* Load Tailwind without any of Starlight's complementary CSS. */@import 'tailwindcss';
```

1. For Starlight pages, apply your preferred Tailwind CSS configuration by following [“Add Tailwind to an existing project”](#add-tailwind-to-an-existing-project).
2. For other pages, apply your preferred Tailwind CSS configuration by importing it in those pages. This is often done in a layout component so that Tailwind styles can be used on all pages sharing that layout.

*src/layouts/CustomPageLayout.astro*

```text
---import '../styles/custom-pages-tailwind.css';---
```

To learn more about Tailwind theme configurations, check out the [Tailwind CSS documentation](https://tailwindcss.com/docs/theme).
## Theming <a id="theming"></a>

Starlight’s color theme can be controlled by overriding its default custom properties.
These variables are used throughout the UI with a range of gray shades used for text and background colors and an accent color used for links and to highlight current items in navigation.
### Color theme editor <a id="color-theme-editor"></a>

Use the sliders below to modify Starlight’s accent and gray color palettes.
The dark and light preview areas will show the resulting colors, and the whole page will also update to preview your changes.
Use the Contrast Level option to specify which of the Web Content Accessibility Guideline [colour contrast standards](https://developer.mozilla.org/en-US/docs/Web/Accessibility/Understanding_WCAG/Perceivable/Color_contrast) to meet.
When you’re happy with your changes, copy the CSS or Tailwind code below and use it in your project.
Presets
<!-- tab: CSS -->
<!-- tab: Tailwind -->