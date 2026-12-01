---
title: Adapter Server Entrypoint API Reference | Docs
source_url: https://docs.astro.build/es/reference/modules/astro-app
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:39:53.188703Z'
content_hash: 01a81c7f79d53dc21cd1c757e3b228dd6213427540a84b09925e62246872745a
breadcrumbs: []
parent: null
order: 177
license: null
source_type: file
extracted_at: '2026-11-30T21:39:53.188703+00:00'
---

# Adapter Server Entrypoint API Reference <a id="_top"></a>


	
	Esta página aún no está disponible en tu idioma.
This module helps adapter authors [build a server entrypoint](/en/reference/adapter-reference/#building-a-server-entrypoint) while supporting pages rendered in development mode or that have been prebuilt through `` astro build ``.
`astro/app` is used internally for [Astro’s official server adapters](/en/guides/on-demand-rendering/#server-adapters), and is also publicly available for you to build a custom adapter for your specific runtime or deploy host.
Astro uses the standard [`Request`](https://developer.mozilla.org/en-US/docs/Web/API/Request) and [`Response`](https://developer.mozilla.org/en-US/docs/Web/API/Response) objects. Hosts using a different API for requests/responses should convert to these types in their adapter. For example, Astro exposes [helpers to work with NodeJS](#imports-from-astroappnode).
## Imports from `astro/app/entrypoint` <a id="imports-from-astroappentrypoint"></a>
[Section titled “Imports from astro/app/entrypoint”](#imports-from-astroappentrypoint)

The following helpers are imported from the `entrypoint` directory in the app module:
```js
import {  createApp} from "astro/app/entrypoint";
```

### `createApp()` <a id="createapp"></a>
[Section titled “createApp()”](#createapp)

**Type:** `` (options?: { streaming: boolean }) => App ``

	**Agregado en:**
	`astro@6.0.0`
	
	

Returns an [`App` instance](#the-app-instance) that includes methods to work with standard Request and Response objects when [building an adapter’s server entrypoint](/en/reference/adapter-reference/#building-a-server-entrypoint).
```js
import { createApp } from "astro/app/entrypoint";
const app = createApp();
addEventListener("fetch", (event) => {  if (event instanceof FetchEvent) {    event.respondWith(app.render(event.request));  }});
```

#### Options <a id="options"></a>
[Section titled “Options”](#options)

The `createApp()` function accepts the following options.
##### `options.streaming` <a id="optionsstreaming"></a>
[Section titled “options.streaming”](#optionsstreaming)

**Type:** `boolean`  

**Default:** `true`
Defines whether HTML streaming is enabled. In most cases, disabling streaming is not recommended as it improves performance and generally provides a better visitor experience.
HTML streaming breaks a document into chunks to send over the network and render on the page in order. This normally results in visitors seeing your HTML as fast as possible, but factors such as network conditions and waiting for data fetches can block page rendering.
However, when you need to disable HTML streaming (e.g. your host only supports non-streamed HTML caching at the CDN level), you can opt out of the default behavior by passing `` streaming: false `` to `createApp()`:
```ts
import { createApp } from 'astro/app/entrypoint'
const app = createApp({ streaming: false })
```

#### The `App` instance <a id="the-app-instance"></a>
[Section titled “The App instance”](#the-app-instance)

The `createApp()` function returns a class instance with the following methods.
##### `app.render()` <a id="apprender"></a>
[Section titled “app.render()”](#apprender)

**Type:** `` (request: Request, options?: RenderOptions) => Promise<Response> ``
Calls the Astro page that matches the [`Request`](https://developer.mozilla.org/en-US/docs/Web/API/Request), renders it, and returns a promise to a [`Response`](https://developer.mozilla.org/en-US/docs/Web/API/Response) object. This also works for [API routes](/en/guides/endpoints/#server-endpoints-api-routes) that do not render pages.
```ts
import { createApp } from "astro/app/entrypoint";
const app = createApp();
export const handle = async (request: Request) => {  const response = await app.render(request);  return response;};
```

##### `app.match()` <a id="appmatch"></a>
[Section titled “app.match()”](#appmatch)

**Type:** `` (request: Request, allowPrerenderedRoutes = false) => RouteData | undefined ``
Determines whether a request is matched by the Astro app’s routing rules.
```ts
import { createApp } from "astro/app/entrypoint";
const app = createApp();
export const handle = async (request: Request) => {  if (app.match(request)) {    const response = await app.render(request);    return response;  } else {    return new Response("Not Found", { status: 404 });  }};
```

You can usually call `app.render(request)` without using `.match` because Astro handles 404s if you provide a `404.astro` file. Use `app.match(request)` if you want to handle 404s in a different way.
By default, prerendered routes aren’t returned, even if they are matched. You can change this behavior by using `true` as the second argument.
##### `app.adapterLogger` <a id="appadapterlogger"></a>
[Section titled “app.adapterLogger”](#appadapterlogger)

**Type:** [AstroIntegrationLogger](/en/reference/integrations-reference/#astrointegrationlogger)

	**Agregado en:**
	`astro@v6.2.0`
	
	

Returns an [instance of the Astro logger](/en/reference/integrations-reference/#astrointegrationlogger) available to the adapter’s runtime environment.
```ts
import { createApp } from "astro/app/entrypoint";
const app = createApp();
export const handle = async () => {  try {    /* Some logic that can throw */  } catch {    app.adapterLogger.error("Your custom error message using Astro logger.");  }};
```

##### `app.getAllowedDomains()` <a id="appgetalloweddomains"></a>
[Section titled “app.getAllowedDomains()”](#appgetalloweddomains)

**Type:** `` () => Partial<RemotePattern>[] | undefined ``

	**Agregado en:**
	`astro@5.14.2`
	
	

Returns a list of permitted host patterns for incoming requests when using on-demand rendering [as configured in `security.allowedDomains`](/en/reference/configuration-reference/#securityalloweddomains).
##### `app.removeBase()` <a id="appremovebase"></a>
[Section titled “app.removeBase()”](#appremovebase)

**Type:** `` (pathname: string) => string ``

	**Agregado en:**
	`astro@1.6.4`
	
	

Removes the base from the given path. This is useful when you need to look up assets from the filesystem.
##### `app.setCookieHeaders()` <a id="appsetcookieheaders"></a>
[Section titled “app.setCookieHeaders()”](#appsetcookieheaders)

**Type:** `` (response: Response) => Generator<string, string[], any> ``

	**Agregado en:**
	`astro@1.4.0`
	
	

Returns a generator that yields individual cookie header values from a `Response` object. This is used to properly handle multiple cookies that may have been set during request processing.
The following example appends a `Set-Cookie` header for each header obtained from a response:
```ts
import { createApp } from "astro/app/entrypoint";
const app = createApp();
export const handle = async (request: Request) => {  const response = await app.render(request);  for (const setCookieHeader of app.setCookieHeaders(response)) {    response.headers.append("Set-Cookie", setCookieHeader);  }  return response;};
```

## Imports from `astro/app/node` <a id="imports-from-astroappnode"></a>
[Section titled “Imports from astro/app/node”](#imports-from-astroappnode)

The following helpers are imported from the `node` directory in the app module:
```js
import {  createRequest,  writeResponse} from "astro/app/node";
```

This module is used in conjunction with [the methods provided by `createApp()`](#createapp) to convert a [NodeJS `IncomingMessage`](https://nodejs.org/api/http.html#class-httpincomingmessage) into a web-standard `Request` and stream a web-standard `Response` into a [NodeJS `ServerResponse`](https://nodejs.org/api/http.html#class-httpserverresponse).
### `createRequest()` <a id="createrequest"></a>
[Section titled “createRequest()”](#createrequest)

**Type:** `` (req: NodeRequest, options?: { skipBody?: boolean; allowedDomains?: Partial<RemotePattern>[]; }) => Request ``

	**Agregado en:**
	`astro@6.0.0`
	
	

Converts a NodeJS `IncomingMessage` into a standard `Request` object. An optional object can be passed as a second argument to further control how the request is created. This is useful if you want to ignore the body (defaults to `false`) or pass the configured [`allowedDomains`](/en/reference/configuration-reference/#securityalloweddomains) to the request.
The following example creates a `Request` and passes it to [`app.render()`](#apprender):
```js
import { createApp } from "astro/app/entrypoint";import { createRequest } from "astro/app/node";import { createServer } from "node:http";
const app = createApp();
const server = createServer(async (req, res) => {  const request = createRequest(req);  const response = await app.render(request);});
```

### `writeResponse()` <a id="writeresponse"></a>
[Section titled “writeResponse()”](#writeresponse)

**Type:** `` (source: Response, destination: ServerResponse) => Promise<ServerResponse<IncomingMessage> | undefined> ``

	**Agregado en:**
	`astro@6.0.0`
	
	

Streams a web-standard `Response` into a NodeJS server response. This function takes a `Response` object and the initial `ServerResponse` before returning a promise of a `ServerResponse` object.
The following example creates a `Request`, passes it to [`app.render()`](#apprender), and writes the response:
```js
import { createApp } from "astro/app/entrypoint";import { createRequest, writeResponse } from "astro/app/node";import { createServer } from "node:http";
const app = createApp();
const server = createServer(async (req, res) => {  const request = createRequest(req);  const response = await app.render(request);  await writeResponse(response, res);});
```

## `astro/app` types <a id="astroapp-types"></a>
[Section titled “astro/app types”](#astroapp-types)

The following types are imported from the app module:
```ts
import type {  RenderOptions,} from "astro/app";
```

### `RenderOptions` <a id="renderoptions"></a>
[Section titled “RenderOptions”](#renderoptions)

**Type:** `` {addCookieHeader?: boolean; clientAddress?: string; locals?: object; prerenderedErrorPageFetch?: (url: ErrorPagePath) => Promise<Response>; waitUntil?: (promise: Promise<unknown>) => void; routeData?: RouteData;} ``
Describes the options for controlling the routes rendering.
#### `RenderOptions.addCookieHeader` <a id="renderoptionsaddcookieheader"></a>
[Section titled “RenderOptions.addCookieHeader”](#renderoptionsaddcookieheader)

**Type:** `boolean`  

**Default:** `false`
Whether or not to automatically add all cookies written by [`Astro.cookie.set()`](/en/reference/api-reference/#cookiesset) to the response headers.
When set to `true`, they will be added to the `Set-Cookie` header of the response as comma-separated key-value pairs. You can use the standard `response.headers.getSetCookie()` API to read them individually.
```ts
import { createApp } from "astro/app/entrypoint";
const app = createApp();
export const handle = async (request: Request) => {  const response = await app.render(request, { addCookieHeader: true });  return response;};
```

#### `RenderOptions.clientAddress` <a id="renderoptionsclientaddress"></a>
[Section titled “RenderOptions.clientAddress”](#renderoptionsclientaddress)

**Type:** `string`  

**Default:** `request[Symbol.for("astro.clientAddress")]`
The client IP address that will be made available as [`Astro.clientAddress`](/en/reference/api-reference/#clientaddress) in pages, and as `ctx.clientAddress` in API routes and middleware.
The example below reads the `x-forwarded-for` header and passes it as `clientAddress`. This value becomes available to the user as `Astro.clientAddress`.
```ts
import { createApp } from "astro/app/entrypoint";
const app = createApp();
export const handle = async (request: Request) => {  const clientAddress = request.headers.get("x-forwarded-for") ?? undefined;  const response = await app.render(request, { clientAddress });  return response;};
```

#### `RenderOptions.locals` <a id="renderoptionslocals"></a>
[Section titled “RenderOptions.locals”](#renderoptionslocals)

**Type:** `object`
The [`context.locals` object](/en/reference/api-reference/#locals) used to store and access information during the lifecycle of a request.
The example below reads a header named `x-private-header`, attempts to parse it as an object, and passes it to `locals`, which can then be passed to any [middleware function](/en/guides/middleware/).
```ts
import { createApp } from "astro/app/entrypoint";
const app = createApp();
export const handle = async (request: Request) => {  const privateHeader = request.headers.get("x-private-header");  let locals = {};  try {    if (privateHeader) {      locals = JSON.parse(privateHeader);    }  } finally {    const response = await app.render(request, { locals });    return response;  }};
```

#### `RenderOptions.prerenderedErrorPageFetch()` <a id="renderoptionsprerenderederrorpagefetch"></a>
[Section titled “RenderOptions.prerenderedErrorPageFetch()”](#renderoptionsprerenderederrorpagefetch)

**Type:** `` (url: ErrorPagePath) => Promise<Response> ``  

**Default:** `fetch`

	**Agregado en:**
	`astro@5.6.0`
	
	

A function that allows you to provide custom implementations for fetching prerendered error pages.
This is used to override the default `fetch()` behavior, for example, when `fetch()` is unavailable or when you cannot call the server from itself.
The following example reads `500.html` and `404.html` from disk instead of performing an HTTP call:
```ts
import { createApp } from "astro/app/entrypoint";import fs from "node:fs";
const app = createApp();
export const handle = async (request: Request) => {  return app.render(request, {    prerenderedErrorPageFetch: async (url: string): Promise<Response> => {      if (url.includes("/500")) {        const content = await fs.promises.readFile("500.html", "utf-8");        return new Response(content, {          status: 500,          headers: { "Content-Type": "text/html" },        });      }
      const content = await fs.promises.readFile("404.html", "utf-8");      return new Response(content, {        status: 404,        headers: { "Content-Type": "text/html" },      });    },  });};
```

If not provided, Astro will fallback to its default behavior for fetching error pages.
#### `RenderOptions.waitUntil()` <a id="renderoptionswaituntil"></a>
[Section titled “RenderOptions.waitUntil()”](#renderoptionswaituntil)

**Type:** `` (promise: Promise<unknown>) => void ``

	**Agregado en:**
	`astro@6.2.0`
	
	

An optional runtime hook for background work after the response is sent.
Adapters can pass this through to let runtime cache providers schedule work such as cache writes or stale-while-revalidate without blocking the response path.
The following example forwards a runtime’s `waitUntil()` implementation to [`app.render()`](#apprender) in an [adapter server entrypoint](/en/reference/adapter-reference/#building-a-server-entrypoint):
```ts
import { createApp } from "astro/app/entrypoint";
// Context is provided by the runtime. This is a minimal example of what it can look like.type Context = {  waitUntil(promise: Promise<any>): void;};
const app = createApp();
export async function handler(request: Request, context: Context) {  return app.render(request, {    waitUntil: context.waitUntil.bind(context),  });}
```

#### `RenderOptions.routeData` <a id="renderoptionsroutedata"></a>
[Section titled “RenderOptions.routeData”](#renderoptionsroutedata)

**Type:** [`RouteData`](/en/reference/integrations-reference/#routedata)  

**Default:** `app.match(request)`
Defines the information about a route. This is useful when you already know the route to render. Doing so will bypass the internal call to [`app.match()`](#appmatch) to determine the route to render.
```ts
import { createApp } from "astro/app/entrypoint";
const app = createApp();
export async function handler(request: Request) {  const routeData = app.match(request);  if (routeData) {    return app.render(request, { routeData });  } else {    /* adapter-specific 404 response */    return new Response("Not Found", { status: 404 });  }}
```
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