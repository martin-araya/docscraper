---
title: '@astrojs/svelte | Docs'
source_url: https://docs.astro.build/es/guides/integrations-guide/svelte
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:41.898186Z'
content_hash: 502e324d54e9d6b91f9ac1ac04c4bd132e2917a779de1f865d7025e7cb14cc44
breadcrumbs: []
parent: null
order: 124
license: null
source_type: file
extracted_at: '2026-11-30T21:39:41.898186+00:00'
---

# @astrojs/
					svelte <a id="_top"></a>
v9.1.6
[
					 GitHub
				](https://github.com/withastro/astro/tree/main/packages/integrations/svelte/)
[
					
						
					
					npm
				](https://www.npmjs.com/package/@astrojs/svelte)
[
					 Historial de cambios
				](https://github.com/withastro/astro/tree/main/packages/integrations/svelte/CHANGELOG.md)


	
	Esta página aún no está disponible en tu idioma.
This **[Astro integration](/en/guides/integrations/)** enables rendering and client-side hydration for your [Svelte](https://svelte.dev/) 5 components. For Svelte 3 and 4 support, install `@astrojs/svelte@5` instead.
## Installation <a id="installation"></a>
[Section titled “Installation”](#installation)

Astro includes an `` astro add `` command to automate the setup of official integrations. If you prefer, you can [install integrations manually](#manual-install) instead.
To install `@astrojs/svelte`, run the following from your project directory and follow the prompts:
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
npx astro add svelte
```

*Terminal window*

```sh
pnpm astro add svelte
```

*Terminal window*

```sh
yarn astro add svelte
```

If you run into any issues, [feel free to report them to us on GitHub](https://github.com/withastro/astro/issues) and try the manual installation steps below.
### Manual Install <a id="manual-install"></a>
[Section titled “Manual Install”](#manual-install)

First, install the `@astrojs/svelte` package:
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
npm install @astrojs/svelte
```

*Terminal window*

```sh
pnpm add @astrojs/svelte
```

*Terminal window*

```sh
yarn add @astrojs/svelte
```

Most package managers will install associated peer dependencies as well. If you see a `` Cannot find package 'svelte' `` (or similar) warning when you start up Astro, you’ll need to install Svelte and TypeScript:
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
npm install svelte typescript
```

*Terminal window*

```sh
pnpm add svelte typescript
```

*Terminal window*

```sh
yarn add svelte typescript
```

Then, apply the integration to your `astro.config.*` file using the `integrations` property:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import svelte from '@astrojs/svelte';
export default defineConfig({  // ...  integrations: [svelte()],});
```

And create a new file called `svelte.config.js` in your project root directory and add the following code:
*svelte.config.js*

```js
import { vitePreprocess } from '@astrojs/svelte';
export default {  preprocess: vitePreprocess(),}
```

## Getting started <a id="getting-started"></a>
[Section titled “Getting started”](#getting-started)

To use your first Svelte component in Astro, head to our [UI framework documentation](/en/guides/framework-components/#using-framework-components). You’ll explore:
- 📦 how framework components are loaded,
- 💧 client-side hydration options, and
- 🤝 opportunities to mix and nest frameworks together

## Options <a id="options"></a>
[Section titled “Options”](#options)

This integration is powered by `@sveltejs/vite-plugin-svelte`. To customize the Svelte compiler, options can be provided to the integration. See the [`@sveltejs/vite-plugin-svelte` docs](https://github.com/sveltejs/vite-plugin-svelte/blob/HEAD/docs/config.md) for more details.
You can set options either by passing them to the `svelte` integration in `astro.config.mjs` or in `svelte.config.js`. The options in `astro.config.mjs` will take precedence over the options in `svelte.config.js` if both are present:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import svelte from '@astrojs/svelte';
export default defineConfig({  integrations: [svelte({ extensions: ['.svelte'] })],});
```

*svelte.config.js*

```js
export default {  extensions: ['.svelte'],};
```

## Preprocessors <a id="preprocessors"></a>
[Section titled “Preprocessors”](#preprocessors)

	**Agregado en:**
	`@astrojs/svelte@2.0.0`
	
	


If you’re using SCSS or Stylus in your Svelte files, you can create a `svelte.config.js` file so that they are preprocessed by Svelte, and the Svelte IDE extension can correctly parse the Svelte files.
*svelte.config.js*

```js
import { vitePreprocess } from '@astrojs/svelte';
export default {  preprocess: vitePreprocess(),};
```

This config file will be automatically added for you when you run `` astro add svelte ``. See the [`@sveltejs/vite-plugin-svelte` docs](https://github.com/sveltejs/vite-plugin-svelte/blob/HEAD/docs/preprocess.md) for more details about `vitePreprocess`.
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