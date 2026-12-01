---
title: Sätteri API Reference | Docs
source_url: https://docs.astro.build/es/reference/markdown-processors/satteri
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:01.975607Z'
content_hash: 8ee232c1228ce6fc1f0279d812647af142de7b8059484e91808193a525b0fdc3
breadcrumbs: []
parent: null
order: 174
license: null
source_type: file
extracted_at: '2026-11-30T21:40:01.975607+00:00'
---

# Sätteri API Reference <a id="_top"></a>


	
	Esta página aún no está disponible en tu idioma.

	**Agregado en:**
	`astro@6.4.0`
[Sätteri](https://satteri.bruits.org/) is the default Markdown processor in Astro. The `@astrojs/markdown-satteri` package is optional and can be installed to enable Sätteri-specific features and plugins. It also provides a set of helpers and types helpful when building integrations or plugins.
For features and usage examples, see [Markdown processors](/en/guides/markdown-content/#markdown-processors) in the Markdown guide.
## Imports from `@astrojs/markdown-satteri` <a id="imports-from-astrojsmarkdown-satteri"></a>
[Section titled “Imports from @astrojs/markdown-satteri”](#imports-from-astrojsmarkdown-satteri)

The following helpers are imported from `@astrojs/markdown-satteri`:
```ts
import {  createSatteriMarkdownProcessor,  isSatteriProcessor,  satteri,  satteriHeadingIdsPlugin,} from "@astrojs/markdown-satteri";
```

### `createSatteriMarkdownProcessor()` <a id="createsatterimarkdownprocessor"></a>
[Section titled “createSatteriMarkdownProcessor()”](#createsatterimarkdownprocessor)

**Type:** `` (opts?: SatteriMarkdownProcessorOptions | undefined) => Promise<MarkdownRenderer> ``
Creates a standalone Sätteri-based Markdown renderer. This is useful when you need to render Markdown independently of a project’s [configured `markdown.processor`](/en/reference/configuration-reference/#markdownprocessor).
*src/utils/markdown.ts*

```ts
import { createSatteriMarkdownProcessor } from "@astrojs/markdown-satteri";
const processor = await createSatteriMarkdownProcessor();const { code, metadata } = await processor.render("# Hello world");
```

### `isSatteriProcessor()` <a id="issatteriprocessor"></a>
[Section titled “isSatteriProcessor()”](#issatteriprocessor)

**Type:** `` (p: { name: string; }) => boolean ``
Determines whether the given processor is Sätteri. This is useful when you need to check the type of a processor before applying Sätteri-specific logic.
The following example checks, within an integration, whether the configured Markdown processor is Sätteri:
*src/integrations/my-integration.ts*

```ts
import { isSatteriProcessor } from "@astrojs/markdown-satteri";import type { AstroIntegration } from "astro";
export default function myIntegration(): AstroIntegration {  return {    name: "my-integration",    hooks: {      "astro:config:done": ({ config }) => {        if (isSatteriProcessor(config.markdown.processor)) {          // Apply Sätteri-specific logic here        }      },    },  };}
```

### `satteri()` <a id="satteri"></a>
[Section titled “satteri()”](#satteri)

**Type:** `` (options?: SatteriProcessorOptions) => MarkdownProcessor ``
Creates a Sätteri-based Markdown processor to render `.md` and `.mdx` files. Pass it to [`markdown.processor`](/en/reference/configuration-reference/#markdownprocessor) to customize the Markdown rendering behavior.
Learn more about [setting up a Markdown processor](/en/guides/markdown-content/#setting-up-a-markdown-processor) and [using mdast and hast plugins](/en/guides/markdown-content/#markdown-processor-plugins) in the Markdown guide.
#### Options <a id="options"></a>
[Section titled “Options”](#options)

**Type:** `SatteriProcessorOptions`
You can customize the Sätteri processor behavior with the following options.
##### `options.mdastPlugins` <a id="optionsmdastplugins"></a>
[Section titled “options.mdastPlugins”](#optionsmdastplugins)

**Type:** `` MdastPluginList | undefined ``  

**Default:** `[]`
Pass [Sätteri mdast plugins](https://satteri.bruits.org/docs/plugins/#mdast-plugins) to customize how your Markdown is built.
The following example passes the [`satteri-emoji`](https://www.npmjs.com/package/satteri-emoji) plugin to the Sätteri processor:
*astro.config.mjs*

```js
import { satteri } from "@astrojs/markdown-satteri";import { satteriEmoji } from "satteri-emoji";
export default {  markdown: {    processor: satteri({      mdastPlugins: [satteriEmoji],    }),  },};
```

##### `options.hastPlugins` <a id="optionshastplugins"></a>
[Section titled “options.hastPlugins”](#optionshastplugins)

**Type:** `` HastPluginList | undefined ``  

**Default:** `[]`
Pass [Sätteri hast plugins](https://satteri.bruits.org/docs/plugins/#hast-plugins) to customize how your HTML is generated from the Markdown content.
The following example passes the [`satteri-custom-header-id`](https://www.npmjs.com/package/satteri-custom-header-id) plugin to the Sätteri processor:
*astro.config.mjs*

```js
import { satteri } from "@astrojs/markdown-satteri";import { satteriCustomHeaderId } from "satteri-custom-header-id";
export default {  markdown: {    processor: satteri({      hastPlugins: [satteriCustomHeaderId],    }),  },};
```

##### `options.features` <a id="optionsfeatures"></a>
[Section titled “options.features”](#optionsfeatures)

**Type:** [`SatteriFeatures`](https://satteri.bruits.org/docs/features/)  

**Default:** `{}`
Customize the [features available in Sätteri](https://satteri.bruits.org/docs/features/).
The following properties use a different default in Astro.
###### `options.features.smartPunctuation` <a id="optionsfeaturessmartpunctuation"></a>
[Section titled “options.features.smartPunctuation”](#optionsfeaturessmartpunctuation)

**Type:** `` boolean | object ``  

**Default:** `true`
Whether to use [smart punctuation](/en/guides/markdown-content/#smart-punctuation) to convert straight quotes to curly quotes, double hyphens to em dashes, and three dots to ellipses.
You can either disable it or provide a configuration object with the [properties supported by Sätteri](https://satteri.bruits.org/docs/features/#smart-punctuation) to customize its behavior.
The following example disables smart punctuation support:
*astro.config.mjs*

```js
import { defineConfig } from "astro/config";import { satteri } from "@astrojs/markdown-satteri";
export default defineConfig({  markdown: {    processor: satteri({      features: {        smartPunctuation: false,      },    }),  },});
```
Learn more about configuring [smart punctuation](/en/guides/markdown-content/#smart-punctuation) in the Markdown guide.

### `satteriHeadingIdsPlugin()` <a id="satteriheadingidsplugin"></a>
[Section titled “satteriHeadingIdsPlugin()”](#satteriheadingidsplugin)

**Type:** `HastPluginEntry`
Generates and collects heading IDs for all headings in the Markdown content. This makes them [available when importing or rendering Markdown content](/en/guides/markdown-content/#available-properties).
See [heading IDs and plugins](/en/guides/markdown-content/#heading-ids-and-plugins) in the Markdown guide for usage example.
## `@astrojs/markdown-satteri` types <a id="astrojsmarkdown-satteri-types"></a>
[Section titled “@astrojs/markdown-satteri types”](#astrojsmarkdown-satteri-types)

The following types are imported from `@astrojs/markdown-satteri`:
```ts
import type {  SatteriAstroData,  SatteriMarkdownProcessorOptions,} from "@astrojs/markdown-satteri";
```

### `SatteriAstroData` <a id="satteriastrodata"></a>
[Section titled “SatteriAstroData”](#satteriastrodata)

**Type:** `` { frontmatter: Record<string, any>; headings: MarkdownHeading[]; localImagePaths: Set<string>; remoteImagePaths: Set<string>; } ``

	**Agregado en:**
	`@astrojs/markdown-satteri@0.3.1`
	
	

Describes the Astro-specific data available in a Sätteri plugin via `ctx.data.astro`.
#### `SatteriAstroData.frontmatter` <a id="satteriastrodatafrontmatter"></a>
[Section titled “SatteriAstroData.frontmatter”](#satteriastrodatafrontmatter)

**Type:** `` Record<string, any> ``
Contains the properties injected by a plugin into the frontmatter of Markdown or MDX content.
Learn more about [modifying the frontmatter programmatically](/en/guides/markdown-content/#modifying-frontmatter-programmatically) in the Markdown guide.
#### `SatteriAstroData.headings` <a id="satteriastrodataheadings"></a>
[Section titled “SatteriAstroData.headings”](#satteriastrodataheadings)

**Type:** `MarkdownHeading[]`
A list of collected headings in the Markdown content.
#### `SatteriAstroData.localImagePaths` <a id="satteriastrodatalocalimagepaths"></a>
[Section titled “SatteriAstroData.localImagePaths”](#satteriastrodatalocalimagepaths)

**Type:** `Set<string>`
An array of local image paths referenced in the Markdown content itself.
#### `SatteriAstroData.remoteImagePaths` <a id="satteriastrodataremoteimagepaths"></a>
[Section titled “SatteriAstroData.remoteImagePaths”](#satteriastrodataremoteimagepaths)

**Type:** `Set<string>`
An array of remote image paths referenced in the Markdown content itself.
### `SatteriMarkdownProcessorOptions` <a id="satterimarkdownprocessoroptions"></a>
[Section titled “SatteriMarkdownProcessorOptions”](#satterimarkdownprocessoroptions)

**Type:** `` AstroMarkdownOptions & { mdastPlugins?: MdastPluginList; hastPlugins?: HastPluginList; features?: SatteriFeatures; } ``
Describes the Markdown processor configuration. This contains all the [`markdown` options](/en/reference/configuration-reference/#markdown-options) plus the following.
#### `SatteriMarkdownProcessorOptions.mdastPlugins` <a id="satterimarkdownprocessoroptionsmdastplugins"></a>
[Section titled “SatteriMarkdownProcessorOptions.mdastPlugins”](#satterimarkdownprocessoroptionsmdastplugins)

**Type:** `MdastPluginList`
A list of [Sätteri mdast plugins](https://satteri.bruits.org/docs/plugins/#mdast-plugins) to pass to the processor.
#### `SatteriMarkdownProcessorOptions.hastPlugins` <a id="satterimarkdownprocessoroptionshastplugins"></a>
[Section titled “SatteriMarkdownProcessorOptions.hastPlugins”](#satterimarkdownprocessoroptionshastplugins)

**Type:** `HastPluginList`
A list of [Sätteri hast plugins](https://satteri.bruits.org/docs/plugins/#hast-plugins) to pass to the processor.
#### `SatteriMarkdownProcessorOptions.features` <a id="satterimarkdownprocessoroptionsfeatures"></a>
[Section titled “SatteriMarkdownProcessorOptions.features”](#satterimarkdownprocessoroptionsfeatures)

**Type:** [`SatteriFeatures`](https://satteri.bruits.org/docs/features/)
Contains the configuration of features to enable or disable in the Sätteri processor.
Reference
[
		
		Contribuir
	](/es/contribute/)
[
		
			
		
		Comunidad
	](https://astro.build/chat)
[
		
		Patrocinador
	](https://opencollective.com/astrodotbuild)