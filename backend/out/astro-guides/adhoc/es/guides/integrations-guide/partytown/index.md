---
title: '@astrojs/partytown | Docs'
source_url: https://docs.astro.build/es/guides/integrations-guide/partytown
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:37.105904Z'
content_hash: 51f003b3b26ec919c26fd57de91adede5fb6719aaff22511a665ccca7bc2514b
breadcrumbs: []
parent: null
order: 118
license: null
source_type: file
extracted_at: '2026-11-30T21:39:37.105904+00:00'
---

# @astrojs/
					partytown <a id="_top"></a>
v2.1.9
[
					 GitHub
				](https://github.com/withastro/astro/tree/main/packages/integrations/partytown/)
[
					
						
					
					npm
				](https://www.npmjs.com/package/@astrojs/partytown)
[
					 Historial de cambios
				](https://github.com/withastro/astro/tree/main/packages/integrations/partytown/CHANGELOG.md)


	
	Esta página aún no está disponible en tu idioma.
This **[Astro integration](/en/guides/integrations/)** enables [Partytown](https://partytown.qwik.dev/) in your Astro project.
## Why Astro Partytown <a id="why-astro-partytown"></a>
[Section titled “Why Astro Partytown”](#why-astro-partytown)

Partytown is a lazy-loaded library to help relocate resource intensive scripts into a [web worker](https://developer.mozilla.org/en-US/docs/Web/API/Web_Workers_API), and off of the [main thread](https://developer.mozilla.org/en-US/docs/Glossary/Main_thread).
If you’re using third-party scripts for things like analytics or ads, Partytown is a great way to make sure that they don’t slow down your site.
The Astro Partytown integration installs Partytown for you and makes sure it’s enabled on all of your pages.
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
npx astro add partytown
```

*Terminal window*

```sh
pnpm astro add partytown
```

*Terminal window*

```sh
yarn astro add partytown
```

If you run into any issues, [feel free to report them to us on GitHub](https://github.com/withastro/astro/issues) and try the manual installation steps below.
### Manual Install <a id="manual-install"></a>
[Section titled “Manual Install”](#manual-install)

First, install the `@astrojs/partytown` package:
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
npm install @astrojs/partytown
```

*Terminal window*

```sh
pnpm add @astrojs/partytown
```

*Terminal window*

```sh
yarn add @astrojs/partytown
```

Then, apply the integration to your `astro.config.*` file using the `integrations` property:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import partytown from '@astrojs/partytown';
export default defineConfig({  // ...  integrations: [partytown()],});
```

## Usage <a id="usage"></a>
[Section titled “Usage”](#usage)

Partytown should be ready to go with zero config. If you have an existing 3rd party script on your site, try adding the `type="text/partytown"` attribute:
```html
<script type="text/partytown" src="fancy-analytics.js"></script>
```

If you open the “Network” tab from [your browser’s dev tools](https://developer.chrome.com/docs/devtools/open/), you should see the `partytown` proxy intercepting this request.
## Configuration <a id="configuration"></a>
[Section titled “Configuration”](#configuration)

To configure this integration, pass a ‘config’ object to the `partytown()` function call in `astro.config.mjs`.
*astro.config.mjs*

```js
export default defineConfig({  // ...  integrations: [    partytown({      config: {        // options go here      },    }),  ],});
```

This mirrors the [Partytown config object](https://partytown.qwik.dev/configuration/) and all options can be set in `partytown.config`. Some common configuration options for Astro projects are described on this page.
### Enabling debug mode <a id="enabling-debug-mode"></a>
[Section titled “Enabling debug mode”](#enabling-debug-mode)

Partytown ships with a `debug` mode; enable or disable it by passing `true` or `false` to `config.debug`. If [`debug` mode](https://partytown.qwik.dev/debugging) is enabled, it will output detailed logs to the browser console.
If this option isn’t set, `debug` mode will be on by default in [dev](/en/reference/cli-reference/#astro-dev) or [preview](/en/reference/cli-reference/#astro-preview) mode.
*astro.config.mjs*

```js
export default defineConfig({  // ...  integrations: [    partytown({      // Example: Disable debug mode.      config: { debug: false },    }),  ],});
```

### Forwarding variables <a id="forwarding-variables"></a>
[Section titled “Forwarding variables”](#forwarding-variables)

Third-party scripts typically add variables to the `window` object so that you can communicate with them throughout your site. But when a script is loaded in a web-worker, it doesn’t have access to that global `window` object.
To solve this, Partytown can “patch” variables to the global window object and forward them to the appropriate script.
You can specify which variables to forward with the `config.forward` option. [Read more in Partytown’s documentation.](https://partytown.qwik.dev/forwarding-events)
*astro.config.mjs*

```js
export default defineConfig({  // ...  integrations: [    partytown({      // Example: Add dataLayer.push as a forwarding-event.      config: {        forward: ['dataLayer.push'],      },    }),  ],});
```

### Proxying requests <a id="proxying-requests"></a>
[Section titled “Proxying requests”](#proxying-requests)

Some third-party scripts may require [proxying](https://partytown.qwik.dev/proxying-requests/) through `config.resolveUrl()`, which runs inside the service worker. You can set this configuration option to check for a specific URL, and optionally return a proxied URL instead:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import partytown from "@astrojs/partytown";
export default defineConfig({  // ...  integrations: [    partytown({      // Example: proxy Facebook's analytics script      config: {        resolveUrl: (url) => {          const proxyMap = new Map([["connect.facebook.net", "my-proxy.com"]]);          const proxiedHost = proxyMap.get(url.hostname);          if (proxiedHost) url.hostname = proxiedHost;          return url;        },      },    }),  ],});
```

However since the `config` object is serialized when sent to the client, some limitations on functions passed to your configuration apply:
- Functions cannot reference anything outside of the function scope.
- Functions can only be written in JavaScript.

In some advanced use cases, you may need to pass data to this function while initializing Partytown. To do so, you can set `resolveUrl()` on `window.partytown` instead of the integration config:
*Head.astro*

```text
---const proxyMap = {  "connect.facebook.net": "my-proxy.com"};---
<script is:inline set:html={`  window.partytown = {    resolveUrl: (url) => {      const proxyMap = ${JSON.stringify(proxyMap)};      url.hostname = proxyMap[url.hostname] || url.hostname;      return url;    },  };`} />
```

Note that the integration config will override `window.partytown` if you set a property in both.
## Examples <a id="examples"></a>
[Section titled “Examples”](#examples)

- [Browse projects with Astro Partytown on GitHub](https://github.com/search?q=%22%40astrojs%2Fpartytown%22+path%3A**%2Fpackage.json&type=code) for more examples!

## Community Resources <a id="community-resources"></a>
[Section titled “Community Resources”](#community-resources)

- [Implementing Google Tag Manager with Partytown and Astro](https://medium.com/@tagperfect/implementing-google-tag-manager-with-partytown-js-in-astro-my-modest-experience-983388907b35)
- [Optimise Google Analytics using Partytown in Astro](https://ricostacruz.com/posts/google-analytics-in-astro)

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