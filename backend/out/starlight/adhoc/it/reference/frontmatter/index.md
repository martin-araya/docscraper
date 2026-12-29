---
title: Frontmatter Reference | Starlight
source_url: https://starlight.astro.build/it/reference/frontmatter
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:26.492470Z'
content_hash: 5bddfa21e9dbd6a21b15cd20379572aa0caf8f609f3bbb5e4cb6d7c3fbd5508e
breadcrumbs: []
parent: null
order: 304
license: null
---

# Frontmatter Reference <a id="_top"></a>

Questi contenuti non sono ancora disponibili nella tua lingua.
You can customize individual Markdown and MDX pages in Starlight by setting values in their frontmatter. For example, a regular page might set `title` and `description` fields:
*src/content/docs/example.md*

```md
---title: About this projectdescription: Learn more about the project I’m working on.---
Welcome to the about page!
```

## Frontmatter fields <a id="frontmatter-fields"></a>

### `title` (required) <a id="title-required"></a>

**type:** `string`
You must provide a title for every page. This will be displayed at the top of the page, in browser tabs, and in page metadata.
### `description` <a id="description"></a>

**type:** `string`
The page description is used for page metadata and will be picked up by search engines and in social media previews.
### `slug` <a id="slug"></a>

**type**: `string`
Override the slug of the page. See [“Defining custom IDs”](https://docs.astro.build/en/guides/content-collections/#defining-custom-ids) in the Astro docs for more details.
### `editUrl` <a id="editurl"></a>

**type:** `string | boolean`
Overrides the . Set to `false` to disable the “Edit page” link for a specific page or provide an alternative URL where the content of this page is editable.
### `head` <a id="head"></a>

**type:** [`HeadConfig[]`](/reference/configuration/#headconfig)
You can add additional tags to your page’s `<head>` using the `head` frontmatter field. This means you can add custom styles, metadata or other tags to a single page. Similar to the [global `head` option](/reference/configuration/#head).
*src/content/docs/example.md*

```md
---title: About ushead:  # Use a custom <title> tag  - tag: title    content: Custom about title---
```

### `tableOfContents` <a id="tableofcontents"></a>

**type:** `false | { minHeadingLevel?: number; maxHeadingLevel?: number; }`
Overrides the [global `tableOfContents` config](/reference/configuration/#tableofcontents).
Customize the heading levels to be included or set to `false` to hide the table of contents on this page.
*src/content/docs/example.md*

```md
---title: Page with only H2s in the table of contentstableOfContents:  minHeadingLevel: 2  maxHeadingLevel: 2---
```

*src/content/docs/example.md*

```md
---title: Page with no table of contentstableOfContents: false---
```

### `template` <a id="template"></a>

**type:** `'doc' | 'splash'`  

**default:** `'doc'`
Set the layout template for this page.
Pages use the `'doc'` layout by default.
Set to `'splash'` to use a wider layout without any sidebars designed for landing pages.
### `hero` <a id="hero"></a>

**type:** [`HeroConfig`](#heroconfig)
Add a hero component to the top of this page. Works well with `template: splash`.
For example, this config shows some common options, including loading an image from your repository.
*src/content/docs/example.md*

```md
---title: My Home Pagetemplate: splashhero:  title: 'My Project: Stellar Stuff Sooner'  tagline: Take your stuff to the moon and back in the blink of an eye.  image:    alt: A glittering, brightly colored logo    file: ~/assets/logo.png  actions:    - text: Tell me more      link: /getting-started/      icon: right-arrow    - text: View on GitHub      link: https://github.com/astronaut/my-project      icon: external      variant: minimal      attrs:        rel: me---
```

You can display different versions of the hero image in light and dark modes.
*src/content/docs/example.md*

```md
---hero:  image:    alt: A glittering, brightly colored logo    dark: ~/assets/logo-dark.png    light: ~/assets/logo-light.png---
```

#### `HeroConfig` <a id="heroconfig"></a>

```ts
interface HeroConfig {  title?: string;  tagline?: string;  image?:    | {        // Relative path to an image in your repository.        file: string;        // Alt text to make the image accessible to assistive technology        alt?: string;      }    | {        // Relative path to an image in your repository to be used for dark mode.        dark: string;        // Relative path to an image in your repository to be used for light mode.        light: string;        // Alt text to make the image accessible to assistive technology        alt?: string;      }    | {        // Raw HTML to use in the image slot.        // Could be a custom `<img>` tag or inline `<svg>`.        html: string;      };  actions?: Array<{    text: string;    link: string;    variant?: 'primary' | 'secondary' | 'minimal';    icon?: string;    attrs?: Record<string, string | number | boolean>;  }>;}
```

### `banner` <a id="banner"></a>

**type:** `{ content: string }`
Displays an announcement banner at the top of this page.
The `content` value can include HTML for links or other content.
For example, this page displays a banner including a link to `example.com`.
*src/content/docs/example.md*

```md
---title: Page with a bannerbanner:  content: |    We just launched something cool!    <a href="https://example.com">Check it out</a>---
```

### `lastUpdated` <a id="lastupdated"></a>

**type:** `Date | boolean`
Overrides the [global `lastUpdated` option](/reference/configuration/#lastupdated). If a date is specified, it must be a valid [YAML timestamp](https://yaml.org/type/timestamp.html) and will override the date stored in Git history for this page.
*src/content/docs/example.md*

```md
---title: Page with a custom last update datelastUpdated: 2022-08-09---
```

### `prev` <a id="prev"></a>

**type:** `boolean | string | { link?: string; label?: string }`
Overrides the [global `pagination` option](/reference/configuration/#pagination). If a string is specified, the generated link text will be replaced and if an object is specified, both the link and the text will be overridden.
*src/content/docs/example.md*

```md
---# Hide the previous page linkprev: false---
```

*src/content/docs/example.md*

```md
---# Override the previous page link textprev: Continue the tutorial---
```

*src/content/docs/example.md*

```md
---# Override both the previous page link and textprev:  link: /unrelated-page/  label: Check out this other page---
```

### `next` <a id="next"></a>

**type:** `boolean | string | { link?: string; label?: string }`
Same as [`prev`](#prev) but for the next page link.
*src/content/docs/example.md*

```md
---# Hide the next page linknext: false---
```

### `pagefind` <a id="pagefind"></a>

**type:** `boolean`  

**default:** `true`
Set whether this page should be included in the [Pagefind](https://pagefind.app/) search index. Set to `false` to exclude a page from search results:
*src/content/docs/example.md*

```md
---# Hide this page from the search indexpagefind: false---
```

### `draft` <a id="draft"></a>

**type:** `boolean`  

**default:** `false`
Set whether this page should be considered a draft and not be included in [production builds](https://docs.astro.build/en/reference/cli-reference/#astro-build). Set to `true` to mark a page as a draft and make it only visible during development.
*src/content/docs/example.md*

```md
---# Exclude this page from production buildsdraft: true---
```

Because draft pages are not included in build output, you cannot add draft pages directly to your site sidebar config using [slugs](/guides/sidebar/#internal-links).
Draft pages in directories used for [autogenerated sidebar links](/guides/sidebar/#autogenerated-links) are automatically excluded in production builds.
### `sidebar` <a id="sidebar"></a>

**type:** [`SidebarConfig`](#sidebarconfig)
Control how this page is displayed in the [sidebar](/reference/configuration/#sidebar), when using an autogenerated link group.
#### `SidebarConfig` <a id="sidebarconfig"></a>

```ts
interface SidebarConfig {  label?: string;  order?: number;  hidden?: boolean;  badge?: string | BadgeConfig;  attrs?: Record<string, string | number | boolean | undefined>;}
```

#### `label` <a id="label"></a>

**type:** `string`  

**default:** the page [`title`](#title-required)
Set the label for this page in the sidebar when displayed in an autogenerated group of links.
*src/content/docs/example.md*

```md
---title: About this projectsidebar:  label: About---
```

#### `order` <a id="order"></a>

**type:** `number`
Control the order of this page when sorting an autogenerated group of links.
Lower numbers are displayed higher up in the link group.
*src/content/docs/example.md*

```md
---title: Page to display firstsidebar:  order: 1---
```

#### `hidden` <a id="hidden"></a>

**type:** `boolean`  

**default:** `false`
Prevents this page from being included in an autogenerated sidebar group.
*src/content/docs/example.md*

```md
---title: Page to hide from autogenerated sidebarsidebar:  hidden: true---
```

#### `badge` <a id="badge"></a>

**type:** `string | BadgeConfig`
Add a badge to the page in the sidebar when displayed in an autogenerated group of links.
When using a string, the badge will be displayed with a default accent color.
Optionally, pass a [`BadgeConfig` object](/reference/configuration/#badgeconfig) with `text`, `variant`, and `class` fields to customize the badge.
*src/content/docs/example.md*

```md
---title: Page with a badgesidebar:  # Uses the default variant matching your site’s accent color  badge: New---
```

*src/content/docs/example.md*

```md
---title: Page with a badgesidebar:  badge:    text: Experimental    variant: caution---
```

#### `attrs` <a id="attrs"></a>

**type:** `Record<string, string | number | boolean | undefined>`
HTML attributes to add to the page link in the sidebar when displayed in an autogenerated group of links.
If [`autogenerate.attrs`](/guides/sidebar/#custom-html-attributes-for-autogenerated-links) is set on the autogenerated group this page belongs to, frontmatter attributes will be merged with the group attributes.
*src/content/docs/example.md*

```md
---title: Page opening in a new tabsidebar:  # Opens the page in a new tab  attrs:    target: _blank---
```

## Customize frontmatter schema <a id="customize-frontmatter-schema"></a>

The frontmatter schema for Starlight’s `docs` content collection is configured in `src/content.config.ts` using the `docsSchema()` helper:
*src/content.config.ts*

```ts
import { defineCollection } from 'astro:content';import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';import { docsSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),};
```

Learn more about content collection schemas in [“Defining a collection schema”](https://docs.astro.build/en/guides/content-collections/#defining-the-collection-schema) in the Astro docs.
`docsSchema()` takes the following options:
### `extend` <a id="extend"></a>

**type:** Zod schema or function that returns a Zod schema  

**default:** `z.object({})`
Extend Starlight’s schema with additional fields by setting `extend` in the `docsSchema()` options.
The value should be a [Zod schema](https://docs.astro.build/en/guides/content-collections/#defining-datatypes-with-zod).
In the following example, we provide a stricter type for `description` to make it required and add a new optional `category` field:
*src/content.config.ts*

```ts
import { defineCollection } from 'astro:content';import { z } from 'astro/zod';import { docsLoader } from '@astrojs/starlight/loaders';import { docsSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({    loader: docsLoader(),    schema: docsSchema({      extend: z.object({        // Make a built-in field required instead of optional.        description: z.string(),        // Add a new field to the schema.        category: z.enum(['tutorial', 'guide', 'reference']).optional(),      }),    }),  }),};
```

To take advantage of the [Astro `image()` helper](https://docs.astro.build/en/guides/images/#images-in-content-collections), use a function that returns your schema extension:
*src/content.config.ts*

```ts
import { defineCollection } from 'astro:content';import { z } from 'astro/zod';import { docsLoader } from '@astrojs/starlight/loaders';import { docsSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({    loader: docsLoader(),    schema: docsSchema({      extend: ({ image }) => {        return z.object({          // Add a field that must resolve to a local image.          cover: image(),        });      },    }),  }),};
```