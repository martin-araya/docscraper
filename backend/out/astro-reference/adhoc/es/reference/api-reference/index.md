---
title: Astro render context | Docs
source_url: https://docs.astro.build/es/reference/api-reference
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:03.958827Z'
content_hash: 50d38712a3e9403ef1838d953a32512094538cf25eb977078ccc835572f77ec2
breadcrumbs: []
parent: null
order: 1
license: null
source_type: file
extracted_at: '2026-11-30T21:40:03.958827+00:00'
---

# Astro render context <a id="_top"></a>


	
	Esta página aún no está disponible en tu idioma.
When rendering a page, Astro provides a runtime API specific to the current render. This includes useful information such as the current page URL as well as APIs to perform actions like redirecting to another page.
In `.astro` components, this context is available from the `Astro` global object. Endpoint functions are also called with this same context object as their first argument, whose properties mirror the Astro global properties.
Some properties are only available for routes rendered on demand or may have limited functionality on prerendered pages.
The `Astro` global object is available to all `.astro` files. Use the `context` object in [endpoint functions](/en/guides/endpoints/) to serve static or live server endpoints and in [middleware](/en/guides/middleware/) to inject behavior when a page or endpoint is about to be rendered.
## The context object <a id="the-context-object"></a>
[Section titled “The context object”](#the-context-object)

The following properties are available on the `Astro` global (e.g. `Astro.props`, `Astro.redirect()`) and are also available on the context object (e.g. `context.props`, `context.redirect()`) passed to endpoint functions and middleware.
### `props` <a id="props"></a>
[Section titled “props”](#props)

`props` is an object containing any values that have been passed as [component attributes](/en/basics/astro-components/#component-props).
*src/components/Heading.astro*

```text
---const { title, date } = Astro.props;---<div>  <h1>{title}</h1>  <p>{date}</p></div>
```

*src/pages/index.astro*

```text
---import Heading from '../components/Heading.astro';---<Heading title="My First Post" date="09 Aug 2022" />
```
Learn more about how [Markdown and MDX layouts](/en/guides/markdown-content/#frontmatter-layout-property) handle props.

The `props` object also contains any `props` passed from `getStaticPaths()` when rendering static routes.
- 
							[
								
								Astro.props
							](#tab-panel-0-0)
						
- 
							[
								
								context.props
							](#tab-panel-0-1)
						

*src/pages/posts/\[id\].astro*

```text
---export function getStaticPaths() {  return [    { params: { id: '1' }, props: { author: 'Blu' } },    { params: { id: '2' }, props: { author: 'Erika' } },    { params: { id: '3' }, props: { author: 'Matthew' } }  ];}
const { id } = Astro.params;const { author } = Astro.props;---
```

*src/pages/posts/\[id\].json.ts*

```ts
import type { APIContext } from 'astro';
export function getStaticPaths() {  return [    { params: { id: '1' }, props: { author: 'Blu' } },    { params: { id: '2' }, props: { author: 'Erika' } },    { params: { id: '3' }, props: { author: 'Matthew' } }  ];}
export function GET({ props }: APIContext) {  return new Response(    JSON.stringify({ author: props.author }),  );}
```

See also: [Data Passing with `props`](/en/reference/routing-reference/#data-passing-with-props)
### `params` <a id="params"></a>
[Section titled “params”](#params)

`params` is an object containing the values of dynamic route segments matched for a request. Its keys must match the [parameters](/en/guides/routing/#dynamic-routes) in the page or endpoint file path.
In static builds, this will be the `params` returned by `getStaticPaths()` used for prerendering [dynamic routes](/en/guides/routing/#dynamic-routes):
- 
							[
								
								Astro.params
							](#tab-panel-1-0)
						
- 
							[
								
								context.params
							](#tab-panel-1-1)
						

*src/pages/posts/\[id\].astro*

```text
---export function getStaticPaths() {  return [    { params: { id: '1' } },    { params: { id: '2' } },    { params: { id: '3' } }  ];}const { id } = Astro.params;---<h1>{id}</h1>
```

*src/pages/posts/\[id\].json.ts*

```ts
import type { APIContext } from 'astro';
export function getStaticPaths() {  return [    { params: { id: '1' } },    { params: { id: '2' } },    { params: { id: '3' } }  ];}
export function GET({ params }: APIContext) {  return new Response(    JSON.stringify({ id: params.id }),  );}
```

When routes are rendered on demand, `params` can be any value matching the path segments in the dynamic route pattern.
*src/pages/posts/\[id\].astro*

```text
---import { getPost } from '../api';
const post = await getPost(Astro.params.id);
// No posts found with this IDif (!post) {  return Astro.redirect("/404")}---<html>  <h1>{post.name}</h1></html>
```

See also: [`params`](/en/reference/routing-reference/#params)
### `url` <a id="url"></a>
[Section titled “url”](#url)

**Type:** `URL`

	**Agregado en:**
	`astro@1.0.0`
	
	

A normalized [URL](https://developer.mozilla.org/en-US/docs/Web/API/URL) object derived from the current `request.url` value. It is useful for interacting with individual properties of the request URL, like pathname and origin.
Since Astro v6, the pathname may be partially decoded during route normalization. This means `Astro.url.pathname` may differ from `` new URL(Astro.request.url).pathname `` for percent-encoded route segments, and you may need to decode it yourself with [`decodeURI()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/decodeURI).
`url` will be a `localhost` URL in dev mode. When building a site, prerendered routes will receive a URL based on the [`site`](/en/reference/configuration-reference/#site) and [`base`](/en/reference/configuration-reference/#base) options. If `site` is not configured, prerendered pages will receive a `localhost` URL during builds as well.
*src/pages/index.astro*

```text
<h1>The current URL is: {Astro.url}</h1><h1>The current URL pathname is: {Astro.url.pathname}</h1><h1>The current URL origin is: {Astro.url.origin}</h1>
```

You can also use `url` to create new URLs by passing it as an argument to [`` new URL() ``](https://developer.mozilla.org/en-US/docs/Web/API/URL/URL).
*src/pages/index.astro*

```text
---// Example: Construct a canonical URL using your production domainconst canonicalURL = new URL(Astro.url.pathname, Astro.site);// Example: Construct a URL for SEO meta tags using your current domainconst socialImageURL = new URL('/images/preview.png', Astro.url);---<link rel="canonical" href={canonicalURL} /><meta property="og:image" content={socialImageURL} />
```

### `site` <a id="site"></a>
[Section titled “site”](#site)

**Type:** `` URL | undefined ``
`site` returns a `URL` made from `site` in your Astro config. It returns `undefined` if you have not set a value for [`site`](/en/reference/configuration-reference/#site) in your Astro config.
*src/pages/index.astro*

```text
<link    rel="alternate"    type="application/rss+xml"    title="Your Site's Title"    href={new URL("rss.xml", Astro.site)}/>
```

### `clientAddress` <a id="clientaddress"></a>
[Section titled “clientAddress”](#clientaddress)

**Type:** `string`

	**Agregado en:**
	`astro@1.0.0`
	
	

`clientAddress` specifies the [IP address](https://en.wikipedia.org/wiki/IP_address) of the request. This property is only available for routes rendered on demand and cannot be used on prerendered pages.
- 
							[
								
								Astro.clientAddress
							](#tab-panel-2-0)
						
- 
							[
								
								context.clientAddress
							](#tab-panel-2-1)
						

*src/pages/ip-address.astro*

```text
---export const prerender = false; // Not needed in 'server' mode---
<div>Your IP address is: <span class="address">{Astro.clientAddress}</span></div>
```

*src/pages/ip-address.ts*

```ts
export const prerender = false; // Not needed in 'server' modeimport type { APIContext } from 'astro';
export function GET({ clientAddress }: APIContext) {  return new Response(`Your IP address is: ${clientAddress}`);}
```

### `isPrerendered` <a id="isprerendered"></a>
[Section titled “isPrerendered”](#isprerendered)

**Type**: `boolean`

	**Agregado en:**
	`astro@5.0.0`
	
	

A boolean representing whether or not the current page is prerendered.
You can use this property to run conditional logic in middleware, for example, to avoid accessing headers in prerendered pages.
### `generator` <a id="generator"></a>
[Section titled “generator”](#generator)

**Type:** `string`

	**Agregado en:**
	`astro@1.0.0`
	
	

`generator` provides the current version of Astro your project is running. This is a convenient way to add a [`` <meta name="generator"> ``](https://html.spec.whatwg.org/multipage/semantics.html#meta-generator) tag with your current version of Astro. It follows the format `` "Astro v5.x.x" ``.
- 
							[
								
								Astro.generator
							](#tab-panel-3-0)
						
- 
							[
								
								context.generator
							](#tab-panel-3-1)
						

*src/pages/site-info.astro*

```text
<html>  <head>    <meta name="generator" content={Astro.generator} />  </head>  <body>    <footer>      <p>Built with <a href="https://astro.build">{Astro.generator}</a></p>    </footer>  </body></html>
```

*src/pages/site-info.json.ts*

```ts
import type { APIContext } from 'astro';
export function GET({ generator, site }: APIContext) {  const body = JSON.stringify({ generator, site });  return new Response(body);}
```

### `request` <a id="request"></a>
[Section titled “request”](#request)

**Type:** `Request`
`request` is a standard [Request](https://developer.mozilla.org/en-US/docs/Web/API/Request) object. It can be used to get the `url`, `headers`, `method`, and even the body of the request.
- 
							[
								
								Astro.request
							](#tab-panel-4-0)
						
- 
							[
								
								context.request
							](#tab-panel-4-1)
						

*src/pages/index.astro*

```text
<p>Received a {Astro.request.method} request to "{Astro.request.url}".</p><p>Received request headers:</p><p><code>{JSON.stringify(Object.fromEntries(Astro.request.headers))}</code></p>
```

```ts
import type { APIContext } from 'astro';
export function GET({ request }: APIContext) {  return new Response(`Hello ${request.url}`);}
```

### `response` <a id="response"></a>
[Section titled “response”](#response)

**Type:** `` ResponseInit & { readonly headers: Headers } ``
`response` is a standard `ResponseInit` object. It has the following structure.
- `status`: The numeric status code of the response, e.g., `200`.
- `statusText`: The status message associated with the status code, e.g., `'OK'`.
- `headers`: A [`Headers`](https://developer.mozilla.org/en-US/docs/Web/API/Headers) instance that you can use to set the HTTP headers of the response.

`Astro.response` is used to set the `status`, `statusText`, and `headers` for a page’s response.
```text
---import { getPost } from "../api";
const post = await getPost(Astro.params.id);
// No posts found with this IDif (!post) {  Astro.response.status = 404;  Astro.response.statusText = "Not found";}---
```

Or to set a header:
```text
---Astro.response.headers.set('Set-Cookie', 'a=b; Path=/;');---
```

### `redirect()` <a id="redirect"></a>
[Section titled “redirect()”](#redirect)

**Type:** `` (path: string, status?: number) => Response ``

	**Agregado en:**
	`astro@1.5.0`
	
	

`redirect()` returns a [Response](https://developer.mozilla.org/en-US/docs/Web/API/Response) object that allows you to redirect to another page, and optionally provide an [HTTP response status code](https://developer.mozilla.org/en-US/docs/Web/HTTP/Status#redirection_messages) as a second parameter.
A page (and not a child component) must `return` the result of `Astro.redirect()` for the redirect to occur.
For statically-generated routes, this will produce a client redirect using a [`` <meta http-equiv="refresh"> `` tag](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/meta#http-equiv) and does not support status codes.
For on-demand rendered routes, setting a custom status code is supported when redirecting. If not specified, redirects will be served with a `302` status code.
The following example redirects a user to a login page:
- 
							[
								
								Astro.redirect()
							](#tab-panel-5-0)
						
- 
							[
								
								context.redirect()
							](#tab-panel-5-1)
						

*src/pages/account.astro*

```text
---import { isLoggedIn } from '../utils';
const cookie = Astro.request.headers.get('cookie');
// If the user is not logged in, redirect them to the login pageif (!isLoggedIn(cookie)) {  return Astro.redirect('/login');}---
<p>User information</p>
```

```ts
import type { APIContext } from "astro";import { isLoggedIn } from "../utils";
export function GET({ redirect, request }: APIContext) {  const cookie = request.headers.get("cookie");  if (!isLoggedIn(cookie)) {    return redirect("/login", 302);  } else {    // return user information  }}
```

### `rewrite()` <a id="rewrite"></a>
[Section titled “rewrite()”](#rewrite)

**Type:** `` (rewritePayload: string | URL | Request) => Promise<Response> ``

	**Agregado en:**
	`astro@4.13.0`
	
	

`rewrite()` allows you to serve content from a different URL or path without redirecting the browser to a new page.
The method accepts either a string, a `URL`, or a `Request` for the location of the path.
Use a string to provide an explicit path:
- 
							[
								
								Astro.rewrite()
							](#tab-panel-6-0)
						
- 
							[
								
								context.rewrite()
							](#tab-panel-6-1)
						

*src/pages/index.astro*

```text
---return Astro.rewrite("/login")---
```

```ts
import type { APIContext } from 'astro';
export function GET({ rewrite }: APIContext) {  return rewrite('/login');}
```

Use a `URL` type when you need to construct the URL path for the rewrite. The following example renders a page’s parent path by creating a new URL from the relative  `"../"` path:
- 
							[
								
								Astro.rewrite()
							](#tab-panel-7-0)
						
- 
							[
								
								context.rewrite()
							](#tab-panel-7-1)
						

*src/pages/blog/index.astro*

```text
---return Astro.rewrite(new URL("../", Astro.url))---
```

```ts
import type { APIContext } from "astro";
export function GET({ rewrite, url }: APIContext) {  return rewrite(new URL("../", url));}
```

Use a `Request` type for complete control of the `Request` sent to the server for the new path. The following example sends a request to render the parent page while also providing headers:
- 
							[
								
								Astro.rewrite()
							](#tab-panel-8-0)
						
- 
							[
								
								context.rewrite()
							](#tab-panel-8-1)
						

*src/pages/blog/index.astro*

```text
---return Astro.rewrite(new Request(new URL("../", Astro.url), {  headers: {    "x-custom-header": JSON.stringify(Astro.locals.someValue)  }}))---
```

```ts
import type { APIContext } from "astro";
export function GET({ locals, rewrite, url }: APIContext) {  return rewrite(    new Request(new URL("../", url), {      headers: {        "x-custom-header": JSON.stringify(locals.someValue),      },    }),  );}
```

### `originPathname` <a id="originpathname"></a>
[Section titled “originPathname”](#originpathname)

**Type:** `string`

	**Agregado en:**
	`astro@5.0.0`
	
	

`originPathname` defines the original pathname of the request, before rewrites were applied.
- 
							[
								
								Astro.originPathname
							](#tab-panel-9-0)
						
- 
							[
								
								context.originPathname
							](#tab-panel-9-1)
						

*src/pages/404.astro*

```text
<p>The origin path is {Astro.originPathname}</p><p>The rewritten path is {Astro.url.pathname}</p>
```

*src/middleware.ts*

```ts
import { defineMiddleware } from "astro:middleware";import { recordPageVisit } from "./utils/analytics";
export const onRequest = defineMiddleware(async (context, next) => {  // Record the original pathname before any rewrites  recordPageVisit(context.originPathname);  return next();});
```

### `locals` <a id="locals"></a>
[Section titled “locals”](#locals)


	**Agregado en:**
	`astro@2.4.0`
`locals` is an object used to store and access arbitrary information during the lifecycle of a request. `Astro.locals` is an object containing any values from the `context.locals` object set by middleware. Use this to access data returned by middleware in your `.astro` files.
Middleware functions can both read and write the values of `context.locals`:
*src/middleware.ts*

```ts
import type { MiddlewareHandler } from 'astro';
export const onRequest: MiddlewareHandler = ({ locals }, next) => {  if (!locals.title) {    locals.title = "Default Title";  }  return next();}
```

Astro components and API endpoints can read values from `locals` when they render:
- 
							[
								
								Astro.locals
							](#tab-panel-10-0)
						
- 
							[
								
								context.locals
							](#tab-panel-10-1)
						

*src/pages/Orders.astro*

```text
---const title = Astro.locals.title;---<h1>{title}</h1>
```

*src/pages/hello.ts*

```ts
import type { APIContext } from 'astro';
export function GET({ locals }: APIContext) {  return new Response(locals.title); // "Default Title"}
```
Learn more about [storing data in `locals`](/en/guides/middleware/#storing-data-in-contextlocals) while benefiting from [type safety](/en/guides/middleware/#middleware-types) using Astro middleware.

### `preferredLocale` <a id="preferredlocale"></a>
[Section titled “preferredLocale”](#preferredlocale)

**Type:** `` string | undefined ``

	**Agregado en:**
	`astro@3.5.0`
	
	

`preferredLocale` is a computed value to find the best match between your visitor’s browser language preferences and the locales supported by your site.
It is computed by checking the configured locales in your [`i18n.locales`](/en/reference/configuration-reference/#i18nlocales) array and the locales supported by the user’s browser via the header `Accept-Language`. This value is `undefined` if no such match exists.
This property is only available for routes rendered on demand and cannot be used on prerendered, static pages.
### `preferredLocaleList` <a id="preferredlocalelist"></a>
[Section titled “preferredLocaleList”](#preferredlocalelist)

**Type:** `` string[] | undefined ``

	**Agregado en:**
	`astro@3.5.0`
	
	

`preferredLocaleList` represents the array of all locales that are both requested by the browser and supported by your website. This produces a list of all compatible languages between your site and your visitor.
If none of the browser’s requested languages are found in your locales array, then the value is `[]`. This occurs when you do not support any of your visitor’s preferred locales.
If the browser does not specify any preferred languages, then this value will be [`i18n.locales`](/en/reference/configuration-reference/#i18nlocales): all of your supported locales will be considered equally preferred by a visitor with no preferences.
This property is only available for routes rendered on demand and cannot be used on prerendered, static pages.
### `currentLocale` <a id="currentlocale"></a>
[Section titled “currentLocale”](#currentlocale)

**Type:** `` string | undefined ``

	**Agregado en:**
	`astro@3.5.6`
	
	

The locale computed from the current URL, using the syntax specified in your `locales` configuration. If the URL does not contain a `/[locale]/` prefix, then the value will default to [`i18n.defaultLocale`](/en/reference/configuration-reference/#i18ndefaultlocale).
### `getActionResult()` <a id="getactionresult"></a>
[Section titled “getActionResult()”](#getactionresult)

**Type:** `` (action: TAction) => ActionReturnType<TAction> | undefined ``

	**Agregado en:**
	`astro@4.15.0`
	
	

`getActionResult()` is a function that returns the result of an [Action](/en/guides/actions/) submission. This accepts an action function as an argument (e.g. `actions.logout`) and returns a `data` or `error` object when a submission is received. Otherwise, it will return `undefined`.
*src/pages/index.astro*

```text
---import { actions } from 'astro:actions';
const result = Astro.getActionResult(actions.logout);---
<form action={actions.logout}>  <button type="submit">Log out</button></form>{result?.error && <p>Failed to log out. Please try again.</p>}
```

### `callAction()` <a id="callaction"></a>
[Section titled “callAction()”](#callaction)


	**Agregado en:**
	`astro@4.15.0`
`callAction()` is a function used to call an Action handler directly from your Astro component. This function accepts an Action function as the first argument (e.g. `actions.logout`) and any input that action receives as the second argument. It returns the result of the action as a promise.
*src/pages/index.astro*

```text
---import { actions } from 'astro:actions';
const { data, error } = await Astro.callAction(actions.logout, { userId: '123' });---
```

### `routePattern` <a id="routepattern"></a>
[Section titled “routePattern”](#routepattern)

**Type**: `string`

	**Agregado en:**
	`astro@5.0.0`
	
	

The route pattern responsible for generating the current page or route. In file-based routing, this resembles the file path in your project used to create the route. When integrations create routes for your project, `context.routePattern` is identical to the value for `injectRoute.pattern`.
The value will start with a leading slash and look similar to the path of a page component relative to your `src/pages/` folder without a file extension.
For example, the file `src/pages/en/blog/[slug].astro` will return `/en/blog/[slug]` for `routePattern`. Every page on your site generated by that file (e.g. `/en/blog/post-1/`, `/en/blog/post-2/`, etc.) shares the same value for `routePattern`. In the case of `index.*` routes, the route pattern will not include the word “index.” For example, `src/pages/index.astro` will return `/`.
You can use this property to understand which route is rendering your component. This allows you to target or analyze similarly-generated page URLs together. For example, you can use it to conditionally render certain information, or collect metrics about which routes are slower.
### `cookies` <a id="cookies"></a>
[Section titled “cookies”](#cookies)

**Type:** `AstroCookies`

	**Agregado en:**
	`astro@1.4.0`
	
	

`cookies` contains utilities for reading and manipulating cookies for [routes rendered on demand](/en/guides/on-demand-rendering/).
#### Cookie utilities <a id="cookie-utilities"></a>
[Section titled “Cookie utilities”](#cookie-utilities)

##### `cookies.get()` <a id="cookiesget"></a>
[Section titled “cookies.get()”](#cookiesget)

**Type:** `` (key: string, options?: AstroCookieGetOptions) => AstroCookie | undefined ``
Gets the cookie as an [`AstroCookie`](#astrocookie-type) object, which contains the `value` and utility functions for converting the cookie to non-string types.
##### `cookies.has()` <a id="cookieshas"></a>
[Section titled “cookies.has()”](#cookieshas)

**Type:** `` (key: string, options?: AstroCookieGetOptions) => boolean ``
Whether this cookie exists. If the cookie has been set via `Astro.cookies.set()` this will return true, otherwise, it will check cookies in the `Astro.request`.
##### `cookies.set()` <a id="cookiesset"></a>
[Section titled “cookies.set()”](#cookiesset)

**Type:** `` (key: string, value: string | object, options?: AstroCookieSetOptions) => void ``
Sets the cookie `key` to the given value. This will attempt to convert the cookie value to a string. Options provide ways to set [cookie features](https://www.npmjs.com/package/cookie#options-1), such as the `maxAge` or `httpOnly`.
##### `cookies.delete()` <a id="cookiesdelete"></a>
[Section titled “cookies.delete()”](#cookiesdelete)

**Type:** `` (key: string, options?: AstroCookieDeleteOptions) => void ``
Invalidates a cookie by setting the expiration date in the past (0 in Unix time).
Once a cookie is “deleted” (expired), `Astro.cookies.has()` will return `false` and `Astro.cookies.get()` will return an [`AstroCookie`](#astrocookie-type) with a `value` of `undefined`. Options available when deleting a cookie are: `domain`, `path`, `httpOnly`, `sameSite`, and `secure`.
##### `cookies.merge()` <a id="cookiesmerge"></a>
[Section titled “cookies.merge()”](#cookiesmerge)

**Type:** `` (cookies: AstroCookies) => void ``
Merges a new `AstroCookies` instance into the current instance. Any new cookies will be added to the current instance and any cookies with the same name will overwrite existing values.
##### `cookies.headers()` <a id="cookiesheaders"></a>
[Section titled “cookies.headers()”](#cookiesheaders)

**Type:** `` () => Iterator<string> ``
Gets the header values for `Set-Cookie` that will be sent out with the response.
##### `cookies.consume()` <a id="cookiesconsume"></a>
[Section titled “cookies.consume()”](#cookiesconsume)

**Type:** `` () => Iterator<string> ``

	**Agregado en:**
	`astro@6.3.0`
	
	

Marks the cookies as consumed and returns the `Set-Cookie` header values, similar to [`cookies.headers()`](#cookiesheaders). After calling `consume()`, any subsequent calls to `cookies.set()` will log a warning, since the cookie headers have already been sent to the browser. This is used internally by adapters to ensure cookies are only serialized once into the response.
#### `AstroCookie` Type <a id="astrocookie-type"></a>
[Section titled “AstroCookie Type”](#astrocookie-type)

The type returned from getting a cookie via `Astro.cookies.get()`. It has the following properties:
##### `AstroCookie.value` <a id="astrocookievalue"></a>
[Section titled “AstroCookie.value”](#astrocookievalue)

**Type:** `string`
The raw string value of the cookie.
##### `AstroCookie.json()` <a id="astrocookiejson"></a>
[Section titled “AstroCookie.json()”](#astrocookiejson)

**Type:** `` () => Record<string, any> ``
Parses the cookie value via `JSON.parse()`, returning an object. Throws if the cookie value is not valid JSON.
##### `AstroCookie.number()` <a id="astrocookienumber"></a>
[Section titled “AstroCookie.number()”](#astrocookienumber)

**Type:** `` () => number ``
Parses the cookie value as a Number. Returns NaN if not a valid number.
##### `AstroCookie.boolean()` <a id="astrocookieboolean"></a>
[Section titled “AstroCookie.boolean()”](#astrocookieboolean)

**Type:** `` () => boolean ``
Converts the cookie value to a boolean.
#### `AstroCookieGetOptions` <a id="astrocookiegetoptions"></a>
[Section titled “AstroCookieGetOptions”](#astrocookiegetoptions)


	**Agregado en:**
	`astro@4.1.0`
The `AstroCookieGetOption` interface allows you to specify options when you get a cookie.
##### `AstroCookieGetOptions.decode()` <a id="astrocookiegetoptionsdecode"></a>
[Section titled “AstroCookieGetOptions.decode()”](#astrocookiegetoptionsdecode)

**Type:** `` (value: string) => string ``
Allows customization of how a cookie is deserialized into a value.
#### `AstroCookieSetOptions` <a id="astrocookiesetoptions"></a>
[Section titled “AstroCookieSetOptions”](#astrocookiesetoptions)


	**Agregado en:**
	`astro@4.1.0`
`AstroCookieSetOptions` is an object that can be passed to `Astro.cookies.set()` when setting a cookie to customize how the cookie is serialized.
##### `AstroCookieSetOptions.domain` <a id="astrocookiesetoptionsdomain"></a>
[Section titled “AstroCookieSetOptions.domain”](#astrocookiesetoptionsdomain)

**Type:** `string`
Specifies the domain. If no domain is set, most clients will interpret to apply to the current domain.
##### `AstroCookieSetOptions.expires` <a id="astrocookiesetoptionsexpires"></a>
[Section titled “AstroCookieSetOptions.expires”](#astrocookiesetoptionsexpires)

**Type:** `Date`
Specifies the date on which the cookie will expire.
##### `AstroCookieSetOptions.httpOnly` <a id="astrocookiesetoptionshttponly"></a>
[Section titled “AstroCookieSetOptions.httpOnly”](#astrocookiesetoptionshttponly)

**Type:** `boolean`
If true, the cookie will not be accessible client-side.
##### `AstroCookieSetOptions.maxAge` <a id="astrocookiesetoptionsmaxage"></a>
[Section titled “AstroCookieSetOptions.maxAge”](#astrocookiesetoptionsmaxage)

**Type:** `number`
Specifies a number, in seconds, for which the cookie is valid.
##### `AstroCookieSetOptions.path` <a id="astrocookiesetoptionspath"></a>
[Section titled “AstroCookieSetOptions.path”](#astrocookiesetoptionspath)

**Type:** `string`
Specifies a subpath of the domain in which the cookie is applied.
##### `AstroCookieSetOptions.partitioned` <a id="astrocookiesetoptionspartitioned"></a>
[Section titled “AstroCookieSetOptions.partitioned”](#astrocookiesetoptionspartitioned)

**Type:** `boolean`

	**Agregado en:**
	`astro@5.17.0`
	
	

If true, the cookie is a [partitioned cookie](https://developer.mozilla.org/en-US/docs/Web/Privacy/Guides/Privacy_sandbox/Partitioned_cookies). Partitioned cookies can only be read within the context of the top-level site on which they were set, which allows cross-site tracking to be blocked while still enabling legitimate uses of third-party cookies.
Partitioned cookies must be set with `` secure: true ``.
##### `AstroCookieSetOptions.sameSite` <a id="astrocookiesetoptionssamesite"></a>
[Section titled “AstroCookieSetOptions.sameSite”](#astrocookiesetoptionssamesite)

**Type:** `` boolean | 'lax' | 'none' | 'strict' ``
Specifies the value of the [SameSite](https://datatracker.ietf.org/doc/html/draft-ietf-httpbis-rfc6265bis-09#section-5.4.7) cookie header.
##### `AstroCookieSetOptions.secure` <a id="astrocookiesetoptionssecure"></a>
[Section titled “AstroCookieSetOptions.secure”](#astrocookiesetoptionssecure)

**Type:** `boolean`
If true, the cookie is only set on https sites.
##### `AstroCookieSetOptions.encode()` <a id="astrocookiesetoptionsencode"></a>
[Section titled “AstroCookieSetOptions.encode()”](#astrocookiesetoptionsencode)

**Type:** `` (value: string) => string ``
Allows customizing how the cookie is serialized.
### `session` <a id="session"></a>
[Section titled “session”](#session)

**Type:** `` AstroSession | undefined ``

	**Agregado en:**
	`astro@5.7.0`
	
	

`session` is an object that allows data to be stored between requests for [routes rendered on demand](/en/guides/on-demand-rendering/). It is associated with a cookie that contains the session ID only: the data itself is not stored in the cookie.
The session is created when first used, and the session cookie is automatically set. The `session` object is `undefined` and will log an error when used in the following cases: no session storage has been configured, [sessions are disabled](/en/guides/sessions/#disabling-sessions), or the current route is prerendered.
See [the session guide](/en/guides/sessions/) for more information on how to use sessions in your Astro project.
#### `session.get()` <a id="sessionget"></a>
[Section titled “session.get()”](#sessionget)

**Type**: `` (key: string) => Promise<any> ``
Returns the value of the given key in the session. If the key does not exist, it returns `undefined`.
- 
							[
								
								Astro.session
							](#tab-panel-11-0)
						
- 
							[
								
								context.session
							](#tab-panel-11-1)
						

*src/components/Cart.astro*

```text
---const cart = await Astro.session?.get('cart');---<button>🛒 {cart?.length}</button>
```

*src/pages/api/cart.ts*

```ts
import type { APIContext } from "astro";
export async function GET({ session }: APIContext) {  const cart = await session?.get("cart");  return Response.json({ cart });}
```

#### `session.set()` <a id="sessionset"></a>
[Section titled “session.set()”](#sessionset)

**Type**: `` (key: string, value: any, options?: { ttl: number }) => void ``
Sets the value of the given key in the session. The value can be any serializable type. This method is synchronous and the value is immediately available for retrieval, but it is not saved to the backend until the end of the request. The `ttl` option sets the value’s expiration time, in seconds.
- 
							[
								
								Astro.session
							](#tab-panel-12-0)
						
- 
							[
								
								context.session
							](#tab-panel-12-1)
						

*src/pages/products/\[slug\].astro*

```text
---const { slug } = Astro.params;Astro.session?.set('lastViewedProduct', slug);---
```

*src/pages/api/add-to-cart.ts*

```ts
import type { APIContext } from "astro";
export async function POST({ session, request }: APIContext) {  const cart = (await session?.get("cart")) ?? [];  const newItem = await request.json();  cart.push(newItem);  // Save the updated cart to the session  session?.set("cart", cart);  return Response.json({ cart });}
```

#### `session.regenerate()` <a id="sessionregenerate"></a>
[Section titled “session.regenerate()”](#sessionregenerate)

**Type**: `` () => void ``
Regenerates the session ID. Call this when a user logs in or escalates their privileges, to prevent session fixation attacks.
- 
							[
								
								Astro.session
							](#tab-panel-13-0)
						
- 
							[
								
								context.session
							](#tab-panel-13-1)
						

*src/pages/welcome.astro*

```text
---Astro.session?.regenerate();---
```

*src/pages/api/login.ts*

```ts
import type { APIContext } from "astro";import { doLogin } from "../../lib/auth";
export async function POST({ session }: APIContext) {  // Authenticate the user...  doLogin();  // Regenerate the session ID to prevent session fixation attacks  session?.regenerate();  return Response.json({ success: true });}
```

#### `session.destroy()` <a id="sessiondestroy"></a>
[Section titled “session.destroy()”](#sessiondestroy)

**Type**: `` () => void ``
Destroys the session, deleting the cookie and the object from the backend. Call this when a user logs out or their session is otherwise invalidated.
- 
							[
								
								Astro.session
							](#tab-panel-14-0)
						
- 
							[
								
								context.session
							](#tab-panel-14-1)
						

*src/pages/logout.astro*

```text
---Astro.session?.destroy();return Astro.redirect('/login');---
```

*src/pages/api/logout.ts*

```ts
import type { APIContext } from "astro";
export async function POST({ session }: APIContext) {  session?.destroy();  return Response.json({ success: true });}
```

#### `session.load()` <a id="sessionload"></a>
[Section titled “session.load()”](#sessionload)

**Type**: `` (id: string) => Promise<void> ``
Loads a session by ID. In normal use, a session is loaded automatically from the request cookie. Use this method to load a session from a different ID. This is useful if you are handling the session ID yourself, or if you want to keep track of a session without using cookies.
- 
							[
								
								Astro.session
							](#tab-panel-15-0)
						
- 
							[
								
								context.session
							](#tab-panel-15-1)
						

*src/pages/cart.astro*

```text
---// Load the session from a header instead of cookiesconst sessionId = Astro.request.headers.get("x-session-id");await Astro.session?.load(sessionId ?? "fallback-session-id");const cart = await Astro.session?.get("cart");---
<h1>Your cart</h1><ul>  {cart?.map((item: any) => <li>{item.name}</li>)}</ul>
```

*src/pages/api/load-session.ts*

```ts
import type { APIRoute } from "astro";
export const GET: APIRoute = async ({ session, request }) => {  // Load the session from a header instead of cookies  const sessionId = request.headers.get("x-session-id");  await session?.load(sessionId ?? "fallback-session-id");  const cart = await session?.get("cart");  return Response.json({ cart });};
```

### `csp` <a id="csp"></a>
[Section titled “csp”](#csp)

**Type**: `` object | undefined ``

	**Agregado en:**
	`astro@6.0.0`
	
	

Astro’s CSP runtime APIs enable support for [Content Security Policy (CSP)](https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CSP) to help minimize certain types of security threats by controlling which resources a document is allowed to load. This provides additional protection against [cross-site scripting (XSS)](https://developer.mozilla.org/en-US/docs/Glossary/Cross-site_scripting) attacks.
You can customize the `<meta>` element per page from the `Astro` global inside `.astro` components, or the `APIContext` type in endpoints and middleware.
When resources are inserted multiple times or from multiple sources (e.g. defined in your [`csp` config](/en/reference/configuration-reference/#securitycsp) and added using the following CSP runtime APIs, Astro will merge and deduplicate all resources to create your `<meta>` element.
#### `csp.insertDirective()` <a id="cspinsertdirective"></a>
[Section titled “csp.insertDirective()”](#cspinsertdirective)

**Type:** `` (directive: CspDirective) => void ``

	**Agregado en:**
	`astro@6.0.0`
	
	

Adds a single directive to the current page. You can call this method multiple times to add additional directives.
*src/pages/index.astro*

```text
---Astro.csp?.insertDirective("default-src 'self'");Astro.csp?.insertDirective("img-src 'self' https://images.cdn.example.com");---
```

After the build, the `<meta>` element for this individual page will incorporate your additional directives alongside the existing `script-src` and `style-src` directives:
```html
<metahttp-equiv="content-security-policy"content="  default-src 'self';  img-src 'self' https://images.cdn.example.com;  script-src 'self' 'sha256-somehash';  style-src 'self' 'sha256-somehash';  ">
```

#### `csp.insertStyleResource()` <a id="cspinsertstyleresource"></a>
[Section titled “csp.insertStyleResource()”](#cspinsertstyleresource)

**Type:** `` (resource: string | { resource: string; kind: 'element' | 'attribute' | 'default' }) => void ``

	**Agregado en:**
	`astro@6.0.0`
	
	

Inserts a new resource to be used for the `style-src` directive.
*src/pages/index.astro*

```text
---Astro.csp?.insertStyleResource("https://styles.cdn.example.com");---
```

After the build, the `<meta>` element for this individual page will add your source to the default `style-src` directive:
```html
<metahttp-equiv="content-security-policy"content="  script-src 'self' 'sha256-somehash';  style-src https://styles.cdn.example.com 'sha256-somehash';  ">
```


	**Agregado en:**
	`astro@7.1.0`
You can also scope a source to a more specific directive by passing an object with a `kind` property. Use `'element'` for `style-src-elem`, `'attribute'` for `style-src-attr`, or `'default'` (the same as a bare string) for `style-src`.
*src/pages/index.astro*

```text
---Astro.csp?.insertStyleResource({ resource: "'unsafe-inline'", kind: "attribute" });---
```

After the build, the `<meta>` element for this individual page will add your source to the `style-src-attr` directive, which applies only to inline `style` attributes:
```html
<metahttp-equiv="content-security-policy"content="  script-src 'self';  style-src 'self';  style-src-attr 'unsafe-inline';  ">
```

#### `csp.insertStyleHash()` <a id="cspinsertstylehash"></a>
[Section titled “csp.insertStyleHash()”](#cspinsertstylehash)

**Type:** `` (hash: CspHash | { hash: CspHash; kind: 'element' | 'attribute' | 'default' }) => void ``

	**Agregado en:**
	`astro@6.0.0`
	
	

Adds a new hash to the `style-src` directive.
*src/pages/index.astro*

```text
---Astro.csp?.insertStyleHash("sha512-styleHash");---
```

After the build, the `<meta>` element for this individual page will add your hash to the default `style-src` directive:
```html
<metahttp-equiv="content-security-policy"content="  script-src 'self' 'sha256-somehash';  style-src 'self' 'sha256-somehash' 'sha512-styleHash';  ">
```


	**Agregado en:**
	`astro@7.1.0`
You can also scope a hash to a more specific directive by passing an object with a `kind` property. Use `'element'` for `style-src-elem`, `'attribute'` for `style-src-attr`, or `'default'` (the same as a bare hash) for `style-src`.
*src/pages/index.astro*

```text
---Astro.csp?.insertStyleHash({ hash: "sha512-styleHash", kind: "element" });---
```

After the build, the `<meta>` element for this individual page will add your hash to the `style-src-elem` directive. Astro’s automatically generated style hashes also move there, since `style-src-elem` takes precedence over `style-src` for `<style>` and `<link>` elements:
```html
<metahttp-equiv="content-security-policy"content="  script-src 'self' 'sha256-somehash';  style-src 'self';  style-src-elem 'self' 'sha256-somehash' 'sha512-styleHash';  ">
```

#### `csp.insertScriptResource()` <a id="cspinsertscriptresource"></a>
[Section titled “csp.insertScriptResource()”](#cspinsertscriptresource)

**Type:** `` (resource: string | { resource: string; kind: 'element' | 'attribute' | 'default' }) => void ``

	**Agregado en:**
	`astro@6.0.0`
	
	

Inserts a new valid source to be used for the `script-src` directive.
*src/pages/index.astro*

```text
---Astro.csp?.insertScriptResource("https://scripts.cdn.example.com");---
```

After the build, the `<meta>` element for this individual page will add your source to the default `script-src` directive:
```html
<metahttp-equiv="content-security-policy"content="  script-src https://scripts.cdn.example.com 'sha256-somehash';  style-src 'self' 'sha256-somehash';  ">
```


	**Agregado en:**
	`astro@7.1.0`
You can also scope a source to a more specific directive by passing an object with a `kind` property. Use `'element'` for `script-src-elem`, `'attribute'` for `script-src-attr`, or `'default'` (the same as a bare string) for `script-src`.
*src/pages/index.astro*

```text
---Astro.csp?.insertScriptResource({ resource: "https://scripts.cdn.example.com", kind: "element" });---
```

After the build, the `<meta>` element for this individual page will add your source to the `script-src-elem` directive, which governs `<script>` elements:
```html
<metahttp-equiv="content-security-policy"content="  script-src 'self';  script-src-elem https://scripts.cdn.example.com;  style-src 'self';  ">
```

#### `csp.insertScriptHash()` <a id="cspinsertscripthash"></a>
[Section titled “csp.insertScriptHash()”](#cspinsertscripthash)

**Type:** `` (hash: CspHash | { hash: CspHash; kind: 'element' | 'attribute' | 'default' }) => void ``

	**Agregado en:**
	`astro@6.0.0`
	
	

Adds a new hash to the `script-src` directive.
*src/pages/index.astro*

```text
---Astro.csp?.insertScriptHash("sha512-scriptHash");---
```

After the build, the `<meta>` element for this individual page will add your hash to the default `script-src` directive:
```html
<metahttp-equiv="content-security-policy"content="  script-src 'self' 'sha256-somehash' 'sha512-scriptHash';  style-src 'self' 'sha256-somehash';  ">
```


	**Agregado en:**
	`astro@7.1.0`
You can also scope a hash to a more specific directive by passing an object with a `kind` property. Use `'element'` for `script-src-elem`, `'attribute'` for `script-src-attr`, or `'default'` (the same as a bare hash) for `script-src`.
*src/pages/index.astro*

```text
---Astro.csp?.insertScriptHash({ hash: "sha512-scriptHash", kind: "element" });---
```

After the build, the `<meta>` element for this individual page will add your hash to the `script-src-elem` directive. Astro’s automatically generated script hashes also move there, since `script-src-elem` takes precedence over `script-src` for `<script>` elements:
```html
<metahttp-equiv="content-security-policy"content="  script-src 'self';  script-src-elem 'self' 'sha256-somehash' 'sha512-scriptHash';  style-src 'self' 'sha256-somehash';  ">
```

### `cache` <a id="cache"></a>
[Section titled “cache”](#cache)

**Type**: `` object | undefined ``

	**Agregado en:**
	`astro@7.0.0`
	
	

Contains utilities for managing caching behavior for [on-demand rendered](/en/guides/on-demand-rendering/) pages and endpoints.
See the [caching guide](/en/guides/caching/) for more information on how to use caching in your Astro project.
#### `cache.enabled` <a id="cacheenabled"></a>
[Section titled “cache.enabled”](#cacheenabled)

**Type:** `boolean`
Whether caching is active. Returns `false` when no cache provider is configured or in development mode. Returns `true` when a cache provider is configured and the app is running in production.
#### `cache.set()` <a id="cacheset"></a>
[Section titled “cache.set()”](#cacheset)

**Type:** `` (options: CacheOptions | false) => void ``
Sets cache options for the current request. Pass `false` to opt out of caching.
#### `cache.options` <a id="cacheoptions"></a>
[Section titled “cache.options”](#cacheoptions)

**Type:** `Readonly<CacheOptions>`
Provides a read-only snapshot of the current accumulated cache options, including all merged `maxAge`, `swr`, `etag`, `lastModified`, and `tags` values.
#### `cache.tags` <a id="cachetags"></a>
[Section titled “cache.tags”](#cachetags)

**Type:** `string[]`
Provides a read-only array of all accumulated cache tags.
#### `cache.invalidate()` <a id="cacheinvalidate"></a>
[Section titled “cache.invalidate()”](#cacheinvalidate)

**Type:** `` (options: InvalidateOptions) => Promise<void> ``
Purges cached entries. Requires a configured cache provider.
### `logger` <a id="logger"></a>
[Section titled “logger”](#logger)

**Type**: [`AstroRuntimeLogger`](/en/reference/logger-reference/#astroruntimelogger)

	**Agregado en:**
	`astro@7.0.0`
	
	

An object that allows you to add additional logs during the rendering of a page. This is particularly useful with [on-demand routes](/en/guides/on-demand-rendering/) and when connecting log aggregation services (e.g. Kibana, Grafana, Loki).
#### `logger.error()` <a id="loggererror"></a>
[Section titled “logger.error()”](#loggererror)

**Type**: `` (msg: string) => void ``

	**Agregado en:**
	`astro@7.0.0`
	
	

Emits a message with `error` level.
*src/pages/index.astro*

```text
---Astro.logger.error("Can't find the checkout ID.");---
```

#### `logger.warn()` <a id="loggerwarn"></a>
[Section titled “logger.warn()”](#loggerwarn)

**Type**: `` (msg: string) => void ``

	**Agregado en:**
	`astro@7.0.0`
	
	

Emits a message with `warn` level.
*src/pages/index.astro*

```text
---Astro.logger.warn("Can't find the checkout ID.");---
```

#### `logger.info()` <a id="loggerinfo"></a>
[Section titled “logger.info()”](#loggerinfo)

**Type**: `` (msg: string) => void ``

	**Agregado en:**
	`astro@7.0.0`
	
	

Emits a message with `info` level.
*src/pages/index.astro*

```text
---Astro.logger.info("Can't find the checkout ID.");---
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