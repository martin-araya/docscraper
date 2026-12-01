---
title: Endpoints | Docs
source_url: https://docs.astro.build/es/guides/endpoints
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:41.334781Z'
content_hash: 3aee3b0eea2562d90f58eb91dd60d126a637a247bdf4fcfb5607c38585ce38d6
breadcrumbs: []
parent: null
order: 103
license: null
source_type: file
extracted_at: '2026-11-30T21:39:41.334781+00:00'
---

# Endpoints <a id="_top"></a>


	
	Esta página aún no está disponible en tu idioma.
Astro lets you create custom endpoints to serve any kind of data. You can use this to generate images, expose an RSS document, or use them as API Routes to build a full API for your site.
In statically-generated sites, your custom endpoints are called at build time to produce static files. If you opt in to [SSR](/en/guides/on-demand-rendering/) mode, custom endpoints turn into live server endpoints that are called on request. Static and SSR endpoints are defined similarly, but SSR endpoints support additional features.
## Static File Endpoints <a id="static-file-endpoints"></a>
[Section titled “Static File Endpoints”](#static-file-endpoints)

To create a custom endpoint, add a `.js` or `.ts` file to the `/pages` directory. The `.js` or `.ts` extension will be removed during the build process, so the name of the file should include the extension of the data you want to create. For example, `src/pages/data.json.ts` will build a `/data.json` endpoint.
Endpoints export a `GET` function (optionally `async`) that receives a [context object](/en/reference/api-reference/) with properties similar to the `Astro` global. Here, it returns a [`Response`](https://developer.mozilla.org/en-US/docs/Web/API/Response) object with a `name` and `url`, and Astro will call this at build time and use the contents of the body to generate the file.
*src/pages/builtwith.json.ts*

```ts
// Outputs: /builtwith.jsonexport function GET({ params, request }) {  return new Response(    JSON.stringify({      name: "Astro",      url: "https://astro.build/",    }),  );}
```

Since Astro v3.0, the returned `Response` object doesn’t have to include the `encoding` property anymore. For example, to produce a binary `.png` image:
*src/pages/astro-logo.png.ts*

```ts
export async function GET({ params, request }) {  const response = await fetch(    "https://docs.astro.build/assets/full-logo-light.png",  );
  return new Response(await response.arrayBuffer());}
```

You can also get type safety in your endpoint functions using the `APIRoute` type with the `satisfies` operator:
```ts
import type { APIRoute } from "astro";
export const GET = (async ({ params, request }) => { /* ... */ }) satisfies APIRoute;
```

Note that endpoints whose URLs include a file extension (e.g. `src/pages/sitemap.xml.ts`) can only be accessed without a trailing slash (e.g. `/sitemap.xml`), regardless of your [`build.trailingSlash`](/en/reference/configuration-reference/#trailingslash) configuration.
### `params` and Dynamic routing <a id="params-and-dynamic-routing"></a>
[Section titled “params and Dynamic routing”](#params-and-dynamic-routing)

Endpoints support the same [dynamic routing](/en/guides/routing/#dynamic-routes) features that pages do. Name your file with a bracketed parameter name and export a [`getStaticPaths()` function](/en/reference/routing-reference/#getstaticpaths). Then, you can access the parameter using the `params` property passed to the endpoint function:
*src/pages/api/\[id\].json.ts*

```ts
import type { APIRoute } from "astro";
const usernames = ["Sarah", "Chris", "Yan", "Elian"];
export const GET = (({ params, request }) => {  const id = Number(params.id);
  return new Response(    JSON.stringify({      name: usernames[id],    }),  );}) satisfies APIRoute;
export function getStaticPaths() {  return [    { params: { id: "0" } },    { params: { id: "1" } },    { params: { id: "2" } },    { params: { id: "3" } },  ];}
```

This will generate four JSON endpoints at build time: `/api/0.json`, `/api/1.json`, `/api/2.json` and `/api/3.json`. Dynamic routing with endpoints works the same as it does with pages. In static mode, you can [pass props to the endpoint using `getStaticPaths()`](/en/reference/routing-reference/#data-passing-with-props). However, with on-demand rendering, since the endpoint is a function and not a component, passing props is not supported.
### `request` <a id="request"></a>
[Section titled “request”](#request)

All endpoints receive a `request` property, but in static mode, you only have access to `request.url`. This returns the full URL of the current endpoint and works the same as [Astro.request.url](/en/reference/api-reference/#request) does for pages.
*src/pages/request-path.json.ts*

```ts
import type { APIRoute } from "astro";
export const GET = (({ params, request }) => {  return new Response(    JSON.stringify({      path: new URL(request.url).pathname,    }),  );}) satisfies APIRoute;
```

## Server Endpoints (API Routes) <a id="server-endpoints-api-routes"></a>
[Section titled “Server Endpoints (API Routes)”](#server-endpoints-api-routes)

Everything described in the static file endpoints section can also be used in SSR mode: files can export a `GET` function which receives a [context object](/en/reference/api-reference/) with properties similar to the `Astro` global.
But, unlike in `static` mode, when you enable on-demand rendering for a route, the endpoint will be built when it is requested. This unlocks new features that are unavailable at build time, and allows you to build API routes that listen for requests and securely execute code on the server at runtime.
Your routes will be rendered on demand by default in `server` mode. In `static` mode, you must opt out of prerendering for each custom endpoint with `` export const prerender = false ``.
![](/houston_chef.webp)
**Receta relacionada:**
[
					Call endpoints from the server (EN)
				](/en/recipes/call-endpoints/)
Server endpoints can access `params` without exporting `getStaticPaths`, and they can return a `Response` object, allowing you to set status codes and headers:
*src/pages/\[id\].json.js*

```js
import type { APIRoute } from "astro";import { getProduct } from "../db";
export const GET = (async ({ params }) => {  const id = params.id;  const product = await getProduct(id);
  if (!product) {    return new Response(null, {      status: 404,      statusText: "Not found",    });  }
  return new Response(JSON.stringify(product), {    status: 200,    headers: {      "Content-Type": "application/json",    },  });}) satisfies APIRoute;
```

This will respond to any request that matches the dynamic route. For example, if we navigate to `/helmet.json`, `params.id` will be set to `helmet`. If `helmet` exists in the mock product database, the endpoint will use a `Response` object to respond with JSON and return a successful [HTTP status code](https://developer.mozilla.org/en-US/docs/Web/API/Response/status). If not, it will use a `Response` object to respond with a `404`.
In SSR mode, certain providers require the `Content-Type` header to return an image. In this case, use a `Response` object to specify a `headers` property. For example, to produce a binary `.png` image:
*src/pages/astro-logo.png.ts*

```ts
import type { APIRoute } from "astro";
export const GET = (async ({ params, request }) => {  const response = await fetch(    "https://docs.astro.build/assets/full-logo-light.png",  );  const buffer = Buffer.from(await response.arrayBuffer()); // requires `@types/node` in your dependencies for type safety
  return new Response(buffer, {    headers: { "Content-Type": "image/png" },  });}) satisfies APIRoute;
```

### HTTP methods <a id="http-methods"></a>
[Section titled “HTTP methods”](#http-methods)

In addition to the `GET` function, you can export a function with the name of any [HTTP method](https://developer.mozilla.org/en-US/docs/Web/HTTP/Methods). When a request comes in, Astro will check the method and call the corresponding function.
You can also export an `ALL` function to match any method that doesn’t have a corresponding exported function. If there is a request with no matching method, it will redirect to your site’s [404 page](/en/basics/astro-pages/#custom-404-error-page).
*src/pages/methods.json.ts*

```ts
import type { APIRoute } from "astro";
export const GET = (({ params, request }) => {  return new Response(    JSON.stringify({      message: "This was a GET!",    }),  );}) satisfies APIRoute;
export const POST = (({ request }) => {  return new Response(    JSON.stringify({      message: "This was a POST!",    }),  );}) satisfies APIRoute;
export const DELETE = (({ request }) => {  return new Response(    JSON.stringify({      message: "This was a DELETE!",    }),  );}) satisfies APIRoute;
export const ALL = (({ request }) => {  return new Response(    JSON.stringify({      message: `This was a ${request.method}!`,    }),  );}) satisfies APIRoute;
```

If you define a `GET` function but no `HEAD` function, Astro will automatically handle `HEAD` requests by calling the `GET` function and stripping the body from the response.
![](/houston_chef.webp)
**Recetas relacionadas**
- 
						[
							Verify a Captcha (EN)
						](/en/recipes/captcha/)
					
- 
						[
							Build forms with API routes (EN)
						](/en/recipes/build-forms-api/)
					

### `request` <a id="request-1"></a>
[Section titled “request”](#request-1)

In SSR mode, the `request` property returns a fully usable [`Request`](https://developer.mozilla.org/en-US/docs/Web/API/Request) object that refers to the current request. This allows you to accept data and check headers:
*src/pages/test-post.json.ts*

```ts
import type { APIRoute } from "astro";
export const POST = (async ({ request }) => {  if (request.headers.get("Content-Type") === "application/json") {    const body = await request.json();    const name = body.name;
    return new Response(      JSON.stringify({        message: "Your name was: " + name,      }),      {        status: 200,      },    );  }
  return new Response(null, { status: 400 });}) satisfies APIRoute;
```

### Redirects <a id="redirects"></a>
[Section titled “Redirects”](#redirects)

The endpoint context exports a `redirect()` utility similar to `Astro.redirect`:
*src/pages/links/\[id\].js*

```js
import type { APIRoute } from "astro";import { getLinkUrl } from "../db";
export const GET = (async ({ params, redirect }) => {  const { id } = params;  const link = await getLinkUrl(id);
  if (!link) {    return new Response(null, {      status: 404,      statusText: "Not found",    });  }
  return redirect(link, 307);}) satisfies APIRoute;
```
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