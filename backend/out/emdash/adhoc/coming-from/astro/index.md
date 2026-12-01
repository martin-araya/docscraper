---
title: EmDash for Astro Developers | EmDash
source_url: https://docs.emdashcms.com/coming-from/astro
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:20.548175Z'
content_hash: f61b8eb8c4ac60f84b9b4d38fbed70332164af776bbc4d573e626f21ecfc18e4
breadcrumbs: []
parent: null
order: 2
license: null
---

# EmDash for Astro Developers <a id="_top"></a>

EmDash adds an admin application, database-backed collections, media, menus, taxonomies, settings, revisions, and previews to an Astro site. Pages and components remain ordinary Astro files.
## What EmDash adds <a id="what-emdash-adds"></a>
[Section titled “What EmDash adds”](#what-emdash-adds)

```mermaid
block-beta
columns 2
  h_0["<b>Feature</b>"]
  h_1["<b>What it provides</b>"]
  c_0_0["Admin"]
  c_0_1["Browser-based collection, media, menu, taxonomy, and settings management at `/_emdash/admin`"]
  c_1_0["Database collections"]
  c_1_1["Editor-managed content queried at request time"]
  c_2_0["Media library"]
  c_2_1["Stored images and files with media field values for templates"]
  c_3_0["Drafts, revisions, and previews"]
  c_3_1["Editorial work before publication"]
  c_4_0["Menus and widget areas"]
  c_4_1["Ordered, editable site regions outside entry fields"]
  c_5_0["Site settings"]
  c_5_1["Shared identity and display values such as title, tagline, logo, and pagination size"]
  c_6_0["Plugins"]
  c_6_1["Hooks, routes, storage, and optional admin extensions"]
```

| Feature | What it provides |
|---|---|
| Admin | Browser-based collection, media, menu, taxonomy, and settings management at `/_emdash/admin` |
| Database collections | Editor-managed content queried at request time |
| Media library | Stored images and files with media field values for templates |
| Drafts, revisions, and previews | Editorial work before publication |
| Menus and widget areas | Ordered, editable site regions outside entry fields |
| Site settings | Shared identity and display values such as title, tagline, logo, and pagination size |
| Plugins | Hooks, routes, storage, and optional admin extensions |


These features live alongside Astro rather than replacing it. Astro still controls routing, layouts, rendering, styles, and the deployment adapter.
## EmDash and Astro collections <a id="emdash-and-astro-collections"></a>
[Section titled “EmDash and Astro collections”](#emdash-and-astro-collections)

Astro content collections and EmDash collections can coexist. Use Astro collections for repository-owned content and EmDash for content managed through `/_emdash/admin`.
```mermaid
block-beta
columns 3
  h_0["<b>-</b>"]
  h_1["<b>Astro content collection</b>"]
  h_2["<b>EmDash collection</b>"]
  c_0_0["Storage"]
  c_0_1["Files in the project"]
  c_0_2["SQL database"]
  c_1_0["Editing"]
  c_1_1["Repository workflow"]
  c_1_2["EmDash admin"]
  c_2_0["Query"]
  c_2_1["`getCollection()`"]
  c_2_2["`getEmDashCollection()`"]
  c_3_0["Rich text"]
  c_3_1["Markdown or MDX"]
  c_3_2["Portable Text"]
  c_4_0["Delivery"]
  c_4_1["Build-time or live loader"]
  c_4_2["Runtime live loader"]
```

|   | Astro content collection | EmDash collection |
|---|---|---|
| Storage | Files in the project | SQL database |
| Editing | Repository workflow | EmDash admin |
| Query | `getCollection()` | `getEmDashCollection()` |
| Rich text | Markdown or MDX | Portable Text |
| Delivery | Build-time or live loader | Runtime live loader |


Use both collection systems when ownership differs. For example, a product site can keep developer-authored release notes in an Astro content collection and editor-authored articles in EmDash:
*src/pages/index.astro*

```text
---import { getCollection } from "astro:content";import { getEmDashCollection } from "emdash";
const [releaseNotes, { entries: articles }] = await Promise.all([  getCollection("releases"),  getEmDashCollection("articles", { limit: 3 }),]);---
```

The two results remain separate. EmDash does not copy file-based entries into its database.
## Configure a site <a id="configure-a-site"></a>
[Section titled “Configure a site”](#configure-a-site)

The current Node templates configure Astro for server output, add the EmDash integration, and use the SQLite and local-storage adapters.
The following reduced configuration contains those required pieces:
*astro.config.mjs*

```js
import node from "@astrojs/node";import react from "@astrojs/react";import { defineConfig } from "astro/config";import emdash, { local } from "emdash/astro";import { sqlite } from "emdash/db";
export default defineConfig({  output: "server",  adapter: node({ mode: "standalone" }),  integrations: [    react(),    emdash({      database: sqlite({ url: "file:./data.db" }),      storage: local({        directory: "./uploads",        baseUrl: "/_emdash/api/media/file",      }),    }),  ],});
```

EmDash also supplies Cloudflare templates configured for D1 and R2. Start from the template for the deployment target instead of translating the Node adapters by hand.
## Register the live collection <a id="register-the-live-collection"></a>
[Section titled “Register the live collection”](#register-the-live-collection)

The templates expose EmDash content through one Astro live collection named `_emdash`:
*src/live.config.ts*

```ts
import { defineLiveCollection } from "astro:content";import { emdashLoader } from "emdash/runtime";
export const collections = {  _emdash: defineLiveCollection({ loader: emdashLoader() }),};
```

`getEmDashCollection()` and `getEmDashEntry()` select the requested content type through this loader.
## Query collections <a id="query-collections"></a>
[Section titled “Query collections”](#query-collections)

The following query reads the most recently published posts. `orderBy` uses stored field names and maps each name to `"asc"` or `"desc"`:
*src/pages/posts/index.astro*

```text
---import { getEmDashCollection } from "emdash";
const { entries: posts, error, cacheHint } = await getEmDashCollection("posts", {  orderBy: { published_at: "desc" },  limit: 10,});
if (error) throw error;if (Astro.cache?.enabled) Astro.cache.set(cacheHint);---
{posts.map((post) => (  <article>    <h2><a href={`/posts/${post.id}`}>{post.data.title}</a></h2>  </article>))}
```

Anonymous queries return published content. An explicit `status` filter is useful in authenticated or preview-aware code. `where` accepts content fields and taxonomy names; see [Querying content](/guides/querying-content/) for the complete filter and pagination shapes.
## Query one entry <a id="query-one-entry"></a>
[Section titled “Query one entry”](#query-one-entry)

Pass a slug or database ID to `getEmDashEntry()`. The following route uses its URL slug:
*src/pages/posts/\[slug\].astro*

```text
---import { decodeSlug, getEmDashEntry } from "emdash";import { PortableText } from "emdash/ui";
const slug = decodeSlug(Astro.params.slug);if (!slug) return Astro.rewrite("/404");
const { entry: post, error, cacheHint } = await getEmDashEntry("posts", slug);if (error) throw error;if (Astro.cache?.enabled) Astro.cache.set(cacheHint);if (!post) return Astro.rewrite("/404");---
<article>  <h1>{post.data.title}</h1>  <PortableText value={post.data.content} /></article>
```

The returned `entry.id` is Astro’s route identifier and is normally the slug. The database content ID is `entry.data.id`. Use `data.id` with helpers that require a stored content ID.
## Use dynamic CMS features <a id="use-dynamic-cms-features"></a>
[Section titled “Use dynamic CMS features”](#use-dynamic-cms-features)

EmDash exports server helpers for data that does not belong to a single collection entry:
*src/layouts/Base.astro*

```text
---import { getMenu, getSiteSettings } from "emdash";import { WidgetArea } from "emdash/ui";
const [menu, settings] = await Promise.all([  getMenu("primary"),  getSiteSettings(),]);---
<header>  <a href="/">{settings.title}</a>  <nav>    {menu?.items.map((item) => <a href={item.url}>{item.label}</a>)}  </nav></header>
<main><slot /></main><aside><WidgetArea name="sidebar" /></aside>
```

## Choose a plugin format <a id="choose-a-plugin-format"></a>
[Section titled “Choose a plugin format”](#choose-a-plugin-format)

Sandboxed and native plugins have different package shapes. Sandboxed plugins use `emdash-plugin.jsonc` plus a default-exported `src/plugin.ts` object. Native plugins export a descriptor factory and `createPlugin()` built with `definePlugin()`.
Read [Choosing a plugin format](/plugins/creating-plugins/choosing-a-format/) before adding a plugin. Do not copy a native `definePlugin()` example into a sandboxed package.
## Next steps <a id="next-steps"></a>
[Section titled “Next steps”](#next-steps)

Query content
Use filters, pagination, locales, and cache hints.
Create a theme
Package an Astro site and its seed file as a reusable template.