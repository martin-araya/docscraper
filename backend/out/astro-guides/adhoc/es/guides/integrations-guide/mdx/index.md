---
title: '@astrojs/mdx | Docs'
source_url: https://docs.astro.build/es/guides/integrations-guide/mdx
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:39.528281Z'
content_hash: bce321dde2bbf47e563a30707c9ac8f87f28d20a00cde932e645580a4c0d282b
breadcrumbs: []
parent: null
order: 115
license: null
source_type: file
extracted_at: '2026-11-30T21:39:39.528281+00:00'
---

# @astrojs/
					mdx <a id="_top"></a>
v8.1.6
[
					 GitHub
				](https://github.com/withastro/astro/tree/main/packages/integrations/mdx/)
[
					
						
					
					npm
				](https://www.npmjs.com/package/@astrojs/mdx)
[
					 Historial de cambios
				](https://github.com/withastro/astro/tree/main/packages/integrations/mdx/CHANGELOG.md)


	
	Esta página aún no está disponible en tu idioma.
This **[Astro integration](/en/guides/integrations/)** enables the usage of [MDX](https://mdxjs.com/) components and allows you to create pages as `.mdx` files.
## Why MDX? <a id="why-mdx"></a>
[Section titled “Why MDX?”](#why-mdx)

MDX allows you to use variables, JSX expressions and components within Markdown content in Astro. If you have existing content authored in MDX, this integration allows you to bring those files to your Astro project.
## Installation <a id="installation"></a>
[Section titled “Installation”](#installation)

Astro includes an `` astro add `` command to automate the setup of official integrations. If you prefer, you can [install integrations manually](#manual-install) instead.
Run one of the following commands in a new terminal window.
- 
							[
								
								npm
							](#tab-panel-0-0)
						
- 
							[
								
								pnpm
							](#tab-panel-0-1)
						
- 
							[
								
								Yarn
							](#tab-panel-0-2)
						

*Terminal window*

```sh
npx astro add mdx
```

*Terminal window*

```sh
pnpm astro add mdx
```

*Terminal window*

```sh
yarn astro add mdx
```

If you run into any issues, [feel free to report them to us on GitHub](https://github.com/withastro/astro/issues) and try the manual installation steps below.
### Manual Install <a id="manual-install"></a>
[Section titled “Manual Install”](#manual-install)

First, install the `@astrojs/mdx` package:
- 
							[
								
								npm
							](#tab-panel-1-0)
						
- 
							[
								
								pnpm
							](#tab-panel-1-1)
						
- 
							[
								
								Yarn
							](#tab-panel-1-2)
						

*Terminal window*

```sh
npm install @astrojs/mdx
```

*Terminal window*

```sh
pnpm add @astrojs/mdx
```

*Terminal window*

```sh
yarn add @astrojs/mdx
```

Then, apply the integration to your `astro.config.*` file using the `integrations` property:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import mdx from '@astrojs/mdx';
export default defineConfig({  // ...  integrations: [mdx()],});
```

### Editor Integration <a id="editor-integration"></a>

For editor support in [VS Code](https://code.visualstudio.com/), install the [official MDX extension](https://marketplace.visualstudio.com/items?itemName=unifiedjs.vscode-mdx).
For other editors, use the [MDX language server](https://github.com/mdx-js/mdx-analyzer/tree/main/packages/language-server).
## Usage <a id="usage"></a>
[Section titled “Usage”](#usage)

Visit the [MDX docs](https://mdxjs.com/docs/what-is-mdx/) to learn about using standard MDX features.
## MDX in Astro <a id="mdx-in-astro"></a>
[Section titled “MDX in Astro”](#mdx-in-astro)

Adding the MDX integration enhances your Markdown authoring with JSX variables, expressions and components.
It also adds extra features to standard MDX, including support for Markdown-style frontmatter in MDX. This allows you to use most of [Astro’s built-in Markdown features](/en/guides/markdown-content/).
`.mdx` files must be written in [MDX syntax](https://mdxjs.com/docs/what-is-mdx/#mdx-syntax) rather than Astro’s HTML-like syntax.
### Using local MDX with content collections <a id="using-local-mdx-with-content-collections"></a>
[Section titled “Using local MDX with content collections”](#using-local-mdx-with-content-collections)

To include your local MDX files in a content collection, make sure that your [collection loader](/en/guides/content-collections/#build-time-collection-loaders) is configured to load content from `.mdx` files:
*src/content.config.ts*

```js
import { defineCollection } from 'astro:content';import { glob } from 'astro/loaders';import { z } from 'astro/zod';
const blog = defineCollection({  loader: glob({ pattern: "**/*.{md,mdx}", base: "./src/blog" }),  schema: z.object({    title: z.string(),    description: z.string(),    pubDate: z.coerce.date(),  })});
export const collections = { blog };
```

### Using Exported Variables in MDX <a id="using-exported-variables-in-mdx"></a>
[Section titled “Using Exported Variables in MDX”](#using-exported-variables-in-mdx)

MDX supports using `export` statements to add variables to your MDX content or to export data to a component that imports it.
For example, you can export a `title` field from an MDX page or component to use as a heading with `` {JSX expressions} ``:
*/src/blog/posts/post-1.mdx*

```text
export const title = 'My first MDX post'
# {title}
```

Or you can use that exported `title` in your page using `import` and `import.meta.glob()` statements:
*src/pages/index.astro*

```text
---const matches = import.meta.glob("./posts/*.mdx", { eager: true });const posts = Object.values(matches);---
{posts.map((post: any) => <p>{post.title}</p>)}
```

#### Exported Properties <a id="exported-properties"></a>
[Section titled “Exported Properties”](#exported-properties)

The following properties are available to a `.astro` component when using an `import` statement or `import.meta.glob()`:
- **`file`** - The absolute file path (e.g. `/home/user/projects/.../file.mdx`).
- **`url`** - The URL of the page (e.g. `/en/guides/markdown-content`).
- **`frontmatter`** - Contains any data specified in the file’s YAML/TOML frontmatter.
- **`getHeadings()`** - An async function that returns an array of all headings (`<h1>` to `<h6>`) in the file with the type: `` { depth: number; slug: string; text: string }[] ``. Each heading’s `slug` corresponds to the generated ID for a given heading and can be used for anchor links. Headings from imported files are not included.
- **`` <Content /> ``** - A component that returns the full, rendered contents of the file.
- **(any `export` value)** - MDX files can also export data with an `export` statement.

### Using Frontmatter Variables in MDX <a id="using-frontmatter-variables-in-mdx"></a>
[Section titled “Using Frontmatter Variables in MDX”](#using-frontmatter-variables-in-mdx)

The Astro MDX integration includes support for using frontmatter in MDX by default. Add frontmatter properties just as you would in Markdown files, and these variables are available to use in the template, and as named properties when importing the file somewhere else.
*/src/blog/posts/post-1.mdx*

```text
---title: 'My first MDX post'author: 'Houston'---
# {frontmatter.title}
Written by: {frontmatter.author}
```

### Using Components in MDX <a id="using-components-in-mdx"></a>
[Section titled “Using Components in MDX”](#using-components-in-mdx)

After installing the MDX integration, you can import and use both [Astro components](/en/basics/astro-components/) and [UI framework components](/en/guides/framework-components/#using-framework-components) in MDX (`.mdx`) files just as you would use them in any other Astro component.
Don’t forget to include a `client:directive` on your UI framework components, if necessary!
See more examples of using import and export statements in the [MDX docs](https://mdxjs.com/docs/what-is-mdx/#esm).
*src/blog/post-1.mdx*

```text
---title: My first post---import ReactCounter from '../components/ReactCounter.jsx';
I just started my new Astro blog!
Here is my counter component, working in MDX:<ReactCounter client:load />
```

#### Assigning Custom Components to HTML elements <a id="assigning-custom-components-to-html-elements"></a>
[Section titled “Assigning Custom Components to HTML elements”](#assigning-custom-components-to-html-elements)

With MDX, you can map Markdown syntax to custom components instead of their standard HTML elements. This allows you to write in standard Markdown syntax, but apply special component styling to selected elements.
For example, you can create a `Blockquote.astro` component to provide custom styling for `<blockquote>` content:
*src/components/Blockquote.astro*

```text
---const props = Astro.props;---<blockquote {...props} class="bg-blue-50 p-4">  <span class="text-4xl text-blue-600 mb-2">“</span>  <slot /> <!-- Be sure to add a `<slot/>` for child content! --></blockquote>
```

Import your custom component into your `.mdx` file, then export a `components` object that maps the standard HTML element to your custom component:
*src/blog/posts/post-1.mdx*

```text
import Blockquote from '../components/Blockquote.astro';export const components = {blockquote: Blockquote}
> This quote will be a custom Blockquote
```

Visit the [MDX website](https://mdxjs.com/table-of-components/) for a full list of HTML elements that can be overwritten as custom components.
#### Passing `components` to MDX content <a id="passing-components-to-mdx-content"></a>
[Section titled “Passing components to MDX content”](#passing-components-to-mdx-content)

When rendering imported MDX content with the `` <Content /> `` component, including rendering MDX entries using content collections, custom components can be passed via the `components` prop. These components must first be imported to make them available to the `` <Content /> `` component.
The `components` object maps HTML element names (`h1`, `h2`, `blockquote`, etc.) to your custom components. You can also include [all components exported from the MDX file itself](#assigning-custom-components-to-html-elements) using the spread operator (`...`), which must also be imported from your MDX file as `components`.
If you are importing MDX directly from a single file for use in an Astro component, import both the `Content` component and any exported components from your MDX file.
*src/pages/page.astro*

```text
---import { Content, components } from '../content.mdx';import Heading from '../Heading.astro';---<!-- Creates a custom <h1> for the # syntax, _and_ applies any custom components defined in `content.mdx` --><Content components={{...components, h1: Heading }} />
```

If your MDX file is a content collections entry, then use the `render()` function from `astro:content` to access the `` <Content /> `` component.
The following example passes a custom heading to the `` <Content /> `` component via the `components` prop to be used in place of all `<h1>` HTML elements:
*src/pages/blog/post-1.astro*

```text
---import { getEntry, render } from "astro:content";import CustomHeading from "../../components/CustomHeading.astro";const entry = await getEntry("blog", "post-1");if (!entry) {  throw new Error("Entry not found");}const { Content } = await render(entry);---
<Content components={{ h1: CustomHeading }} />
```

## Configuration <a id="configuration"></a>
[Section titled “Configuration”](#configuration)

Once the MDX integration is installed, no configuration is necessary to use `.mdx` files in your Astro project.
You can configure how your MDX is rendered with the following options:
- [Options inherited from Markdown config](#options-inherited-from-markdown-config)
- [`processor`](#processor)
- [`extendMarkdownConfig`](#extendmarkdownconfig)
- [`recmaPlugins`](#recmaplugins)
- [`optimize`](#optimize)

### Options inherited from Markdown config <a id="options-inherited-from-markdown-config"></a>
[Section titled “Options inherited from Markdown config”](#options-inherited-from-markdown-config)

By default, all [`markdown` configuration options](/en/reference/configuration-reference/#markdown-options) are inherited by the MDX integration. Options passed to the MDX integration will override the inherited `markdown` configuration. To ignore inherited `markdown` options entirely, use the [`extendMarkdownConfig`](#extendmarkdownconfig) option.
The following example configures the MDX integration to use a different [syntax highlighting](/en/guides/syntax-highlighting/) theme, add a [plugin](/en/guides/markdown-content/#markdown-processor-plugins), and disable [GitHub-flavored Markdown](/en/guides/markdown-content/#github-flavored-markdown):
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import { satteri } from '@astrojs/markdown-satteri';import mdx from '@astrojs/mdx';import { myMdastPlugin } from './my-satteri-plugin.mjs';
export default defineConfig({  // ...  markdown: {    shikiConfig: { theme: 'rose-pine' },  },  integrations: [    mdx({      // Use a different syntax highlighting theme.      shikiConfig: { theme: 'dracula' },      // Add a plugin and disable GitHub-flavored Markdown.      processor: satteri({        mdastPlugins: [myMdastPlugin()],        features: { gfm: false },      }),    }),  ],});
```
See the [Markdown Options reference](/en/reference/configuration-reference/#markdown-options) for a complete list of options.

### `processor` <a id="processor"></a>
[Section titled “processor”](#processor)

**Type:** [`MarkdownProcessor`](/en/reference/markdown-processors/unified/#markdownprocessor)  

**Default:** inherited from [`markdown.processor`](/en/reference/configuration-reference/#markdownprocessor)

	**Agregado en:**
	`@astrojs/mdx@6.0.0`
	
	

By default, `.mdx` files render through the same [Markdown processor](/en/guides/markdown-content/#markdown-processors) as your `.md` files. You can configure a different processor for MDX or use the same processor with different options.
For example, to keep the default [Sätteri](https://satteri.bruits.org/) processor for `.md` files while rendering `.mdx` files with remark and rehype using [`@astrojs/markdown-remark`](/en/reference/markdown-processors/unified/):
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import { unified } from '@astrojs/markdown-remark';import mdx from '@astrojs/mdx';
export default defineConfig({  integrations: [    mdx({ processor: unified() }),  ],});
```

#### Using recma plugins <a id="using-recma-plugins"></a>
[Section titled “Using recma plugins”](#using-recma-plugins)


	**Agregado en:**
	`@astrojs/mdx@8.0.0`
Recma plugins directly modify the output [ESTree](https://github.com/estree/estree) when using the [unified processor](/en/reference/markdown-processors/unified/#unified). This is useful for modifying or injecting JavaScript variables in your MDX files, and has no effect on `.md` files.
By default, MDX [extends your Markdown configuration](#extendmarkdownconfig). This means you can pass them directly to [`unified()` when setting up `markdown.processor`](/en/guides/markdown-content/#setting-up-a-markdown-processor). If you do not wish to extend the Markdown configuration, you can also configure them independently for MDX:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import mdx from '@astrojs/mdx';import { unified } from '@astrojs/markdown-remark';import myRecmaPlugin from './my-recma-plugin.mjs';
export default defineConfig({  integrations: [    mdx({ processor: unified({ recmaPlugins: [myRecmaPlugin] }) }),  ],});
```

We suggest [using AST Explorer](https://astexplorer.net/) to play with estree outputs, and trying [`estree-util-visit`](https://unifiedjs.com/explore/package/estree-util-visit/) for searching across JavaScript nodes.
### `extendMarkdownConfig` <a id="extendmarkdownconfig"></a>
[Section titled “extendMarkdownConfig”](#extendmarkdownconfig)

**Type:** `boolean`  

**Default:** `true`

	**Agregado en:**
	`@astrojs/mdx@0.15.0`
	
	

MDX will extend [your project’s existing Markdown configuration](/en/reference/configuration-reference/#markdown-options) by default. To override individual options, you can specify their equivalent in your MDX configuration.
For example, say you need a different syntax highlighter and a different set of plugins for `.mdx` files. You can apply these options like so, with `extendMarkdownConfig` enabled by default:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import { satteri } from "@astrojs/markdown-satteri";import mdx from "@astrojs/mdx";import mdastPlugin1 from "./src/mdast-plugin-1";import mdastPlugin2 from "./src/mdast-plugin-2";
export default defineConfig({  // ...  markdown: {    syntaxHighlight: "prism",    processor: satteri({ mdastPlugins: [mdastPlugin1] }),  },  integrations: [    mdx({      // Markdown `syntaxHighlight` overridden,      // `.mdx` files use Shiki instead.      syntaxHighlight: "shiki",
      // `markdown.processor` gets overridden for `.mdx` files by this option      processor: satteri({ mdastPlugins: [mdastPlugin2] }),    }),  ],});
```

You may also need to disable `markdown` config extension in MDX. For this, set `extendMarkdownConfig` to `false`:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import { satteri } from "@astrojs/markdown-satteri";import mdx from "@astrojs/mdx";import mdastPlugin from "./src/mdast-plugin";
export default defineConfig({  // ...  markdown: {    processor: satteri({ mdastPlugins: [mdastPlugin] }),  },  integrations: [    mdx({      // Markdown config now ignored      extendMarkdownConfig: false,      // Default `satteri()` processor used    }),  ],});
```

### `recmaPlugins` <a id="recmaplugins"></a>
[Section titled “recmaPlugins”](#recmaplugins)

**Type:** `PluggableList`  

**Default:** `[]`

	**Agregado en:**
	`@astrojs/mdx@0.11.5`
	
	

See the reference for the [`recmaPlugins` option of `unified()`](/en/reference/markdown-processors/unified/#optionsrecmaplugins) for more information. You can also [use them directly in your MDX configuration](#using-recma-plugins).
### `optimize` <a id="optimize"></a>
[Section titled “optimize”](#optimize)

**Type:** `` boolean | { ignoreElementNames?: string[] } ``  

**Default:** `false`

	**Agregado en:**
	`@astrojs/mdx@0.19.5`
	
	

This is an optional configuration setting to optimize the MDX output for faster builds and rendering via an internal rehype plugin. This may be useful if you have many MDX files and notice slow builds. However, this option may generate some unescaped HTML, so make sure your site’s interactive parts still work correctly after enabling it.
This is disabled by default. To enable MDX optimization, add the following to your MDX integration configuration:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import mdx from '@astrojs/mdx';
export default defineConfig({  // ...  integrations: [    mdx({      optimize: true,    }),  ],});
```

#### `ignoreElementNames` <a id="ignoreelementnames"></a>
[Section titled “ignoreElementNames”](#ignoreelementnames)

**Type:** `string[]`

	**Agregado en:**
	`@astrojs/mdx@3.0.0`
	
	

Previously known as `customComponentNames`.
An optional property of `optimize` to prevent the MDX optimizer from handling certain element names, like [custom components passed to imported MDX content via the components prop](#passing-components-to-mdx-content).
You will need to exclude these components from optimization as the optimizer eagerly converts content into a static string, which will break custom components that needs to be dynamically rendered.
For example, the intended MDX output of the following is `<Heading>...</Heading>` in place of every `"<h1>...</h1>"`:
*src/pages/any-page.astro*

```text
---import { Content, components } from "../content.mdx";import Heading from "../components/Heading.astro";---
<Content components={{ ...components, h1: Heading }} />
```

To configure optimization for this using the `ignoreElementNames` property, specify an array of HTML element names that should be treated as custom components:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import mdx from '@astrojs/mdx';
export default defineConfig({  // ...  integrations: [    mdx({      optimize: {        // Prevent the optimizer from handling `h1` elements        ignoreElementNames: ['h1'],      },    }),  ],});
```

Note that if your MDX file [configures custom components using `` export const components = { ... } ``](/en/guides/integrations-guide/mdx/#assigning-custom-components-to-html-elements), then you do not need to manually configure this option. The optimizer will automatically detect them.
## Examples <a id="examples"></a>
[Section titled “Examples”](#examples)

- The [Astro MDX starter template](https://github.com/withastro/astro/tree/latest/examples/with-mdx) shows how to use MDX files in your Astro project.

## Más integraciones

### Frameworks UI

- 
- 
	
			![](/logos/alpine-js.svg)

### [
				@astrojs/alpinejs
			](/es/guides/integrations-guide/alpinejs/)
- 
- 
		
	
			![](/logos/preact.svg)

### [
				@astrojs/preact
			](/es/guides/integrations-guide/preact/)
- 
- 
		
	
			![](/logos/react.svg)

### [
				@astrojs/react
			](/es/guides/integrations-guide/react/)
- 
- 
		
	
			![](/logos/solid.svg)

### [
				@astrojs/solid⁠-⁠js
			](/es/guides/integrations-guide/solid-js/)
- 
- 
		
	
			![](/logos/svelte.svg)

### [
				@astrojs/svelte
			](/es/guides/integrations-guide/svelte/)
- 
- 
		
	
			![](/logos/vue.svg)

### [
				@astrojs/vue
			](/es/guides/integrations-guide/vue/)

### Adaptadores SSR

- 
- 
	
			![](/logos/cloudflare-pages.svg)

### [
				@astrojs/cloudflare
			](/es/guides/integrations-guide/cloudflare/)
- 
- 
		
	
			![](/logos/netlify.svg)

### [
				@astrojs/netlify
			](/es/guides/integrations-guide/netlify/)
- 
- 
		
	
			![](/logos/node.svg)

### [
				@astrojs/node
			](/es/guides/integrations-guide/node/)
- 
- 
		
	
			![](/logos/vercel.svg)

### [
				@astrojs/vercel
			](/es/guides/integrations-guide/vercel/)

### Otras integraciones

- 
- 
	
			![](/logos/markdoc.svg)

### [
				@astrojs/markdoc
			](/es/guides/integrations-guide/markdoc/)
- 
- 
		
	
			![](/logos/mdx.svg)

### [
				@astrojs/mdx
			](/es/guides/integrations-guide/mdx/)
- 
- 
		
	
			![](/logos/partytown.svg)

### [
				@astrojs/partytown
			](/es/guides/integrations-guide/partytown/)
- 
- 
		
	
			![](/logos/sitemap.svg)

### [
				@astrojs/sitemap
			](/es/guides/integrations-guide/sitemap/)
Learn
[
		
		Contribuir
	](/es/contribute/)
[
		
			
		
		Comunidad
	](https://astro.build/chat)
[
		
		Patrocinador
	](https://opencollective.com/astrodotbuild)