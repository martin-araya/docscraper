---
title: '@astrojs/solid-js | Docs'
source_url: https://docs.astro.build/es/guides/integrations-guide/solid-js
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:42.518926Z'
content_hash: de9599829ab2286f091d5bb20e91bbcba0ee7897515d400a925a069ca4a2b99f
breadcrumbs: []
parent: null
order: 123
license: null
source_type: file
extracted_at: '2026-11-30T21:39:42.518926+00:00'
---

# @astrojs/
					solid-js <a id="_top"></a>
v7.1.6
[
					 GitHub
				](https://github.com/withastro/astro/tree/main/packages/integrations/solid/)
[
					
						
					
					npm
				](https://www.npmjs.com/package/@astrojs/solid-js)
[
					 Historial de cambios
				](https://github.com/withastro/astro/tree/main/packages/integrations/solid/CHANGELOG.md)


	
	Esta página aún no está disponible en tu idioma.
This **[Astro integration](/en/guides/integrations/)** enables rendering and client-side hydration for your [SolidJS](https://www.solidjs.com/) components.
## Installation <a id="installation"></a>
[Section titled “Installation”](#installation)

Astro includes an `` astro add `` command to automate the setup of official integrations. If you prefer, you can [install integrations manually](#manual-install) instead.
To install `@astrojs/solid-js`, run the following from your project directory and follow the prompts:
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
npx astro add solid
```

*Terminal window*

```sh
pnpm astro add solid
```

*Terminal window*

```sh
yarn astro add solid
```

If you run into any issues, [feel free to report them to us on GitHub](https://github.com/withastro/astro/issues) and try the manual installation steps below.
### Manual Install <a id="manual-install"></a>
[Section titled “Manual Install”](#manual-install)

First, install the `@astrojs/solid-js` package:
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
npm install @astrojs/solid-js
```

*Terminal window*

```sh
pnpm add @astrojs/solid-js
```

*Terminal window*

```sh
yarn add @astrojs/solid-js
```

Most package managers will install associated peer dependencies as well. If you see a `` Cannot find package 'solid-js' `` (or similar) warning when you start up Astro, you’ll need to install SolidJS:
- 
							[
								
								npm
							](#tab-panel-2-0)
						
- 
							[
								
								pnpm
							](#tab-panel-2-1)
						
- 
							[
								
								Yarn
							](#tab-panel-2-2)
						

*Terminal window*

```sh
npm install solid-js
```

*Terminal window*

```sh
pnpm add solid-js
```

*Terminal window*

```sh
yarn add solid-js
```

Then, apply the integration to your `astro.config.*` file using the `integrations` property:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import solidJs from '@astrojs/solid-js';
export default defineConfig({  // ...  integrations: [solidJs()],});
```

And add the following code to the `tsconfig.json` file.
*tsconfig.json*

```json
{  "extends": "astro/tsconfigs/strict",  "include": [".astro/types.d.ts", "**/*"],  "exclude": ["dist"],  "compilerOptions": {    "jsx": "preserve",    "jsxImportSource": "solid-js"  }}
```

## Getting started <a id="getting-started"></a>
[Section titled “Getting started”](#getting-started)

To use your first SolidJS component in Astro, head to our [UI framework documentation](/en/guides/framework-components/#using-framework-components). You’ll explore:
- 📦 how framework components are loaded,
- 💧 client-side hydration options, and
- 🤝 opportunities to mix and nest frameworks together

## Configuration <a id="configuration"></a>
[Section titled “Configuration”](#configuration)

### `devtools` <a id="devtools"></a>
[Section titled “devtools”](#devtools)

**Type:** `boolean`

	**Agregado en:**
	`@astrojs/solid-js@4.2.0`
	
	

You can enable [Solid DevTools](https://github.com/thetarnav/solid-devtools) in development by passing an object with `` devtools: true `` to your `solid()` integration config and adding `solid-devtools` to your project dependencies:
- 
							[
								
								npm
							](#tab-panel-3-0)
						
- 
							[
								
								pnpm
							](#tab-panel-3-1)
						
- 
							[
								
								Yarn
							](#tab-panel-3-2)
						

*Terminal window*

```sh
npm install solid-devtools
```

*Terminal window*

```sh
pnpm add solid-devtools
```

*Terminal window*

```sh
yarn add solid-devtools
```

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import solid from '@astrojs/solid-js';
export default defineConfig({  // ...  integrations: [solid({ devtools: true })],});
```

## Options <a id="options"></a>
[Section titled “Options”](#options)

### Combining multiple JSX frameworks <a id="combining-multiple-jsx-frameworks"></a>
[Section titled “Combining multiple JSX frameworks”](#combining-multiple-jsx-frameworks)

When you are using multiple JSX frameworks (React, Preact, Solid) in the same project, Astro needs to determine which JSX framework-specific transformations should be used for each of your components. If you have only added one JSX framework integration to your project, no extra configuration is needed.
Use the `include` (required) and `exclude` (optional) configuration options to specify which files belong to which framework. Provide an array of files and/or folders to `include` for each framework you are using. Wildcards may be used to include multiple file paths.
We recommend placing common framework components in the same folder (e.g. `/components/react/` and `/components/solid/`) to make specifying your includes easier, but this is not required:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import preact from '@astrojs/preact';import react from '@astrojs/react';import svelte from '@astrojs/svelte';import vue from '@astrojs/vue';import solid from '@astrojs/solid-js';
export default defineConfig({  // Enable many frameworks to support all different kinds of components.  // No `include` is needed if you are only using a single JSX framework!  integrations: [    preact({      include: ['**/preact/*'],    }),    react({      include: ['**/react/*'],    }),    solid({      include: ['**/solid/*', '**/node_modules/@suid/material/**'],    }),  ],});
```

## Usage <a id="usage"></a>
[Section titled “Usage”](#usage)

Use a SolidJS component as you would any [UI framework component](/en/guides/framework-components/).
### Suspense Boundaries <a id="suspense-boundaries"></a>
[Section titled “Suspense Boundaries”](#suspense-boundaries)

In order to support Solid Resources and Lazy Components without excessive configuration, server-only and hydrating components are automatically wrapped in top-level Suspense boundaries and rendered on the server using the [`renderToStringAsync`](https://docs.solidjs.com/reference/rendering/render-to-string-async) function. Therefore, you do not need to add a top-level Suspense boundary around async components.
For example, you can use Solid’s [`createResource`](https://docs.solidjs.com/reference/basic-reactivity/create-resource) to fetch async remote data on the server. The remote data will be included in the initial server-rendered HTML from Astro:
*CharacterName.tsx*

```tsx
function CharacterName() {  const [name] = createResource(() =>    fetch('https://swapi.dev/api/people/1')      .then((result) => result.json())      .then((data) => data.name)  );
  return (    <>      <h2>Name:</h2>      {/* Luke Skywalker */}      <div>{name()}</div>    </>  );}
```

Similarly, Solid’s [Lazy Components](https://docs.solidjs.com/reference/component-apis/lazy) will also be resolved and their HTML will be included in the initial server-rendered page.
Non-hydrating [`client:only` components](/en/reference/directives-reference/#clientonly) are not automatically wrapped in Suspense boundaries.
Feel free to add additional Suspense boundaries according to your preference.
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