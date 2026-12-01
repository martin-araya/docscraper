---
title: EmDash for WordPress Developers | EmDash
source_url: https://docs.emdashcms.com/coming-from/wordpress
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:19.333603Z'
content_hash: 8c6eb123e784304731796072d629be032ca374b43e441018a118272ee5f775d1
breadcrumbs: []
parent: null
order: 3
license: null
---

# EmDash for WordPress Developers <a id="_top"></a>

EmDash keeps familiar content concepts such as posts, pages, taxonomies, menus, media, and revisions. Astro supplies the theme layer: routes, layouts, components, and server rendering.
## What stays familiar <a id="what-stays-familiar"></a>
[Section titled “What stays familiar”](#what-stays-familiar)

Editors still work with named content types, structured fields, draft and published states, hierarchical categories, flat tags, nested menus, media, and revision history. Those concepts move into EmDash collections and management screens.
The development workflow changes. PHP template selection becomes explicit Astro routes, template parts become imported components, and code is deployed separately from database content. You do not need React to build the public site; `.astro` components combine server-side TypeScript with HTML-like templates.
## Concept map <a id="concept-map"></a>
[Section titled “Concept map”](#concept-map)

```mermaid
block-beta
columns 2
  h_0["<b>WordPress</b>"]
  h_1["<b>EmDash and Astro</b>"]
  c_0_0["Post type"]
  c_0_1["EmDash collection"]
  c_1_0["Post meta"]
  c_1_1["Collection field"]
  c_2_0["Category or tag"]
  c_2_1["EmDash taxonomy"]
  c_3_0["`WP_Query`"]
  c_3_1["`getEmDashCollection()`"]
  c_4_0["`get_post()`"]
  c_4_1["`getEmDashEntry()`"]
  c_5_0["`the_content()`"]
  c_5_1["`` ``"]
  c_6_0["Template hierarchy"]
  c_6_1["Files in `src/pages/`"]
  c_7_0["Template part"]
  c_7_1["Imported `.astro` component"]
  c_8_0["`header.php` and `footer.php`"]
  c_8_1["Astro layout"]
  c_9_0["`wp_nav_menu()`"]
  c_9_1["`getMenu()`"]
  c_10_0["Sidebar"]
  c_10_1["Widget area and `` ``"]
  c_11_0["Options API"]
  c_11_1["Site settings, or a plugin’s `ctx.kv`"]
  c_12_0["WordPress plugin"]
  c_12_1["Sandboxed or native EmDash plugin"]
```

| WordPress | EmDash and Astro |
|---|---|
| Post type | EmDash collection |
| Post meta | Collection field |
| Category or tag | EmDash taxonomy |
| `WP_Query` | `getEmDashCollection()` |
| `get_post()` | `getEmDashEntry()` |
| `the_content()` | `` <PortableText /> `` |
| Template hierarchy | Files in `src/pages/` |
| Template part | Imported `.astro` component |
| `header.php` and `footer.php` | Astro layout |
| `wp_nav_menu()` | `getMenu()` |
| Sidebar | Widget area and `` <WidgetArea /> `` |
| Options API | Site settings, or a plugin’s `ctx.kv` |
| WordPress plugin | Sandboxed or native EmDash plugin |


## Content model <a id="content-model"></a>
[Section titled “Content model”](#content-model)

Create and edit collections under **Content Types** in the EmDash admin. A collection has explicit typed fields and may enable drafts, revisions, scheduling, search, SEO, or comments.
Queries return Astro live-collection entries. `entry.id` is the route identifier and is normally the slug; `entry.data.id` is the database content ID.
The following archive queries posts in publication order:
*src/pages/posts/index.astro*

```text
---import { getEmDashCollection } from "emdash";
const { entries: posts, error } = await getEmDashCollection("posts", {  orderBy: { published_at: "desc" },  limit: 10,});
if (error) throw error;---
{posts.map((post) => (  <article>    <h2><a href={`/posts/${post.id}`}>{post.data.title}</a></h2>    {post.data.excerpt && <p>{post.data.excerpt}</p>}  </article>))}
```

## Theme files <a id="theme-files"></a>
[Section titled “Theme files”](#theme-files)

Astro routes replace the WordPress template hierarchy. A template chooses its own URL structure rather than relying on magic filenames.
```mermaid
block-beta
columns 2
  h_0["<b>WordPress file</b>"]
  h_1["<b>Current blog-template file</b>"]
  c_0_0["`front-page.php` or `home.php`"]
  c_0_1["`src/pages/index.astro`"]
  c_1_0["`single.php`"]
  c_1_1["`src/pages/posts/(slug).astro`"]
  c_2_0["`archive.php`"]
  c_2_1["`src/pages/posts/index.astro`"]
  c_3_0["`page.php`"]
  c_3_1["`src/pages/pages/(slug).astro`"]
  c_4_0["`category.php`"]
  c_4_1["`src/pages/category/(slug).astro`"]
  c_5_0["`tag.php`"]
  c_5_1["`src/pages/tag/(slug).astro`"]
  c_6_0["`search.php`"]
  c_6_1["`src/pages/search.astro`"]
  c_7_0["`404.php`"]
  c_7_1["`src/pages/404.astro`"]
  c_8_0["`header.php` and `footer.php`"]
  c_8_1["`src/layouts/Base.astro`"]
```

| WordPress file | Current blog-template file |
|---|---|
| `front-page.php` or `home.php` | `src/pages/index.astro` |
| `single.php` | `src/pages/posts/[slug].astro` |
| `archive.php` | `src/pages/posts/index.astro` |
| `page.php` | `src/pages/pages/[slug].astro` |
| `category.php` | `src/pages/category/[slug].astro` |
| `tag.php` | `src/pages/tag/[slug].astro` |
| `search.php` | `src/pages/search.astro` |
| `404.php` | `src/pages/404.astro` |
| `header.php` and `footer.php` | `src/layouts/Base.astro` |


Read [Astro for WordPress developers](/coming-from/astro-for-wp-devs/) for the project structure, component syntax, props, slots, layouts, routing, and server-rendered query flow used by EmDash templates.
## Menus and widget areas <a id="menus-and-widget-areas"></a>
[Section titled “Menus and widget areas”](#menus-and-widget-areas)

Menus and widget areas live in the database and remain editable after setup. Templates query them at request time:
*src/layouts/Base.astro*

```text
---import { getMenu } from "emdash";import { WidgetArea } from "emdash/ui";
const primary = await getMenu("primary");---
<nav>  {primary?.items.map((item) => <a href={item.url}>{item.label}</a>)}</nav>
<aside><WidgetArea name="sidebar" /></aside>
```

## Site settings and taxonomies <a id="site-settings-and-taxonomies"></a>
[Section titled “Site settings and taxonomies”](#site-settings-and-taxonomies)

Customizer-style site identity lives in EmDash settings. Fetch the settings once and use the resolved logo URL when one is present:
*src/components/SiteIdentity.astro*

```text
---import { getSiteSettings } from "emdash";
const settings = await getSiteSettings();---
<a href="/">  {settings.logo?.url    ? <img src={settings.logo.url} alt={settings.logo.alt || settings.title} />    : settings.title}</a>
```

Taxonomy terms are separate records rather than values stored directly in `entry.data`. Resolve a term, then use its slug in a collection filter:
```ts
import { getEmDashCollection, getTerm } from "emdash";
const news = await getTerm("category", "news", { includeCounts: false });const { entries: posts } = news  ? await getEmDashCollection("posts", { where: { category: news.slug } })  : { entries: [] };
```

## Plugin formats <a id="plugin-formats"></a>
[Section titled “Plugin formats”](#plugin-formats)

EmDash has two plugin formats:
- A **sandboxed plugin** uses `emdash-plugin.jsonc` for its identity and trust contract, plus a default-exported `src/plugin.ts` object typed with `SandboxedPlugin`. It can run in an isolated runtime and use Block Kit for admin UI.
- A **native plugin** exports a build-time descriptor factory and a runtime `createPlugin()` function built with `definePlugin()`. Use this format for React admin components, public Astro components, or page fragments.

Start with [Choosing a plugin format](/plugins/creating-plugins/choosing-a-format/). The hook names and `PluginContext` APIs are shared, but the package and handler shapes are not interchangeable.
## Import WordPress content <a id="import-wordpress-content"></a>
[Section titled “Import WordPress content”](#import-wordpress-content)

In the admin sidebar, select **Import** to open the **Import from WordPress** page, or visit `/_emdash/admin/import/wordpress` directly. EmDash supports two import paths:
1. Upload a WordPress eXtended RSS (WXR) file exported from **Tools → Export**.
2. Install the EmDash Exporter plugin on the WordPress site and connect with a WordPress application password. This path can include content that a normal public REST API does not expose.

Entering a WordPress URL without the exporter can detect the site and count public posts, pages, and media. That REST probe does not import content.
The importer maps WordPress `publish` to EmDash `published`. Draft, pending, private, future, trash, and unknown statuses become drafts. A WXR import brings in a password-protected post as a draft whatever its WordPress status. Review imported permissions and publication state before changing DNS or retiring WordPress.
Follow [Migrate from WordPress](/migration/from-wordpress/) for the complete procedure and retry behavior.
## Editor workflow <a id="editor-workflow"></a>
[Section titled “Editor workflow”](#editor-workflow)

The EmDash admin provides collection lists, a Portable Text editor, media management, menu editing, taxonomy management, revisions, and preview links. It is not a visual copy of `wp-admin`: Gutenberg blocks become Portable Text, and the available screens depend on the collections and features configured for the site.
## Next steps <a id="next-steps"></a>
[Section titled “Next steps”](#next-steps)

Migrate content
Export, import, and verify a WordPress site.
Port a theme
Convert template files and dynamic features to an Astro template.
Port a plugin
Choose a plugin format and map hooks, storage, routes, and UI.