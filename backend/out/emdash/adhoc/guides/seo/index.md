---
title: Built-in SEO Features | EmDash
source_url: https://docs.emdashcms.com/guides/seo
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:21.725276Z'
content_hash: da2663286edfd7ec656fbbf1831691a487cdfab5e0e33bc1e862717ef30ab256
breadcrumbs: []
parent: null
order: 44
license: null
---

# Built-in SEO Features <a id="_top"></a>

EmDash provides search engine optimization (SEO) features for content entries, page heads, sitemaps, `robots.txt`, and redirects. Most of them work once a collection has SEO enabled and the site renders `<EmDashHead>` in its page heads.
```mermaid
block-beta
columns 3
  h_0["<b>Feature</b>"]
  h_1["<b>Output</b>"]
  h_2["<b>Requires</b>"]
  c_0_0["SEO panel"]
  c_0_1["Title, description, image, canonical URL, and no-index per entry"]
  c_0_2["SEO enabled on the collection"]
  c_1_0["Head metadata"]
  c_1_1["Description, robots, canonical, Open Graph, and Twitter Card tags"]
  c_1_2["`` in the page head"]
  c_2_0["Structured data"]
  c_2_1["JSON-LD `BlogPosting` or `WebSite`"]
  c_2_2["`` in the page head"]
  c_3_0["Sitemaps"]
  c_3_1["`/sitemap.xml` and `/sitemap-(collection).xml`"]
  c_3_2["SEO enabled on the collection"]
  c_4_0["`robots.txt`"]
  c_4_1["`/robots.txt` with a sitemap reference"]
  c_4_2["Nothing"]
  c_5_0["Staging"]
  c_5_1["`noindex` on every page"]
  c_5_2["A site created with the setup wizard; `` for the tag"]
  c_6_0["Site-wide settings"]
  c_6_1["Verification tags, default social image, title separator"]
  c_6_2["Values in **Settings \> SEO**"]
  c_7_0["Translations"]
  c_7_1["`hreflang` links in the head and the sitemap"]
  c_7_2["Astro i18n configured"]
  c_8_0["Redirects and 404 log"]
  c_8_1["Redirect and gone rules, a log of missed URLs"]
  c_8_2["Nothing"]
```

