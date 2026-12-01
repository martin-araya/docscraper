---
title: '@astrojs/vue | Docs'
source_url: https://docs.astro.build/es/guides/integrations-guide/vue
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:42.278524Z'
content_hash: 372d05b05efcf743ae7e5464ef3e62eac97b09ca60d504f3412dfd8e4bd97be5
breadcrumbs: []
parent: null
order: 127
license: null
source_type: file
extracted_at: '2026-11-30T21:39:42.278524+00:00'
---

# @astrojs/
					vue <a id="_top"></a>
v7.1.6
[
					 GitHub
				](https://github.com/withastro/astro/tree/main/packages/integrations/vue/)
[
					
						
					
					npm
				](https://www.npmjs.com/package/@astrojs/vue)
[
					 Historial de cambios
				](https://github.com/withastro/astro/tree/main/packages/integrations/vue/CHANGELOG.md)


	
	Esta página aún no está disponible en tu idioma.
This **[Astro integration](/en/guides/integrations/)** enables rendering and client-side hydration for your [Vue 3](https://vuejs.org/) components.
## Installation <a id="installation"></a>
[Section titled “Installation”](#installation)

Astro includes an `` astro add `` command to automate the setup of official integrations. If you prefer, you can [install integrations manually](#manual-install) instead.
To install `@astrojs/vue`, run the following from your project directory and follow the prompts:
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
npx astro add vue
```

*Terminal window*

```sh
pnpm astro add vue
```

*Terminal window*

```sh
yarn astro add vue
```

If you run into any issues, [feel free to report them to us on GitHub](https://github.com/withastro/astro/issues) and try the manual installation steps below.
### Manual Install <a id="manual-install"></a>
[Section titled “Manual Install”](#manual-install)

First, install the `@astrojs/vue` package:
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
npm install @astrojs/vue
```

*Terminal window*

```sh
pnpm add @astrojs/vue
```

*Terminal window*

```sh
yarn add @astrojs/vue
```

Most package managers will install associated peer dependencies as well. If you see a `` Cannot find package 'vue' `` (or similar) warning when you start up Astro, you’ll need to install Vue:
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
npm install vue
```

*Terminal window*

```sh
pnpm add vue
```

*Terminal window*

```sh
yarn add vue
```

Then, apply the integration to your `astro.config.*` file using the `integrations` property:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import vue from '@astrojs/vue';
export default defineConfig({  // ...  integrations: [vue()],});
```

## Getting started <a id="getting-started"></a>
[Section titled “Getting started”](#getting-started)

To use your first Vue component in Astro, head to our [UI framework documentation](/en/guides/framework-components/#using-framework-components). You’ll explore:
- 📦 how framework components are loaded,
- 💧 client-side hydration options, and
- 🤝 opportunities to mix and nest frameworks together

## Troubleshooting <a id="troubleshooting"></a>
[Section titled “Troubleshooting”](#troubleshooting)

For help, check out the `#support` channel on [Discord](https://astro.build/chat). Our friendly Support Squad members are here to help!
You can also check our [Astro Integration Documentation](/en/guides/integrations/) for more on integrations.
## Contributing <a id="contributing"></a>
[Section titled “Contributing”](#contributing)

This package is maintained by Astro’s Core team. You’re welcome to submit an issue or PR!
## Options <a id="options"></a>
[Section titled “Options”](#options)

This integration is powered by `@vitejs/plugin-vue`. To customize the Vue compiler, options can be provided to the integration. See the `@vitejs/plugin-vue` [docs](https://www.npmjs.com/package/@vitejs/plugin-vue) for more details.
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import vue from '@astrojs/vue';
export default defineConfig({  // ...  integrations: [    vue({      template: {        compilerOptions: {          // treat any tag that starts with ion- as custom elements          isCustomElement: (tag) => tag.startsWith('ion-'),        },      },      // ...    }),  ],});
```

### `appEntrypoint` <a id="appentrypoint"></a>
[Section titled “appEntrypoint”](#appentrypoint)

**Type:** `string`

	**Agregado en:**
	`@astrojs/vue@1.2.0`
	
	

You can extend the Vue `app` instance setting the `appEntrypoint` option to a root-relative import specifier (for example, `` appEntrypoint: "/src/pages/_app" ``).
The default export of this file should be a function that accepts a Vue `App` instance prior to rendering, allowing the use of [custom Vue plugins](https://vuejs.org/guide/reusability/plugins.html), `app.use`, and other customizations for advanced use cases.
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import vue from '@astrojs/vue';
export default defineConfig({  // ...  integrations: [vue({ appEntrypoint: '/src/pages/_app' })],});
```

*src/pages/\_app.ts*

```ts
import type { App } from 'vue';import i18nPlugin from 'my-vue-i18n-plugin';
export default (app: App) => {  app.use(i18nPlugin);};
```

### `jsx` <a id="jsx"></a>
[Section titled “jsx”](#jsx)

**Type:** `` boolean | object ``

	**Agregado en:**
	`@astrojs/vue@1.2.0`
	
	

You can use Vue JSX by setting `` jsx: true ``.
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import vue from '@astrojs/vue';
export default defineConfig({  // ...  integrations: [vue({ jsx: true })],});
```

This will enable rendering for both Vue and Vue JSX components. To customize the Vue JSX compiler, pass an options object instead of a boolean. See the `@vitejs/plugin-vue-jsx` [docs](https://www.npmjs.com/package/@vitejs/plugin-vue-jsx) for more details.
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import vue from '@astrojs/vue';
export default defineConfig({  // ...  integrations: [    vue({      jsx: {        // treat any tag that starts with ion- as custom elements        isCustomElement: (tag) => tag.startsWith('ion-'),      },    }),  ],});
```

### `devtools` <a id="devtools"></a>
[Section titled “devtools”](#devtools)

**Type:** `` boolean | object ``

	**Agregado en:**
	`@astrojs/vue@4.2.0`
	
	

You can enable [Vue DevTools](https://devtools-next.vuejs.org/) in development by passing an object with `` devtools: true `` to your `vue()` integration config:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import vue from '@astrojs/vue';
export default defineConfig({  // ...  integrations: [vue({ devtools: true })],});
```

#### Customizing Vue DevTools <a id="customizing-vue-devtools"></a>
[Section titled “Customizing Vue DevTools”](#customizing-vue-devtools)


	**Agregado en:**
	`@astrojs/vue@4.3.0`
For more customization, you can instead pass options that the [Vue DevTools Vite Plugin](https://devtools-next.vuejs.org/guide/vite-plugin#options) supports. (Note: `appendTo` is not supported.)
For example, you can set `launchEditor` to your preferred editor if you are not using Visual Studio Code:
*astro.config.mjs*

```js
import { defineConfig } from "astro/config";import vue from "@astrojs/vue";
export default defineConfig({  // ...  integrations: [    vue({      devtools: { launchEditor: "webstorm" },    }),  ],});
```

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