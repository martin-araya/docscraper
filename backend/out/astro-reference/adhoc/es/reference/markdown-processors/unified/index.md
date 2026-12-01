---
title: Unified API Reference | Docs
source_url: https://docs.astro.build/es/reference/markdown-processors/unified
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:04.911752Z'
content_hash: f5a3bd4676db04ed4f2044e6b7cdf2a0f3211c81206179d2f6fbee2cc4399b50
breadcrumbs: []
parent: null
order: 175
license: null
source_type: file
extracted_at: '2026-11-30T21:40:04.911752+00:00'
---

# Unified API Reference <a id="_top"></a>


	
	Esta página aún no está disponible en tu idioma.
Astro offers optional support for [unified](https://unifiedjs.com/), a popular Markdown ecosystem, via the `@astrojs/markdown-remark` package. This allows you to customize and extend the rendering process using remark and rehype plugins. It also provides a set of helpers and types helpful when building integrations or plugins.
For features and usage examples, see [Markdown processors](/en/guides/markdown-content/#markdown-processors) in the Markdown guide.
## Imports from `@astrojs/markdown-remark` <a id="imports-from-astrojsmarkdown-remark"></a>
[Section titled “Imports from @astrojs/markdown-remark”](#imports-from-astrojsmarkdown-remark)

The following helpers are imported from `@astrojs/markdown-remark`:
```ts
import {  createMarkdownProcessor,  isUnifiedProcessor,  parseFrontmatter,  rehypeHeadingIds,  unified,} from "@astrojs/markdown-remark";
```

### `createMarkdownProcessor()` <a id="createmarkdownprocessor"></a>
[Section titled “createMarkdownProcessor()”](#createmarkdownprocessor)

**Type:** `` (opts?: AstroMarkdownOptions) => Promise<MarkdownRenderer> ``

	**Agregado en:**
	`@astrojs/markdown-remark@3.2.0`
	
	

Creates a standalone unified-based Markdown renderer. This is useful when you need to render Markdown independently of a project’s [configured `markdown.processor`](/en/reference/configuration-reference/#markdownprocessor).
*src/utils/markdown.ts*

```ts
import { createMarkdownProcessor } from "@astrojs/markdown-remark";
const processor = await createMarkdownProcessor();const { code, metadata } = await processor.render("# Hello world");
```

### `isUnifiedProcessor()` <a id="isunifiedprocessor"></a>
[Section titled “isUnifiedProcessor()”](#isunifiedprocessor)

**Type:** `` (p: { name: string; }) => boolean ``

	**Agregado en:**
	`@astrojs/markdown-remark@7.2.0`
	
	

Determines whether the given Markdown processor is unified. This is useful when you need to check the type of a processor before applying unified-specific logic.
The following example checks, within an integration, whether the configured Markdown processor is unified:
*src/integrations/my-integration.ts*

```ts
import { isUnifiedProcessor } from "@astrojs/markdown-remark";import type { AstroIntegration } from "astro";
export default function myIntegration(): AstroIntegration {  return {    name: "my-integration",    hooks: {      "astro:config:done": ({ config }) => {        if (isUnifiedProcessor(config.markdown.processor)) {          // Apply unified-specific logic here        }      },    },  };}
```

### `rehypeHeadingIds()` <a id="rehypeheadingids"></a>
[Section titled “rehypeHeadingIds()”](#rehypeheadingids)

**Type:** `RehypePlugin`

	**Agregado en:**
	`@astrojs/markdown-remark@1.2.0`
	
	

Generates and collects heading IDs for all headings in the Markdown content. This makes them [available when importing or rendering Markdown content](/en/guides/markdown-content/#available-properties).
See [heading IDs and plugins](/en/guides/markdown-content/#heading-ids-and-plugins) in the Markdown guide for usage example.
### `unified()` <a id="unified"></a>
[Section titled “unified()”](#unified)

**Type:** `` (options?: UnifiedProcessorOptions) => MarkdownProcessor ``

	**Agregado en:**
	`@astrojs/markdown-remark@7.2.0`
	
	

Creates a unified-based processor to render `.md` and `.mdx` files. Pass it to [`markdown.processor`](/en/reference/configuration-reference/#markdownprocessor) to use unified as the default Markdown processor.
Learn more about [setting up a Markdown processor](/en/guides/markdown-content/#setting-up-a-markdown-processor) and [using remark and rehype plugins](/en/guides/markdown-content/#markdown-processor-plugins) with examples.
#### Options <a id="options"></a>
[Section titled “Options”](#options)

**Type:** `UnifiedProcessorOptions`
You can customize the unified processor behavior with the following options.
##### `options.remarkPlugins` <a id="optionsremarkplugins"></a>
[Section titled “options.remarkPlugins”](#optionsremarkplugins)

**Type:** [`RemarkPlugins`](#remarkplugins)  

**Default:** `[]`
Pass [remark plugins](https://github.com/remarkjs/remark#plugins) to customize how your Markdown is built. You can import and apply the plugin function (recommended), or pass the plugin name as a string.
The following example passes the [`remark-toc`](https://www.npmjs.com/package/remark-toc) plugin, with a custom `heading` option, to the unified processor:
*astro.config.mjs*

```js
import { defineConfig } from "astro/config";import { unified } from "@astrojs/markdown-remark";import remarkToc from "remark-toc";
export default defineConfig({  markdown: {    processor: unified({      remarkPlugins: [[remarkToc, { heading: "contents" }]],    }),  },});
```

##### `options.rehypePlugins` <a id="optionsrehypeplugins"></a>
[Section titled “options.rehypePlugins”](#optionsrehypeplugins)

**Type:** [`RehypePlugins`](#rehypeplugins)  

**Default:** `[]`
Pass [rehype plugins](https://github.com/rehypejs/rehype#plugins) to customize how your HTML is generated from the Markdown content. You can import and apply the plugin function (recommended), or pass the plugin name as a string.
The following example passes the [`rehype-accessible-emojis`](https://www.npmjs.com/package/rehype-accessible-emojis) plugin to the unified processor:
*astro.config.mjs*

```js
import { defineConfig } from "astro/config";import { unified } from "@astrojs/markdown-remark";import { rehypeAccessibleEmojis } from "rehype-accessible-emojis";
export default defineConfig({  markdown: {    processor: unified({      rehypePlugins: [rehypeAccessibleEmojis],    }),  },});
```

##### `options.remarkRehype` <a id="optionsremarkrehype"></a>
[Section titled “options.remarkRehype”](#optionsremarkrehype)

**Type:** [`RemarkRehype`](#remarkrehype)
Pass options to the [ `remark-rehype`](https://github.com/remarkjs/remark-rehype) plugin to control how Markdown is transformed into HTML.
The following example customizes the footnote labels:
*astro.config.mjs*

```js
import { defineConfig } from "astro/config";import { unified } from "@astrojs/markdown-remark";
export default defineConfig({  markdown: {    processor: unified({      remarkRehype: {        footnoteLabel: "Footnotes",        footnoteBackLabel: "Back to reference 1",      },    }),  },});
```

##### `options.recmaPlugins` <a id="optionsrecmaplugins"></a>
[Section titled “options.recmaPlugins”](#optionsrecmaplugins)

**Type:** `PluggableList`  

**Default:** `[]`
Pass [recma plugins](https://github.com/mdx-js/recma#plugins) to customize the [estree](https://github.com/estree/estree) output of your [MDX files](/en/guides/integrations-guide/mdx/). This is useful for modifying or injecting JavaScript variables.
*astro.config.mjs*

```js
import { defineConfig } from "astro/config";import { unified } from "@astrojs/markdown-remark";import myRecmaPlugin from "./my-recma-plugin.mjs";
export default defineConfig({  markdown: {    processor: unified({      recmaPlugins: [myRecmaPlugin],    }),  },});
```

You can [use AST Explorer](https://astexplorer.net/) to play with estree outputs, and try [`estree-util-visit`](https://unifiedjs.com/explore/package/estree-util-visit/) for searching across JavaScript nodes.
##### `options.gfm` <a id="optionsgfm"></a>
[Section titled “options.gfm”](#optionsgfm)

**Type:** `boolean`  

**Default:** `true`
Whether to enable or disable [GitHub-flavored Markdown (GFM)](https://github.com/remarkjs/remark-gfm) support.
To disable this, set the `gfm` option to `false`:
*astro.config.mjs*

```js
import { defineConfig } from "astro/config";import { unified } from "@astrojs/markdown-remark";
export default defineConfig({  markdown: {    processor: unified({      gfm: false,    }),  },});
```
Learn more about using [GitHub Flavored Markdown](/en/guides/markdown-content/#github-flavored-markdown) in Astro.

##### `options.smartypants` <a id="optionssmartypants"></a>
[Section titled “options.smartypants”](#optionssmartypants)

**Type:** `` boolean | Smartypants ``  

**Default:** `true`
Whether to use the [SmartyPants formatter](https://daringfireball.net/projects/smartypants/) to transform straight quotes into smart quotes, dashes into en/em dashes, and triple dots into ellipses.
You can either disable it or provide a configuration object with the [properties supported by `retext-smartypants`](https://github.com/retextjs/retext-smartypants#fields) to customize its behavior.
The following example disables smart punctuation support:
*astro.config.mjs*

```js
import { defineConfig } from "astro/config";import { unified } from "@astrojs/markdown-remark";
export default defineConfig({  markdown: {    processor: unified({      smartypants: false,    }),  },});
```
Learn more about configuring [smart punctuation](/en/guides/markdown-content/#smart-punctuation) in the Markdown guide.

## `@astrojs/markdown-remark` types <a id="astrojsmarkdown-remark-types"></a>
[Section titled “@astrojs/markdown-remark types”](#astrojsmarkdown-remark-types)

The following types are imported from `@astrojs/markdown-remark`:
```ts
import type {  AstroMarkdownOptions,  MarkdownHeading,  MarkdownProcessor,  MarkdownRenderOptions,  MarkdownRenderResult,  MarkdownRenderer,  RehypePlugin,  RehypePlugins,  RemarkPlugin,  RemarkPlugins,  RemarkRehype,  ShikiConfig,  Smartypants,  SyntaxHighlightConfig,  SyntaxHighlightConfigType,} from "@astrojs/markdown-remark";
```

### `AstroMarkdownOptions` <a id="astromarkdownoptions"></a>
[Section titled “AstroMarkdownOptions”](#astromarkdownoptions)

**Type:** `` { syntaxHighlight?: SyntaxHighlightConfig | SyntaxHighlightConfigType | false; shikiConfig?: ShikiConfig; image?: { domains?: string[]; remotePatterns?: RemotePattern[]; }; } ``

	**Agregado en:**
	`@astrojs/markdown-remark@7.2.0`
	
	

Describes the Markdown processor configuration. This contains all the [`markdown` options](/en/reference/configuration-reference/#markdown-options) plus the following.
#### `AstroMarkdownOptions.image` <a id="astromarkdownoptionsimage"></a>
[Section titled “AstroMarkdownOptions.image”](#astromarkdownoptionsimage)

**Type:** `` { domains?: string[]; remotePatterns?: RemotePattern[]; } ``
Specifies the image configuration for the Markdown processor.
##### `AstroMarkdownOptions.image.domains` <a id="astromarkdownoptionsimagedomains"></a>
[Section titled “AstroMarkdownOptions.image.domains”](#astromarkdownoptionsimagedomains)

**Type:** `string[]`
See [`image.domains`](/en/reference/configuration-reference/#imagedomains) in the configuration reference.
##### `AstroMarkdownOptions.image.remotePatterns` <a id="astromarkdownoptionsimageremotepatterns"></a>
[Section titled “AstroMarkdownOptions.image.remotePatterns”](#astromarkdownoptionsimageremotepatterns)

**Type:** `RemotePattern[]`
See [`image.remotePatterns`](/en/reference/configuration-reference/#imageremotepatterns) in the configuration reference.
### `MarkdownHeading` <a id="markdownheading"></a>
[Section titled “MarkdownHeading”](#markdownheading)

**Type:** `` { depth: number; slug: string; text: string; } ``

	**Agregado en:**
	`@astrojs/markdown-remark@7.2.0`
	
	

Represents a heading in a Markdown or MDX document.
#### `MarkdownHeading.depth` <a id="markdownheadingdepth"></a>
[Section titled “MarkdownHeading.depth”](#markdownheadingdepth)

**Type:** `number`
The heading level, from `1` (`<h1>`) to `6` (`<h6>`).
#### `MarkdownHeading.slug` <a id="markdownheadingslug"></a>
[Section titled “MarkdownHeading.slug”](#markdownheadingslug)

**Type:** `string`
Specifies the generated slug used as the `id` attribute for anchor links.
#### `MarkdownHeading.text` <a id="markdownheadingtext"></a>
[Section titled “MarkdownHeading.text”](#markdownheadingtext)

**Type:** `string`
Contains the heading’s rendered text content.
### `MarkdownProcessor` <a id="markdownprocessor"></a>
[Section titled “MarkdownProcessor”](#markdownprocessor)

**Type:** `object`

	**Agregado en:**
	`@astrojs/markdown-remark@7.2.0`
	
	

Describes the [configured `markdown.processor`](/en/reference/configuration-reference/#markdownprocessor). This is useful when you want to indicate that a variable accepts any [built-in Markdown processor](/en/guides/markdown-content/#markdown-processors).
### `MarkdownRenderOptions` <a id="markdownrenderoptions"></a>
[Section titled “MarkdownRenderOptions”](#markdownrenderoptions)

**Type:** `` { fileURL?: URL; frontmatter?: Record<string, any>; } ``

	**Agregado en:**
	`@astrojs/markdown-remark@7.2.0`
	
	

Describes the options available when rendering Markdown content.
#### `MarkdownRenderOptions.fileURL` <a id="markdownrenderoptionsfileurl"></a>
[Section titled “MarkdownRenderOptions.fileURL”](#markdownrenderoptionsfileurl)

**Type:** `URL`
Specifies the URL of the Markdown file being rendered.
#### `MarkdownRenderOptions.frontmatter` <a id="markdownrenderoptionsfrontmatter"></a>
[Section titled “MarkdownRenderOptions.frontmatter”](#markdownrenderoptionsfrontmatter)

**Type:** `` Record<string, any> ``
Provides the frontmatter data for the Markdown content.
### `MarkdownRenderResult` <a id="markdownrenderresult"></a>
[Section titled “MarkdownRenderResult”](#markdownrenderresult)

**Type:** `` { code: string; metadata: { headings: MarkdownHeading[]; localImagePaths: string[]; remoteImagePaths: string[]; frontmatter: Record<string, any>; }; } ``

	**Agregado en:**
	`@astrojs/markdown-remark@7.2.0`
	
	

Describes a rendered Markdown file.
#### `MarkdownRenderResult.code` <a id="markdownrenderresultcode"></a>
[Section titled “MarkdownRenderResult.code”](#markdownrenderresultcode)

**Type:** `string`
Contains the rendered HTML code.
#### `MarkdownRenderResult.metadata` <a id="markdownrenderresultmetadata"></a>
[Section titled “MarkdownRenderResult.metadata”](#markdownrenderresultmetadata)

**Type:** `` { headings: MarkdownHeading[]; localImagePaths: string[]; remoteImagePaths: string[]; frontmatter: Record<string, any>; } ``
Describes the metadata associated with the rendered content.
##### `MarkdownRenderResult.metadata.headings` <a id="markdownrenderresultmetadataheadings"></a>
[Section titled “MarkdownRenderResult.metadata.headings”](#markdownrenderresultmetadataheadings)

**Type:** `MarkdownHeading[]`
A list of extracted headings.
##### `MarkdownRenderResult.metadata.localImagePaths` <a id="markdownrenderresultmetadatalocalimagepaths"></a>
[Section titled “MarkdownRenderResult.metadata.localImagePaths”](#markdownrenderresultmetadatalocalimagepaths)

**Type:** `string[]`
An array of local image paths referenced in the rendered content.
##### `MarkdownRenderResult.metadata.remoteImagePaths` <a id="markdownrenderresultmetadataremoteimagepaths"></a>
[Section titled “MarkdownRenderResult.metadata.remoteImagePaths”](#markdownrenderresultmetadataremoteimagepaths)

**Type:** `string[]`
An array of remote image paths referenced in the rendered content.
##### `MarkdownRenderResult.metadata.frontmatter` <a id="markdownrenderresultmetadatafrontmatter"></a>
[Section titled “MarkdownRenderResult.metadata.frontmatter”](#markdownrenderresultmetadatafrontmatter)

**Type:** `` Record<string, any> ``
The frontmatter passed to the renderer.
### `MarkdownRenderer` <a id="markdownrenderer"></a>
[Section titled “MarkdownRenderer”](#markdownrenderer)

**Type:** `` { render: (content: string, opts?: MarkdownRenderOptions) => Promise<MarkdownRenderResult>; } ``

	**Agregado en:**
	`@astrojs/markdown-remark@7.2.0`
	
	

Specifies the interface implemented by a [standalone Markdown processor](#createmarkdownprocessor).
#### `MarkdownRenderer.render()` <a id="markdownrendererrender"></a>
[Section titled “MarkdownRenderer.render()”](#markdownrendererrender)

**Type:** `` (content: string, opts?: MarkdownRenderOptions) => Promise<MarkdownRenderResult> ``
Generates the rendered HTML and metadata for the given Markdown content. You can customize the rendering process using options as second argument.
### `RehypePlugin` <a id="rehypeplugin"></a>
[Section titled “RehypePlugin”](#rehypeplugin)

**Type:** `` Plugin<PluginParameters, HastRoot> ``

	**Agregado en:**
	`@astrojs/markdown-remark@7.2.0`
	
	

Defines a [rehype plugin](https://github.com/rehypejs/rehype) in the unified ecosystem.
### `RehypePlugins` <a id="rehypeplugins"></a>
[Section titled “RehypePlugins”](#rehypeplugins)

**Type:** `` (string | [string, any] | RehypePlugin | [RehypePlugin, any])[] ``

	**Agregado en:**
	`@astrojs/markdown-remark@7.2.0`
	
	

A list of [rehype plugins](https://github.com/rehypejs/rehype) to customize the HTML output generated from Markdown content. Each entry is either an imported plugin or the package name that Astro should automatically import.
### `RemarkPlugin` <a id="remarkplugin"></a>
[Section titled “RemarkPlugin”](#remarkplugin)

**Type:** `` Plugin<PluginParameters, MdastRoot> ``

	**Agregado en:**
	`@astrojs/markdown-remark@7.2.0`
	
	

Defines a [remark plugin](https://github.com/remarkjs/remark) in the unified ecosystem.
### `RemarkPlugins` <a id="remarkplugins"></a>
[Section titled “RemarkPlugins”](#remarkplugins)

**Type:** `` (string | [string, any] | RemarkPlugin | [RemarkPlugin, any])[] ``

	**Agregado en:**
	`@astrojs/markdown-remark@7.2.0`
	
	

A list of [remark plugins](https://github.com/remarkjs/remark) to customize the Markdown processing. Each entry is either an imported plugin or the package name that Astro should automatically import.
### `RemarkRehype` <a id="remarkrehype"></a>
[Section titled “RemarkRehype”](#remarkrehype)

**Type:** `` Record<string, unknown> ``

	**Agregado en:**
	`@astrojs/markdown-remark@7.2.0`
	
	

Specifies the options passed to the [`remark-rehype`](https://github.com/remarkjs/remark-rehype) plugin.
### `ShikiConfig` <a id="shikiconfig"></a>
[Section titled “ShikiConfig”](#shikiconfig)

**Type:** `object`

	**Agregado en:**
	`@astrojs/markdown-remark@7.2.0`
	
	

Describes the options to [configure the Shiki syntax highlighter](/en/reference/configuration-reference/#markdownshikiconfig).
Learn more about [syntax highlighting](/en/guides/syntax-highlighting/) with example usage.
#### `ShikiConfig.langs` <a id="shikiconfiglangs"></a>
[Section titled “ShikiConfig.langs”](#shikiconfiglangs)

**Type:** `LanguageRegistration[]`
A list of [Shiki languages](https://shiki.style/languages) to enable in the syntax highlighter.
#### `ShikiConfig.langAlias` <a id="shikiconfiglangalias"></a>
[Section titled “ShikiConfig.langAlias”](#shikiconfiglangalias)

**Type:** `` Record<string, string> ``
Defines custom aliases to map to a Shiki language ID.
See [Shiki language aliases](https://shiki.style/guide/load-lang#custom-language-aliases) for more information.
#### `ShikiConfig.theme` <a id="shikiconfigtheme"></a>
[Section titled “ShikiConfig.theme”](#shikiconfigtheme)

**Type:** `` ThemePresets | ThemeRegistration | ThemeRegistrationRaw ``
Specifies the default theme for syntax highlighting. This can be a [Shiki bundled theme](https://shiki.style/themes#bundled-themes) or a [custom Shiki theme](https://shiki.style/guide/load-theme).
Learn more about [setting a default Shiki theme](/en/guides/syntax-highlighting/#setting-a-default-shiki-theme) with example usage.
#### `ShikiConfig.themes` <a id="shikiconfigthemes"></a>
[Section titled “ShikiConfig.themes”](#shikiconfigthemes)

**Type:** `` Record<string, ThemePresets | ThemeRegistration | ThemeRegistrationRaw> ``
An object mapping theme names to their corresponding Shiki theme configurations.
Learn how to [set dark and light themes](/en/guides/syntax-highlighting/#setting-light-and-dark-mode-themes) with example usage.
#### `ShikiConfig.defaultColor` <a id="shikiconfigdefaultcolor"></a>
[Section titled “ShikiConfig.defaultColor”](#shikiconfigdefaultcolor)

**Type:** `` 'light' | 'dark' | string | false ``
Specifies the default theme to use when \[`ShikiConfig.themes`\] is defined.
#### `ShikiConfig.wrap` <a id="shikiconfigwrap"></a>
[Section titled “ShikiConfig.wrap”](#shikiconfigwrap)

**Type:** `` boolean | null ``
Whether to prevent horizontal scrolling by wrapping long lines.
#### `ShikiConfig.transformers` <a id="shikiconfigtransformers"></a>
[Section titled “ShikiConfig.transformers”](#shikiconfigtransformers)

**Type:** `ShikiTransformer[]`
A list of [Shiki transformers](https://shiki.style/guide/transformers) to customize the generated HTML.
Learn how to [apply `transformers` to `` <Code /> ``](/en/guides/syntax-highlighting/#transformers) when you only need them for specific code blocks.
### `Smartypants` <a id="smartypants"></a>
[Section titled “Smartypants”](#smartypants)

**Type:** `object`

	**Agregado en:**
	`@astrojs/markdown-remark@7.2.0`
	
	

Describes the [configuration options for `retext-smartypants`](https://github.com/retextjs/retext-smartypants#options).
Learn more about using [smart punctuation](/en/guides/markdown-content/#smart-punctuation) in Astro.
### `SyntaxHighlightConfig` <a id="syntaxhighlightconfig"></a>
[Section titled “SyntaxHighlightConfig”](#syntaxhighlightconfig)

**Type:** `` { type: SyntaxHighlightConfigType; excludeLangs?: string[]; } ``

	**Agregado en:**
	`@astrojs/markdown-remark@7.2.0`
	
	

Specifies the [configured syntax highlighter](/en/reference/configuration-reference/#markdownsyntaxhighlighttype) and the [languages to exclude from highlighting](/en/reference/configuration-reference/#markdownsyntaxhighlightexcludelangs).
Learn more about using [syntax highlighting](/en/guides/syntax-highlighting/) with example usage.
### `SyntaxHighlightConfigType` <a id="syntaxhighlightconfigtype"></a>
[Section titled “SyntaxHighlightConfigType”](#syntaxhighlightconfigtype)

**Type:** `` 'shiki' | 'prism' ``

	**Agregado en:**
	`@astrojs/markdown-remark@7.2.0`
	
	

A union of supported syntax highlighter in Astro.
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