---
title: Experimental SVG optimization | Docs
source_url: https://docs.astro.build/es/reference/experimental-flags/svg-optimization
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:09.427591Z'
content_hash: 4365e8a2153e7a5274e2537526ff80527a21839deae83c89c03e7e79a54bf8a8
breadcrumbs: []
parent: null
order: 168
license: null
source_type: file
extracted_at: '2026-11-30T21:40:09.427591+00:00'
---

# Experimental SVG optimization <a id="_top"></a>


	
	Esta página aún no está disponible en tu idioma.
**Type:** `SvgOptimizer`  

**Default:** `undefined`

	**Agregado en:**
	`astro@5.16.0`
	
	

This experimental feature enables automatic optimization of your [SVG components](/en/guides/images/#svg-components) at build time.
When enabled, your imported SVG files used as components will be optimized for smaller file sizes and better performance while maintaining visual quality. This can significantly reduce the size of your SVG assets by removing unnecessary metadata, comments, and redundant code.
To enable this feature, import the `svgoOptimizer()` helper in your Astro config and assign it to the experimental `svgOptimizer` flag:
*astro.config.mjs*

```js
import { defineConfig, svgoOptimizer } from "astro/config";
export default defineConfig({  experimental: {    svgOptimizer: svgoOptimizer()  }});
```

## Usage <a id="usage"></a>
[Section titled “Usage”](#usage)

No change to using SVG components is required to take advantage of this feature. With experimental SVG optimization enabled, all your SVG component import files will be automatically optimized:
*src/pages/index.astro*

```text
---import Logo from '../assets/logo.svg';---
<Logo />
```

The SVG will be optimized during the build process, resulting in smaller file sizes in your production build.
Note that this optimization applies to every SVG component import in your project. It is not possible to opt out on a per-component basis.
## SVGO <a id="svgo"></a>
[Section titled “SVGO”](#svgo)

Astro provides one built-in optimizer using [SVGO](https://svgo.dev/):
```js
import { svgoOptimizer } from "astro/config"
```

### Configuration <a id="configuration"></a>
[Section titled “Configuration”](#configuration)

You can pass an object containing [SVGO configuration options](https://github.com/svg/svgo#configuration) to customize optimization behavior:
```js
svgoOptimizer({  multipass: true,  floatPrecision: 2,  plugins: [    'preset-default',    'removeXMLNS',    {      name: "removeXlink",      params: {        includeLegacy: true      }    }  ]});
```

#### `plugins` <a id="plugins"></a>
[Section titled “plugins”](#plugins)

**Type:** `` Array<string | PluginConfig> ``  

**Default:** `[]`
An array of [SVGO plugins](https://svgo.dev/docs/plugins/) that will be used to optimize your SVG component imports.
This can include SVGO’s [`preset-default`](https://svgo.dev/docs/preset-default/) plugin collection, individual built-in plugins, or [custom plugins](https://svgo.dev/docs/plugins-api/).
To use a plugin’s default configuration, add its name to the array. If you need more control, use the `overrides` parameter to customize specific plugins within `preset-default`, or pass an object with a plugin’s `name` to override its individual parameters.
```js
svgoOptimizer({  plugins: [    {      name: 'preset-default',      params: {        overrides: {          convertPathData: false,          convertTransform: {            degPrecision: 1,            transformPrecision: 3          },          inlineStyles: false        },      },    },    'removeXMLNS',    {      name: "removeXlink",      params: {        includeLegacy: true      }    }  ]});
```

#### Other configuration options <a id="other-configuration-options"></a>
[Section titled “Other configuration options”](#other-configuration-options)

There are a few [SVGO configuration options](https://github.com/svg/svgo/blob/66d503a48c6c95661726262a3068053c429b06a9/lib/types.ts#L335), especially `floatPrecision` and `multipass`, that can be passed directly to your config object:
```js
svgoOptimizer({  multipass: true,  floatPrecision: 2,});
```

The `multipass` option sets whether to run the optimization engine multiple times until no further optimizations are found. The `floatPrecision` option sets the number of decimal places to preserve globally, but can be overridden for a specific plugin by specifying a custom value in its `params` property.
### Common use cases <a id="common-use-cases"></a>
[Section titled “Common use cases”](#common-use-cases)

SVGO provides an extensive [default plugin list](https://svgo.dev/docs/preset-default/) with opinionated optimizations. While using this preset is more convenient than adding each plugin individually, you may need to customize it further. For example, it may remove items or clean up too aggressively for your situation, especially when using animations.
### Preserve specific attributes <a id="preserve-specific-attributes"></a>
[Section titled “Preserve specific attributes”](#preserve-specific-attributes)

You may want to preserve certain SVG attributes and elements, such as `<style>`, that SVGO inlines or removes by default:
```js
svgoOptimizer({  plugins: [    {      name: 'preset-default',      params: {        overrides: {          inlineStyles: false, // Preserve style elements for CSP hashing          removeDesc: false // Keep element regardless of contents        }      }    }  ]});
```

### Remove specific elements <a id="remove-specific-elements"></a>
[Section titled “Remove specific elements”](#remove-specific-elements)

You can configure plugins to remove specific unwanted elements like metadata or hidden layers. Note that many plugins are already included in `preset-default`, so you typically only need to configure their behavior:
```js
svgoOptimizer({  plugins: [    {      name: 'preset-default',      params: {        overrides: {          removeHiddenElems: {            isHidden: false,            displayNone: false          }        },      },    },    'removeRasterImages'  ]});
```

### Optimize for inlining in modern HTML5 <a id="optimize-for-inlining-in-modern-html5"></a>
[Section titled “Optimize for inlining in modern HTML5”](#optimize-for-inlining-in-modern-html5)

Inline SVG does not require the `xmlns` attribute and can be safely converted to the SVG 2 specification. The `removeXMLNS` and `removeXlink` plugins are recommended for this purpose:
```js
svgoOptimizer({  plugins: [    'preset-default',    'removeXMLNS',    {      name: "removeXlink",      params: {        includeLegacy: true      }    }  ]});
```

## Building an SVG optimizer <a id="building-an-svg-optimizer"></a>
[Section titled “Building an SVG optimizer”](#building-an-svg-optimizer)


	**Agregado en:**
	`astro@6.2.0`
The preferred method for implementing a custom SVG optimizer is to export a function that returns the `SvgOptimizer` object and takes the configuration as a parameter:
```ts
import type { SvgOptimizer } from "astro";import { optimize, type Options } from "./optimizer";
export function mySvgOptimizer(options?: Options): SvgOptimizer {  return {    name: "my-optimizer",    optimize: (contents) => optimize(contents, options),  }}
```

### `name` <a id="name"></a>
[Section titled “name”](#name)

**Type:** `string`
A unique name for the optimizer, used in logs.
### `optimize()` <a id="optimize"></a>
[Section titled “optimize()”](#optimize)

**Type:** `` (contents: string, path: string) => string | Promise<string> ``
Processes the SVG contents for a given file path. Optimizers can use this path to derive per-file values. For example, SVGO’s `prefixIds` plugin uses it to generate a unique ID prefix for each file.
## How it works <a id="how-it-works"></a>
[Section titled “How it works”](#how-it-works)

SVG optimization happens during the build process, not at runtime:
- In **development mode**, SVG files are not optimized to ensure faster rebuild times and a smoother development experience.
- In **production builds**, all imported SVG files are optimized once during the build process, resulting in smaller file sizes.
- There is **no runtime overhead** - optimized SVGs are served as pre-processed static assets.

While the optimization process may slightly increase your build times, the result is smaller file sizes and faster page loads for your users.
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