| Feature | Output | Requires |
|---|---|---|
| [SEO panel](#edit-seo-fields-per-entry) | Title, description, image, canonical URL, and no-index per entry | SEO enabled on the collection |
| [Head metadata](#render-seo-metadata-on-a-content-page) | Description, robots, canonical, Open Graph, and Twitter Card tags | `<EmDashHead>` in the page head |
| [Structured data](#structured-data) | JSON-LD `BlogPosting` or `WebSite` | `<EmDashHead>` in the page head |
| [Sitemaps](#sitemaps) | `/sitemap.xml` and `/sitemap-{collection}.xml` | SEO enabled on the collection |
| [`robots.txt`](#robotstxt) | `/robots.txt` with a sitemap reference | Nothing |
| [Staging](#hide-a-site-until-it-goes-live) | `noindex` on every page | A site created with the setup wizard; `<EmDashHead>` for the tag |
| [Site-wide settings](#site-wide-seo-settings) | Verification tags, default social image, title separator | Values in **Settings \> SEO** |
| [Translations](#translated-content) | `hreflang` links in the head and the sitemap | Astro i18n configured |
| [Redirects and 404 log](#redirects-and-the-404-log) | Redirect and gone rules, a log of missed URLs | Nothing |


## Enable SEO on a collection <a id="enable-seo-on-a-collection"></a>
[Section titled “Enable SEO on a collection”](#enable-seo-on-a-collection)

Turn on **SEO** for a collection in **Content Types** in the EmDash admin. In a seed file, add `"seo"` to the collection’s `supports` array:
*seed/seed.json*

```json
{  "version": "1",  "collections": [    {      "slug": "posts",      "label": "Posts",      "urlPattern": "/posts/{slug}",      "supports": ["drafts", "revisions", "seo"],      "fields": [{ "slug": "title", "label": "Title", "type": "string", "required": true }]    }  ]}
```

With SEO enabled, the editor of a saved entry shows an **SEO** panel, and the collection appears in the sitemap. Collections with **Routable** turned off stay out of the sitemap.
## Edit SEO fields per entry <a id="edit-seo-fields-per-entry"></a>
[Section titled “Edit SEO fields per entry”](#edit-seo-fields-per-entry)

The **SEO** panel in the entry editor holds these fields:
- **OG Image** is the social preview image (`og:image`) and the image listed for the entry in the sitemap.
- **SEO Title** replaces the entry title in social previews and structured data, and in `<title>` when the page renders the title from `getSeoMeta()`.
- **Meta Description** is the summary shown below the title in search results. The panel counts characters against a 160-character guideline.
- **Canonical URL** points search engines to the original version of a page that is duplicated from another URL.
- **Hide from search engines** adds `` noindex, nofollow `` to the page and removes the entry from the sitemap and from `hreflang` alternates.

Empty fields fall back to the values the page passes to `createPublicPageContext()`. `getSeoMeta()` falls back to the entry’s title and its `excerpt` field. For an entry from `getEmDashEntry()` or `resolveEmDashPath()`, the title comes from the field named by the collection’s [`titleField`](/themes/seed-files/#collection-properties), or from the `title` field when the collection sets no `titleField` or the entry leaves that field empty. For entries from other queries, the title comes from the `title` field.
Imported or programmatically written SEO data can store a bare media ID. The editor can show that image while shared links still point to a missing file. When **Sharing image needs a URL** appears below the loaded preview, choose **Save image URL** to replace the ID with the file URL used for social previews and sitemap images. Viewing the preview alone does not change the saved value. If you see **Image not found**, check that the media is available and try reloading the editor before replacing the image.
## Render SEO metadata on a content page <a id="render-seo-metadata-on-a-content-page"></a>
[Section titled “Render SEO metadata on a content page”](#render-seo-metadata-on-a-content-page)

`<EmDashHead>` renders the SEO metadata for a page context. On a content page, pass the entry’s collection and database ID as `content`, so `<EmDashHead>` applies the entry’s SEO panel values.
The following example renders the head of a post page. `getSeoMeta()` resolves the `<title>` and canonical URL, and `<EmDashHead>` renders the remaining tags:
*src/pages/posts/\[slug\].astro*

```text
---import { decodeSlug, getEmDashEntry, getSeoMeta, getSiteSettings } from "emdash";import { createPublicPageContext } from "emdash/page";import { EmDashHead } from "emdash/ui";
const slug = decodeSlug(Astro.params.slug);if (!slug) return Astro.rewrite("/404");
const { entry: post, error } = await getEmDashEntry("posts", slug);if (error) throw error;if (!post) return Astro.rewrite("/404");
const settings = await getSiteSettings();const seo = getSeoMeta(post, {  siteTitle: settings.title,  siteUrl: settings.url || Astro.url.origin,  titleSeparator: settings.seo?.titleSeparator,  path: Astro.url.pathname,});
const page = createPublicPageContext({  Astro,  kind: "content",  title: seo.title,  pageTitle: seo.ogTitle,  description: seo.description,  canonical: seo.canonical,  siteName: settings.title,  content: { collection: "posts", id: post.data.id, slug: post.data.slug },});---
<html lang="en">  <head>    <meta charset="utf-8" />    <title>{seo.title}</title>    <EmDashHead page={page} />  </head>  <body>    <h1>{post.data.title}</h1>  </body></html>
```

`<EmDashHead>` renders these tags:
- The meta description.
- A robots directive when the entry is hidden from search engines.
- A canonical link and `og:url` when the page context or the entry sets a canonical URL.
- Open Graph tags (`og:type`, `og:title`, `og:description`, `og:image`, `og:site_name`) and Twitter Card tags. When a page has no image, `og:image` uses the default social image from the site settings.
- `article:published_time`, `article:modified_time`, and `article:author` when the page context includes `articleMeta`.

`<EmDashHead>` does not render the `<title>` element. Render it in the page or layout, as the example does.
For pages that are not content entries, use `` kind: "custom" ``. [Site Settings](/guides/site-settings/#read-settings-in-a-layout) shows a layout that builds a custom page context from the site settings.
Plugins can add or replace head tags through the [`page:metadata` hook](/plugins/creating-plugins/hooks/#pagemetadata). For the same tag, a plugin’s value wins over the site settings, which win over the values generated from the page context.
## Structured data <a id="structured-data"></a>
[Section titled “Structured data”](#structured-data)

`<EmDashHead>` adds one JSON-LD script to a page when the page context has the data it needs:
- An article page with a canonical URL gets a `BlogPosting` graph with the headline, description, image, publish and modified dates, author, and publisher that the page context provides. `` kind: "content" `` sets `pageType` to `"article"` unless the page context sets another type.
- A page of any other type gets a `WebSite` graph with the site name and URL when the page context includes `siteName`.

The JSON-LD uses the same title, description, and image as the Open Graph tags, including the editor’s SEO panel values. Plugins can replace it through the `page:metadata` hook.
## Sitemaps <a id="sitemaps"></a>
[Section titled “Sitemaps”](#sitemaps)

EmDash serves a sitemap index at `/sitemap.xml`. It links a child sitemap at `/sitemap-{collection}.xml` for each collection that has at least one listed entry.
A collection sitemap lists entries that are published, not deleted, have a slug, and are not hidden from search engines. It builds each URL from the collection’s URL pattern, or `/{collection}/{slug}` when the collection has none, and lists the entry’s SEO image with the Google image sitemap extension.
Each child sitemap holds up to 2,000 entries, ordered by entry ID so editing an entry does not move it to another page. Larger collections continue at `/sitemap-{collection}-2.xml`, `/sitemap-{collection}-3.xml`, and so on. The index lists every page with the date of that page’s most recently updated entry.
Add the sitemap URL to Google Search Console or Bing Webmaster Tools to see its indexing status there.
## `robots.txt` <a id="robotstxt"></a>
[Section titled “robots.txt”](#robotstxt)

EmDash serves `/robots.txt`. By default it allows all crawlers, disallows `/_emdash/`, and references the sitemap:
*/robots.txt*

```text
User-agent: *Allow: /
# Disallow admin and API routesDisallow: /_emdash/
Sitemap: https://example.com/sitemap.xml
```

To replace the default, enter custom content in **Settings \> SEO \> robots.txt**. EmDash appends the `Sitemap:` line when the custom content has none.
### AI training <a id="ai-training"></a>
[Section titled “AI training”](#ai-training)

Turn on **Settings \> SEO \> Disallow AI training** to ask AI crawlers not to use the site for training. EmDash adds a block of rules before the `Sitemap:` line of the default `robots.txt`. In a custom `robots.txt`, the block goes after your content: if your file has no `Sitemap:` line, EmDash appends one after the block; if it has one, the file keeps it, since a `Sitemap:` line applies to the whole file wherever it appears. The block starts like this, with one `` Disallow: / `` group per crawler:
*/robots.txt*

```text
# Disallow AI trainingUser-agent: *Content-Signal: search=yes, ai-train=noDisallow:
User-agent: AmazonbotDisallow: /
User-agent: Applebot-ExtendedDisallow: /
```

The rules list the AI training crawlers and opt-out tokens from Cloudflare’s [managed `robots.txt`](https://developers.cloudflare.com/bots/additional-configurations/managed-robots-txt/): `Amazonbot`, `Applebot-Extended`, `Bytespider`, `CCBot`, `ClaudeBot`, `Google-Extended`, `GPTBot`, and `meta-externalagent`. `Google-Extended` and `Applebot-Extended` are tokens rather than crawlers: Googlebot and Applebot keep crawling for search, and the tokens tell Google and Apple not to use the content for AI training. The `Content-Signal` line states the preference in the [Content Signals](https://contentsignals.org/) format.
Search engines keep the access your other rules give them. If a custom `robots.txt` already has a group for one of these crawlers, crawlers merge it with the added group, and an `Allow` rule there can still let that crawler in. A `robots.txt` route in your own project, described below, replaces EmDash’s route and ignores this option. Crawlers follow `robots.txt` voluntarily; it does not block requests.
`robots.txt` and the sitemaps build absolute URLs from the **Site URL** in **Settings \> General**, then the [`siteUrl`](/reference/configuration/#siteurl) option or the `EMDASH_SITE_URL` environment variable, then the request origin. Set one of these so the URLs match the public domain. Browsers and shared caches may keep `robots.txt` for up to a day and sitemaps for up to an hour.
## Hide a site until it goes live <a id="hide-a-site-until-it-goes-live"></a>
[Section titled “Hide a site until it goes live”](#hide-a-site-until-it-goes-live)

A site created with the setup wizard starts in staging. Visitors can open it, but search engines are asked not to index it:
- `<EmDashHead>` renders `` <meta name="robots" content="noindex, nofollow"> `` on every page, overriding robots values from the SEO panel and plugin metadata contributions.
- `/robots.txt` keeps its usual content, so crawlers can fetch the pages and see the tag. A `robots.txt` that blocks a page would hide its `noindex` tag, and search engines would keep a page they had already indexed. While the site is in staging, `robots.txt` isn’t cached, so changes to it apply on the next request.

The admin header shows a **Staging** badge while the site is in staging. When the site is ready, an administrator opens **Settings \> General** and selects **Go live** under **Site Status**. Without the admin UI, an administrator can send `` { "staging": false } `` to `` POST /_emdash/api/settings `` or use the MCP `settings_update` tool. **Switch back to staging** hides the site again, for example during a relaunch. Edge-cached pages show the previous state until they expire. Search engines drop a page that is already indexed the next time they crawl it.
Sites set up before staging existed, and sites without the setting, are live. Site transfer and `` emdash export-seed `` don’t copy the staging status: an import target keeps its own status, so select **Go live** after importing into a new site.
## Site-wide SEO settings <a id="site-wide-seo-settings"></a>
[Section titled “Site-wide SEO settings”](#site-wide-seo-settings)

**Settings \> SEO** in the EmDash admin holds these values:
- **Title Separator** is the text between the page title and the site name. It takes effect when the page passes `settings.seo.titleSeparator` to `getSeoMeta()` as `titleSeparator`, as the [content page example](#render-seo-metadata-on-a-content-page) does.
- **Default Social Image** is the `og:image` for pages without their own image. `<EmDashHead>` applies it.
- **Google Verification** and **Bing Verification** add the `google-site-verification` and `msvalidate.01` meta tags that prove site ownership to Google Search Console and Bing Webmaster Tools. `<EmDashHead>` adds them to every page.
- **robots.txt** replaces the default [`robots.txt`](#robotstxt).
- **Disallow AI training** adds [rules for AI training crawlers](#ai-training) to `robots.txt`.

## Translated content <a id="translated-content"></a>
[Section titled “Translated content”](#translated-content)

When Astro i18n is configured, EmDash links the translations of an entry for search engines:
- `<EmDashHead>` adds a `` <link rel="alternate" hreflang="..."> `` for each published translation and an `x-default` link. See [Add `hreflang` links to the page head](/guides/internationalization/#add-hreflang-links-to-the-page-head).
- Each collection sitemap lists every translation as its own URL with `xhtml:link` alternates. See [Sitemaps](/guides/internationalization/#sitemaps) in the internationalization guide.

## Redirects and the 404 log <a id="redirects-and-the-404-log"></a>
[Section titled “Redirects and the 404 log”](#redirects-and-the-404-log)

Manage rules in **Redirects** in the EmDash admin. A rule either redirects a source path to a destination with status `301`, `302`, `307`, or `308`, or answers it with `` 410 Gone `` or `` 451 Unavailable For Legal Reasons ``. Source paths accept named segments (`/old/[slug]`) and catch-all segments (`/old-blog/[...path]`), which the destination can reuse.
Paths ending in a file extension, such as `/old/report.pdf`, match exact rules only, not named or catch-all patterns. Add an exact rule for each old file URL you need to redirect. File requests are not recorded in the 404 log.
When the slug of a published entry changes, EmDash creates a `301` redirect from the old URL to the new one, based on the collection’s URL pattern. It collapses existing redirect chains that pointed to the old URL. It creates no redirect while another entry, such as a translation, still uses the old slug.
EmDash logs requests that end in a 404 response. The **404 Errors** tab on the **Redirects** page shows the most frequently missed paths. For each one, you can add a redirect or mark it as gone (`410`), which tells search engines the page was deleted. A rule made from a logged path matches that path only: if the path contains brackets, its source has them percent-encoded (`/posts/%5Bslug%5D`) so they are not read as a named or catch-all segment. The log keeps up to 10,000 paths and drops the ones not seen for the longest time.
Seed files can also define redirects. See [Redirects](/themes/seed-files/#redirects) in the seed file reference.
## Imported SEO data <a id="imported-seo-data"></a>
[Section titled “Imported SEO data”](#imported-seo-data)

The [WordPress import](/migration/from-wordpress/#custom-fields-and-seo-data) through the EmDash Exporter can copy Yoast and Rank Math SEO titles and descriptions into **SEO Title** and **SEO Description** fields on the target collection. These are regular content fields, separate from the **SEO** panel, so the page template has to render them.
A [site transfer](/guides/site-transfer/) copies SEO panel values, SEO settings, and redirects to another EmDash site. The target site keeps its own site URL, which its sitemaps and `robots.txt` use.