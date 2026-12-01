---
title: Astro Cache Provider API | Docs
source_url: https://docs.astro.build/es/reference/cache-provider-reference
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:00.286734Z'
content_hash: 66eb48aab20123724f75577db22371c6cf2474d0d463549caedb5ac8493295c7
breadcrumbs: []
parent: null
order: 3
license: null
source_type: file
extracted_at: '2026-11-30T21:40:00.286734+00:00'
---

# Astro Cache Provider API <a id="_top"></a>


	
	Esta página aún no está disponible en tu idioma.

	**Agregado en:**
	`astro@7.0.0`
Astro Cache Provider API allows you to configure and manage [route caching](/en/guides/caching/) behavior. This API includes built-in support for an in-memory cache provider and the ability to create custom providers for various caching strategies and runtimes.
## What is a cache provider? <a id="what-is-a-cache-provider"></a>
[Section titled “What is a cache provider?”](#what-is-a-cache-provider)

Cache behavior is determined by the configured **cache provider**. Providers fall into two categories:
### CDN providers <a id="cdn-providers"></a>
[Section titled “CDN providers”](#cdn-providers)

CDN providers translate cache directives into response headers (e.g. `CDN-Cache-Control`, `Cache-Tag`) and rely on a CDN or reverse proxy to handle caching. These internal headers are stripped before the response reaches the client.
A CDN provider implements `setHeaders()` to produce the appropriate headers.
### Runtime providers <a id="runtime-providers"></a>
[Section titled “Runtime providers”](#runtime-providers)

Runtime providers implement `onRequest()` to intercept requests and cache responses in-process. They add an `X-Astro-Cache` response header for observability:
- **`HIT`**: response served from cache
- **`MISS`**: response rendered fresh and stored in cache
- **`STALE`**: stale response served while revalidating in the background

## Built-in memory cache provider <a id="built-in-memory-cache-provider"></a>
[Section titled “Built-in memory cache provider”](#built-in-memory-cache-provider)

Astro includes a built-in in-memory LRU runtime cache provider suitable for single-instance deployments. Import `memoryCache()` from `astro/config`:
*astro.config.mjs*

```js
import { defineConfig, memoryCache } from 'astro/config';
export default defineConfig({  cache: {    provider: memoryCache({ max: 500 }),  },});
```

### `memoryCache()` options <a id="memorycache-options"></a>
[Section titled “memoryCache() options”](#memorycache-options)

**Type:** `` { max?: number; query?: object } ``  

**Default:** `` { max: 1000 } ``
Configures the in-memory cache provider.
#### `max` <a id="max"></a>
[Section titled “max”](#max)

**Type:** `number`  

**Default:** `1000`
Defines the maximum number of entries to keep in cache. When the cache exceeds this limit, the least recently used entry is evicted.
#### `query` <a id="query"></a>
[Section titled “query”](#query)

**Type:** `` { sort?: boolean; include?: string[]; exclude?: string[]; } ``
Controls how query parameters are handled in cache keys.
##### `query.sort` <a id="querysort"></a>
[Section titled “query.sort”](#querysort)

**Type:** `boolean`  

**Default:** `true`
Determines whether query parameters should be sorted alphabetically. This is useful when parameter order is significant and to ensure that their order does not affect the cache key.
Set to `false` to disable sorting and cache URLs with different query parameter orders separately.
##### `query.exclude` <a id="queryexclude"></a>
[Section titled “query.exclude”](#queryexclude)

**Type:** `string[]`  

**Default:** `` ['utm_*', 'fbclid', 'gclid', 'gbraid', 'wbraid', 'dclid', 'msclkid', 'twclid', 'li_fat_id', 'mc_cid', 'mc_eid', '_ga', '_gl', '_hsenc', '_hsmi', '_ke', 'oly_anon_id', 'oly_enc_id', 'rb_clickid', 's_cid', 'vero_id', 'wickedid', 'yclid', '__s', 'ref'] ``
Lists the query parameters to exclude from the cache key. This supports glob wildcards (e.g. `"utm_*"`) and, by default, excludes common tracking and analytics parameters.
Set to `[]` to include all query parameters in the cache key:
*astro.config.mjs*

```js
memoryCache({  query: { exclude: [] },});
```

An error is thrown if used together with [`include`](#queryinclude).
##### `query.include` <a id="queryinclude"></a>
[Section titled “query.include”](#queryinclude)

**Type:** `string[]`
Lists the query parameter names to include in the cache key. When set, all other parameters are ignored, including default tracking parameter exclusions.
The following example only uses `page` and `sort` parameters in the cache key, ignoring all others:
*astro.config.mjs*

```js
memoryCache({  query: { include: ['page', 'sort'] },});
```

An error is thrown if used together with [`exclude`](#queryexclude).
### Cache key behavior <a id="cache-key-behavior"></a>
[Section titled “Cache key behavior”](#cache-key-behavior)

The memory provider automatically normalizes cache keys for better hit rates:
- **Query parameter sorting**: Parameters are sorted alphabetically, so `/page?b=2&a=1` and `/page?a=1&b=2` resolve to the same cache entry.
- **Tracking parameter exclusion**: Common analytics and tracking parameters (e.g. `utm_source`, `fbclid`, `gclid`) are excluded from the cache key by default. This prevents cache fragmentation from marketing links without affecting your page content.
- **Vary header support**: When a response includes a [`Vary`](https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Vary) header, the memory provider uses the specified request header values to create separate cache entries for each variant. For example, a response with `` Vary: Accept-Language `` will cache different versions for different languages.

## Writing a custom cache provider <a id="writing-a-custom-cache-provider"></a>
[Section titled “Writing a custom cache provider”](#writing-a-custom-cache-provider)

A cache provider has two parts:
1. **The runtime module** — A file that **default-exports** a `CacheProviderFactory` function. This module is bundled into your SSR output, so it must be runtime-agnostic: avoid Node.js built-in modules (e.g. `node:fs`, `node:path`) unless your target runtime supports them.
2. **The config helper** — A function exported for users to call in `astro.config.mjs`. It returns a [`CacheProviderConfig` object](#cacheproviderconfig) that tells Astro where to find the runtime module and what options to pass it. This is the same pattern used by the built-in [`memoryCache()` provider](#built-in-memory-cache-provider).

The following example shows a config helper that accepts typed options and points to a runtime module:
*my-provider/config.ts*

```ts
import type { CacheProviderConfig } from 'astro';
interface MyProviderOptions {  apiKey: string;  region?: string;}
export function myCache(options: MyProviderOptions): CacheProviderConfig {  return {    entrypoint: 'my-provider/runtime', // resolved from the project root    config: options, // passed to the factory at runtime  };}
```

The config helper is then called in the Astro config:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import { myCache } from 'my-provider/config';
export default defineConfig({  cache: {    provider: myCache({ apiKey: '...' }),  },});
```

The runtime module default-exports a factory that receives the serialized `config` and returns a [`CacheProvider`](#cacheprovider):
*my-provider/runtime.ts*

```ts
import type { CacheProviderFactory } from 'astro';
const factory: CacheProviderFactory = (config) => {  return {    name: 'my-cache-provider',
    // CDN-style: translate cache options into response headers    setHeaders(options) {      const headers = new Headers();      if (options.maxAge !== undefined) {        let value = `max-age=${options.maxAge}`;        if (options.swr !== undefined) {          value += `, stale-while-revalidate=${options.swr}`;        }        headers.set('CDN-Cache-Control', value);      }      if (options.tags?.length) {        headers.set('Cache-Tag', options.tags.join(','));      }      return headers;    },
    // Runtime-style: intercept requests (optional)    async onRequest(context, next) {      // Check cache, call next(), store response...      return next();    },
    // Handle invalidation requests    async invalidate(options) {      // Purge by tags or path...    },  };};
export default factory;
```

When writing a CDN provider, Astro provides [shared utilities](#cache-provider-utilities) for building cache-control headers and path-based invalidation tags.
## Cache provider utilities <a id="cache-provider-utilities"></a>
[Section titled “Cache provider utilities”](#cache-provider-utilities)

Astro exports shared helpers for CDN provider authors from `astro/cache/provider-utils`. These are the same helpers used by the first-party Netlify, Vercel, and Cloudflare providers.
```ts
import {  buildCacheControlDirectives,  pathTag,  setConditionalHeaders,  collectInvalidationTags,  normalizeTags,} from 'astro/cache/provider-utils';
```

### `buildCacheControlDirectives()` <a id="buildcachecontroldirectives"></a>
[Section titled “buildCacheControlDirectives()”](#buildcachecontroldirectives)

**Type:** `` (options: CacheOptions, extraDirectives?: string[]) => string | undefined ``
Builds a cache-control directive string (e.g. `` "public, max-age=300, stale-while-revalidate=60" ``) from `CacheOptions`, without a header name so each provider can apply its own (such as `Netlify-CDN-Cache-Control` or `Cloudflare-CDN-Cache-Control`). Pass `extraDirectives` to prepend platform directives such as `public` or `durable`. Returns `undefined` when there are no caching directives.
### `pathTag()` <a id="pathtag"></a>
[Section titled “pathTag()”](#pathtag)

**Type:** `` (path: string) => string ``
Generates a cache tag for a given path (`astro-path:{path}`). Used to support [`` invalidate({ path }) ``](/en/reference/api-reference/#cacheinvalidate) on platforms that only offer tag-based purging.
### `setConditionalHeaders()` <a id="setconditionalheaders"></a>
[Section titled “setConditionalHeaders()”](#setconditionalheaders)

**Type:** `` (headers: Headers, options: CacheOptions) => void ``
Sets `Last-Modified` and `ETag` headers on a `Headers` object from the corresponding `CacheOptions` values.
### `collectInvalidationTags()` <a id="collectinvalidationtags"></a>
[Section titled “collectInvalidationTags()”](#collectinvalidationtags)

**Type:** `` (options: InvalidateOptions) => string[] ``
Collects all tags needed to invalidate the given options, including the path tag when `options.path` is set. Used by providers that implement path invalidation via tags rather than native path purge.
### `normalizeTags()` <a id="normalizetags"></a>
[Section titled “normalizeTags()”](#normalizetags)

**Type:** `` (tags: string | string[] | undefined) => string[] ``
Normalizes a tag value to a flat string array.
## Cache provider types reference <a id="cache-provider-types-reference"></a>
[Section titled “Cache provider types reference”](#cache-provider-types-reference)

The following types can be imported from the `astro` module:
```ts
import type {  CacheOptions,  CacheProvider,  CacheProviderConfig,  CacheProviderFactory,  InvalidateOptions,} from "astro";
```

### `CacheOptions` <a id="cacheoptions"></a>
[Section titled “CacheOptions”](#cacheoptions)

Describes the options passed to a cache provider.
Learn how to [use cache options](/en/guides/caching/#setting-cache-options) to control caching behavior.
#### `CacheOptions.maxAge` <a id="cacheoptionsmaxage"></a>
[Section titled “CacheOptions.maxAge”](#cacheoptionsmaxage)

**Type:** `number`
Defines the time in seconds the response is considered fresh.
#### `CacheOptions.swr` <a id="cacheoptionsswr"></a>
[Section titled “CacheOptions.swr”](#cacheoptionsswr)

**Type:** `number`
Specifies the stale-while-revalidate window in seconds. Stale content is served while a fresh response is generated in the background.
#### `CacheOptions.tags` <a id="cacheoptionstags"></a>
[Section titled “CacheOptions.tags”](#cacheoptionstags)

**Type:** `string[]`
A list of cache tags for targeted invalidation. Tags accumulate across multiple [`cache.set()`](/en/reference/api-reference/#cacheset) calls.
#### `CacheOptions.lastModified` <a id="cacheoptionslastmodified"></a>
[Section titled “CacheOptions.lastModified”](#cacheoptionslastmodified)

**Type:** `Date`
Indicates the most recent modification date. When multiple calls to [`cache.set()`](/en/reference/api-reference/#cacheset) provide `lastModified`, the call providing the most recent date takes precedence.
#### `CacheOptions.etag` <a id="cacheoptionsetag"></a>
[Section titled “CacheOptions.etag”](#cacheoptionsetag)

**Type:** `string`
Specifies the entity tag for conditional requests.
### `CacheProvider` <a id="cacheprovider"></a>
[Section titled “CacheProvider”](#cacheprovider)

Describes a provider used for caching. This requires the `name` and `invalidate()` properties and accepts optional properties.
#### `CacheProvider.name` <a id="cacheprovidername"></a>
[Section titled “CacheProvider.name”](#cacheprovidername)

**Type:** `string`
A unique name for the provider, used in logs and for identification.
#### `CacheProvider.setHeaders()` <a id="cacheprovidersetheaders"></a>
[Section titled “CacheProvider.setHeaders()”](#cacheprovidersetheaders)

**Type:** `` (options: CacheOptions, request: Request) => Headers ``
Translates cache options into response headers. This is called after the response is rendered but before it is sent to the client. These headers are stripped from the final response.
The incoming `request` is passed as a second argument so a provider can read the URL or request headers. This can be useful to auto-tag responses with their pathname for path-based invalidation.
#### `CacheProvider.onRequest()` <a id="cacheprovideronrequest"></a>
[Section titled “CacheProvider.onRequest()”](#cacheprovideronrequest)

**Type:** `` (context: { request: Request; url: URL; waitUntil?: (promise: Promise<unknown>) => void; logger: AstroRuntimeLogger }, next: MiddlewareNext) => Promise<Response> ``
An optional hook that intercepts a request before Astro generates the matching route. It receives a `context` object as its first argument and a callback to call the `next()` middleware in the chain.
The `context` contains the following properties:
- `request`: the incoming [`Request`](https://developer.mozilla.org/en-US/docs/Web/API/Request) object.
- `url`: a normalized [URL](https://developer.mozilla.org/en-US/docs/Web/API/URL) derived from the request.
- `waitUntil()`: when available in the runtime, a function to define background work, such as revalidating a stale cache entry.
- `logger`: since Astro v7.3.0, a [`logger`](/en/reference/api-reference/#logger) instance that respects the [configured logging destination](/en/reference/configuration-reference/#logger-options)

The following example implements a minimal `onRequest()` hook that logs each URL added to the cache:
*my-provider/runtime.ts*

```ts
import type { CacheProviderFactory } from 'astro';
const factory: CacheProviderFactory = (config) => {  const cache = new Map();  return {    name: 'my-cache-provider',    async onRequest({ request, url, waitUntil, logger }, next) {      if (request.method !== 'GET') return next();
      const cached = cache.get(url);      if (cached) return cached;
      const response = await next();      cache.set(url, response.clone());      logger.info(`Cached response for ${url}.`);      return response;    },    async invalidate() {      // ...    },  };};
export default factory;
```

#### `CacheProvider.invalidate()` <a id="cacheproviderinvalidate"></a>
[Section titled “CacheProvider.invalidate()”](#cacheproviderinvalidate)

**Type:** `` (options: InvalidateOptions) => Promise<void> ``
Handles purge requests by tag or path.
### `CacheProviderConfig` <a id="cacheproviderconfig"></a>
[Section titled “CacheProviderConfig”](#cacheproviderconfig)

**Type:** `` { entrypoint: string | URL; config?: Record<string, any> } ``
The configuration object passed to `cache.provider`. Use a helper function (e.g. `memoryCache()`) for type-safe configuration.
### `CacheProviderFactory` <a id="cacheproviderfactory"></a>
[Section titled “CacheProviderFactory”](#cacheproviderfactory)

**Type:** `` (config: Record<string, any> | undefined) => CacheProvider ``
The factory function type. Receives the provider’s serializable config object from the Astro config.
### `InvalidateOptions` <a id="invalidateoptions"></a>
[Section titled “InvalidateOptions”](#invalidateoptions)

Describes the options passed to the provider’s `invalidate()` method.
#### `InvalidateOptions.path` <a id="invalidateoptionspath"></a>
[Section titled “InvalidateOptions.path”](#invalidateoptionspath)

**Type:** `string`
Exact path to invalidate. No glob or wildcard support.
#### `InvalidateOptions.tags` <a id="invalidateoptionstags"></a>
[Section titled “InvalidateOptions.tags”](#invalidateoptionstags)

**Type:** `` string | string[] ``
Tag or tags to invalidate. All entries with matching tags are purged.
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