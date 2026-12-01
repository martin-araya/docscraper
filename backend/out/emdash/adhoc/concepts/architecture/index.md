---
title: Architecture | EmDash
source_url: https://docs.emdashcms.com/concepts/architecture
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:22.131697Z'
content_hash: 681845e530e5b34cf31bf99a4ca590e30f94a5abef0a0415248f10a780ea6d33
breadcrumbs: []
parent: null
order: 5
license: null
---

# Architecture <a id="_top"></a>

EmDash runs inside an Astro application. The public pages and the admin panel share the EmDash
runtime, database, and media storage. They are parts of one deployed application rather than a
frontend and a separate CMS service.
## The parts of an EmDash site <a id="the-parts-of-an-emdash-site"></a>
[Section titled “The parts of an EmDash site”](#the-parts-of-an-emdash-site)

The following table shows how each part connects through the EmDash runtime:
```mermaid
block-beta
columns 3
  h_0["<b>Part</b>"]
  h_1["<b>Action</b>"]
  h_2["<b>Connection</b>"]
  c_0_0["Admin panel"]
  c_0_1["Saves entries and media"]
  c_0_2["Sends changes to the EmDash runtime"]
  c_1_0["Astro pages and components"]
  c_1_1["Query entries for the public site"]
  c_1_2["Read content through the EmDash runtime"]
  c_2_0["EmDash runtime"]
  c_2_1["Applies the content model, publishing rules, queries, plugins, and API behavior"]
  c_2_2["Reads and writes the database and media storage"]
  c_3_0["SQL database"]
  c_3_1["Stores the content model, entries, users, settings, and other records"]
  c_3_2["Used by the EmDash runtime"]
  c_4_0["Media storage"]
  c_4_1["Stores uploaded files"]
  c_4_2["Used by the EmDash runtime"]
```

| Part | Action | Connection |
|---|---|---|
| Admin panel | Saves entries and media | Sends changes to the EmDash runtime |
| Astro pages and components | Query entries for the public site | Read content through the EmDash runtime |
| EmDash runtime | Applies the content model, publishing rules, queries, plugins, and API behavior | Reads and writes the database and media storage |
| SQL database | Stores the content model, entries, users, settings, and other records | Used by the EmDash runtime |
| Media storage | Stores uploaded files | Used by the EmDash runtime |


Editors use the admin panel to work with content. Site developers decide how that content appears
by writing Astro pages and components. Both sides use the same content model: the collection and
field definitions that describe each entry.
The database stores the content model, entries, users, settings, and other CMS records. The media
storage adapter holds uploaded files. A media field in an entry refers to a stored media item rather
than placing the file bytes in the content table.
## What Astro configures <a id="what-astro-configures"></a>
[Section titled “What Astro configures”](#what-astro-configures)

An EmDash site needs server rendering because the admin, API routes, and current content are served
at runtime. Configure Astro with `` output: "server" `` and an adapter for the deployment platform.
Register both React and EmDash in the Astro integrations array. React hydrates the admin panel; if
`@astrojs/react` is installed but `react()` is missing from the array, the admin page remains on
**Loading EmDash…**.
The following Node.js example supplies a SQLite database and local media storage:
*astro.config.mjs*

```js
import node from "@astrojs/node";import react from "@astrojs/react";import { defineConfig } from "astro/config";import emdash, { local } from "emdash/astro";import { sqlite } from "emdash/db";
export default defineConfig({  output: "server",  adapter: node({ mode: "standalone" }),  integrations: [    react(),    emdash({      database: sqlite({ url: "file:./data.db" }),      storage: local({        directory: "./uploads",        baseUrl: "/_emdash/api/media/file",      }),    }),  ],});
```

The integration can use other supported database and storage adapters. A local storage adapter is
the default when `storage` is omitted, but production deployments need storage that persists across
application releases and instances. See [Configuration](/reference/configuration/) for the available
adapters and options.
## How pages query content <a id="how-pages-query-content"></a>
[Section titled “How pages query content”](#how-pages-query-content)

`src/live.config.ts` registers the EmDash loader as an Astro Live Content Collection:
*src/live.config.ts*

```ts
import { defineLiveCollection } from "astro:content";import { emdashLoader } from "emdash/runtime";
export const collections = {  _emdash: defineLiveCollection({ loader: emdashLoader() }),};
```

Pages then call `getEmDashCollection()` for a list or `getEmDashEntry()` for one entry. The following
query loads posts when the page renders:
*src/pages/posts/index.astro*

```text
---import { getEmDashCollection } from "emdash";
const { entries: posts, error } = await getEmDashCollection("posts");
if (error) throw error;---
<ul>{posts.map((post) => <li>{post.data.title}</li>)}</ul>
```

A server-rendered page runs this query for incoming requests, subject to any cache you configure. A
prerendered page runs it during the build and cannot show later edits until another build.
## How the model changes <a id="how-the-model-changes"></a>
[Section titled “How the model changes”](#how-the-model-changes)

Administrators can create collections and fields in the admin panel. EmDash changes the database
schema so later entries and queries use the new model. Seed files provide a version-controlled way
to describe a starting model for another environment, and generated TypeScript declarations help
developers use the current model in code.
These tools describe and change the same model; they do not create parallel copies. Read [Content
model](/concepts/content-model/) for the workflow and data-safety boundaries.
## How plugins extend the runtime <a id="how-plugins-extend-the-runtime"></a>
[Section titled “How plugins extend the runtime”](#how-plugins-extend-the-runtime)

Plugins can respond to content and media events and add API routes, settings, or admin interfaces.
Native plugins run with the host application’s access. Standard-format plugins can run in an
isolated runtime when the site configures a sandbox runner and grants capabilities. Read [Choose a
plugin format](/plugins/creating-plugins/choosing-a-format/) before installing or building one.