---
title: '@astrojs/node | Docs'
source_url: https://docs.astro.build/es/guides/integrations-guide/node
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:36.966414Z'
content_hash: ca6fa63c3521fa3b09740aeac157dcde005da6c70521e1377eccf393b5386a23
breadcrumbs: []
parent: null
order: 117
license: null
source_type: file
extracted_at: '2026-11-30T21:39:36.966414+00:00'
---

# @astrojs/
					node <a id="_top"></a>
v11.1.14
[
					 GitHub
				](https://github.com/withastro/astro/tree/main/packages/integrations/node/)
[
					
						
					
					npm
				](https://www.npmjs.com/package/@astrojs/node)
[
					 Historial de cambios
				](https://github.com/withastro/astro/tree/main/packages/integrations/node/CHANGELOG.md)


	
	Esta página aún no está disponible en tu idioma.
This adapter allows Astro to deploy your [on-demand rendered routes and features](/en/guides/on-demand-rendering/) to Node targets, including [server islands](/en/guides/server-islands/), [actions](/en/guides/actions/), and [sessions](/en/guides/sessions/).
If you’re using Astro as a static site builder, you don’t need an adapter.
## Why Astro Node.js <a id="why-astro-nodejs"></a>
[Section titled “Why Astro Node.js”](#why-astro-nodejs)

[Node.js](https://nodejs.org/en/) is a JavaScript runtime for server-side code. @astrojs/node can be used either in standalone mode or as middleware for other http servers, such as [Express](https://expressjs.com/).
## Installation <a id="installation"></a>
[Section titled “Installation”](#installation)

Astro includes an `` astro add `` command to automate the setup of official integrations. If you prefer, you can [install integrations manually](#manual-install) instead.
Add the Node adapter to enable on-demand rendering in your Astro project with the `` astro add `` command.
This will install `@astrojs/node` and make the appropriate changes to your `astro.config.*` file in one step.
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
npx astro add node
```

*Terminal window*

```sh
pnpm astro add node
```

*Terminal window*

```sh
yarn astro add node
```

Now, you can enable [on-demand rendering per page](/en/guides/on-demand-rendering/#enabling-on-demand-rendering), or set your build output configuration to `` output: 'server' `` to [server-render all your pages by default](/en/guides/on-demand-rendering/#server-mode).
### Manual Install <a id="manual-install"></a>
[Section titled “Manual Install”](#manual-install)

First, add the Node adapter to your project’s dependencies using your preferred package manager.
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
npm install @astrojs/node
```

*Terminal window*

```sh
pnpm add @astrojs/node
```

*Terminal window*

```sh
yarn add @astrojs/node
```

Then, add the adapter to your `astro.config.*` file:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import node from '@astrojs/node';
export default defineConfig({  adapter: node({    mode: 'standalone',  }),});
```

## Configuration <a id="configuration"></a>
[Section titled “Configuration”](#configuration)

@astrojs/node can be configured by passing options into the adapter function. The following options are available:
### `mode` <a id="mode"></a>
[Section titled “mode”](#mode)

**Type:** `` 'middleware' | 'standalone' ``
Controls whether the adapter builds to `middleware` or `standalone` mode.
- `middleware` mode allows the built output to be used as middleware for another Node.js server, like Express.js or Fastify.
- `standalone` mode builds a server that automatically starts when the entry module is run. This allows you to more easily deploy your build to a host without needing additional code.

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import node from '@astrojs/node';
export default defineConfig({  adapter: node({    mode: 'middleware',  }),});
```

### `staticHeaders` <a id="staticheaders"></a>
[Section titled “staticHeaders”](#staticheaders)

**Type:** `boolean`   

**Default:** `false`

	**Agregado en:**
	`@astrojs/node@10.0.0`
	
	

If enabled, the adapter will serve the headers of prerendered pages using the `Response` object when provided by Astro features, such as Content Security Policy.
For example, when [Content Security Policy](/en/reference/configuration-reference/#securitycsp) is enabled, `staticHeaders` can be used to add the CSP headers to the `Response` object instead of creating a `<meta>` element:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import node from '@astrojs/node';
export default defineConfig({  security: {    csp: true  },  adapter: node({    mode: 'standalone',    staticHeaders: true,  })});
```

### `experimentalDisableStreaming` <a id="experimentaldisablestreaming"></a>
[Section titled “experimentalDisableStreaming”](#experimentaldisablestreaming)

**Type:** `boolean`   

**Default:** `false`

	**Agregado en:**
	`@astrojs/node@9.3.0`
	
	

Disables Astro’s default [HTML streaming](/en/guides/on-demand-rendering/#html-streaming) for pages rendered on demand.
HTML streaming helps with performance and generally provides a better visitor experience. In most cases, disabling streaming is not recommended.
However, when you need to disable HTML streaming (e.g. your host only supports non-streamed HTML caching at the CDN level), you can opt out of the default behavior:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import node from '@astrojs/node';
export default defineConfig({  adapter: node({    mode: 'standalone',    experimentalDisableStreaming: true,  }),});
```

### `bodySizeLimit` <a id="bodysizelimit"></a>
[Section titled “bodySizeLimit”](#bodysizelimit)

**Type:** `number`   

**Default:** `1073741824` (1 GB)

	**Agregado en:**
	`@astrojs/node@10.0.0`
	
	

Sets the maximum allowed request body size in bytes. When the body of an incoming request exceeds this limit, an error will be thrown when the body is consumed.
Set to `Infinity` or `0` to disable the limit entirely. This may be useful if you need to accept very large request bodies, such as for video uploads.
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import node from '@astrojs/node';
export default defineConfig({  adapter: node({    mode: 'standalone',    bodySizeLimit: 5 * 1024 * 1024 * 1024, // 5 GB  }),});
```

## Usage <a id="usage"></a>
[Section titled “Usage”](#usage)

First, [performing a build](/en/guides/deploy/#building-your-site-locally). Depending on which `mode` selected (see above) follow the appropriate steps below:
### Middleware <a id="middleware"></a>
[Section titled “Middleware”](#middleware)

The server entrypoint is built to `./dist/server/entry.mjs` by default. This module exports a `handler` function that can be used with any framework that supports the Node `request` and `response` objects.
For example, with Express:
*run-server.mjs*

```js
import express from 'express';import { handler as ssrHandler } from './dist/server/entry.mjs';
const app = express();// Change this based on your astro.config.mjs, `base` option.// They should match. The default value is "/".const base = '/';app.use(base, express.static('dist/client/'));app.use(ssrHandler);
app.listen(8080);
```

Or, with Fastify (\>4):
*run-server.mjs*

```js
import Fastify from 'fastify';import fastifyMiddie from '@fastify/middie';import fastifyStatic from '@fastify/static';import { fileURLToPath } from 'node:url';import { handler as ssrHandler } from './dist/server/entry.mjs';
const app = Fastify({ logger: true });
await app  .register(fastifyStatic, {    root: fileURLToPath(new URL('./dist/client', import.meta.url)),  })  .register(fastifyMiddie);app.use(ssrHandler);
app.listen({ port: 8080 });
```

Additionally, you can also pass in an object to be accessed with `Astro.locals` or in Astro middleware:
*run-server.mjs*

```js
import express from 'express';import { handler as ssrHandler } from './dist/server/entry.mjs';
const app = express();app.use(express.static('dist/client/'));app.use((req, res, next) => {  const locals = {    title: 'New title',  };
  ssrHandler(req, res, next, locals);});
app.listen(8080);
```

Note that middleware mode does not do file serving. You’ll need to configure your HTTP framework to do that for you. By default the client assets are written to `./dist/client/`.
### Standalone <a id="standalone"></a>
[Section titled “Standalone”](#standalone)

In standalone mode a server starts when the server entrypoint is run. By default it is built to `./dist/server/entry.mjs`. You can run it with:
*Terminal window*

```sh
node ./dist/server/entry.mjs
```

For standalone mode the server handles file serving in addition to the page and API routes.
#### Custom host and port <a id="custom-host-and-port"></a>
[Section titled “Custom host and port”](#custom-host-and-port)

You can override the host and port the standalone server runs on by passing them as environment variables at runtime:
*Terminal window*

```sh
HOST=0.0.0.0 PORT=4321 node ./dist/server/entry.mjs
```

#### HTTPS <a id="https"></a>
[Section titled “HTTPS”](#https)

By default the standalone server uses HTTP. This works well if you have a proxy server in front of it that does HTTPS. If you need the standalone server to run HTTPS itself you need to provide your SSL key and certificate.
You can pass the path to your key and certification via the environment variables `SERVER_CERT_PATH` and `SERVER_KEY_PATH`. This is how you might pass them in bash:
*Terminal window*

```bash
SERVER_KEY_PATH=./private/key.pem SERVER_CERT_PATH=./private/cert.pem node ./dist/server/entry.mjs
```

#### Assets <a id="assets"></a>
[Section titled “Assets”](#assets)

In standalone mode, assets in your `dist/client/` folder are served via the standalone server. You might be deploying these assets to a CDN, in which case the server will never actually be serving them. But in some cases, such as intranet sites, it’s fine to serve static assets directly from the application server.
Assets in the `dist/client/_astro/` folder are the ones that Astro has built. These assets are all named with a hash and therefore can be given long cache headers. Internally the adapter adds this header for these assets:
```plaintext
Cache-Control: public, max-age=31536000, immutable
```

## Sessions <a id="sessions"></a>
[Section titled “Sessions”](#sessions)

The Astro [Sessions API](/en/guides/sessions/) allows you to easily store user data between requests. This can be used for things like user data and preferences, shopping carts, and authentication credentials. Unlike cookie storage, there are no size limits on the data, and it can be restored on different devices.
Astro uses the local filesystem for session storage when using the Node adapter. If you would prefer to use a different session storage driver, you can specify it in your Astro config. See [the `session` configuration reference](/en/reference/configuration-reference/#sessiondriver) for more details.
If your project does not use sessions, you can set [`` session: false ``](/en/guides/sessions/#disabling-sessions) in your Astro config. The adapter will not configure the filesystem session driver, and the session runtime will be excluded from your server bundle.
## Environment variables <a id="environment-variables"></a>
[Section titled “Environment variables”](#environment-variables)

When using the [`astro:env`](/en/guides/environment-variables/#type-safe-environment-variables) secrets or `process.env` at runtime, neither Astro nor the adapter loads environment variables for you.
Some hosts may expose the environment variables you configure through their dashboard during the build and at runtime. Check your host’s documentation for setting and using environment variables within the specific platform.
When self-hosting, you can load environment variables through CLI commands or configuration files as appropriate:
- 
							[
								
								Inline
							](#tab-panel-2-0)
						
- 
							[
								
								dotenvx
							](#tab-panel-2-1)
						
- 
							[
								
								Docker
							](#tab-panel-2-2)
						

*Terminal window*

```shell
DB_HOST=... DB_PASSWORD=... node ./dist/server/entry.mjs
```

*Terminal window*

```shell
npx @dotenvx/dotenvx run -- node ./dist/server/entry.mjs
```

*Dockerfile*

```docker
FROM node:lts AS runtimeWORKDIR /app
COPY . .
RUN npm installRUN npm run build
ENV DB_HOST=...ENV DB_PASSWORD=...CMD node ./dist/server/entry.mjs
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