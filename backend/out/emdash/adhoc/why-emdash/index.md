---
title: Why EmDash | EmDash
source_url: https://docs.emdashcms.com/why-emdash
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:19.053224Z'
content_hash: c1b83d1978b7db4159376f009fa2553e66752b6b0b302ff92a42d1ffc88db652
breadcrumbs: []
parent: null
order: 94
license: null
---

# Why EmDash <a id="_top"></a>

EmDash is a content management system built for Astro. It adds an editor-facing admin panel to the
same application as your website. Astro pages read the content from a database when they render.
This page explains that choice so you can decide whether it fits your project.
## How content reaches the site <a id="how-content-reaches-the-site"></a>
[Section titled “How content reaches the site”](#how-content-reaches-the-site)

An editor creates or updates an entry in the admin panel. EmDash saves the entry in the configured
database. When Astro renders a page, your page calls an EmDash query function and receives the
published entry.
EmDash connects those queries to [Astro’s Live Content Collections](https://docs.astro.build/en/guides/content-collections/#live-collections),
which load content on demand instead of only during a build. A server-rendered page can therefore
show a published edit on its next request. A prerendered page remains static until you rebuild it.
Astro components still control the site’s HTML and design. EmDash manages structured content; it is
not a visual page builder.
## Who it is for <a id="who-it-is-for"></a>
[Section titled “Who it is for”](#who-it-is-for)

EmDash is a good fit when all of the following are true:
- The website is built with Astro.
- Editors need to manage content without editing repository files.
- Developers want the CMS and website in one application and deployment.
- Developers can operate a database and media storage with the site.

Common examples include agency-built sites handed to client editors, an Astro site maintained by a
small development team, and a WordPress migration where the frontend is being rebuilt with Astro.
EmDash does not run PHP, WordPress themes, or WordPress plugins. It can import WordPress content, and
the migration guides explain how WordPress concepts and plugin behavior map to EmDash. The site
design and any custom plugin behavior still need to be implemented for Astro and EmDash.
## Editing and development <a id="editing-and-development"></a>
[Section titled “Editing and development”](#editing-and-development)

Editors use the admin panel
Editors work with forms generated from your collections and fields. Depending on their
permissions, they can manage drafts, publishing, media, taxonomies, menus, and widget areas.
Developers use Astro
Developers write the pages, layouts, and components that display the content. EmDash query
functions return entries, errors, pagination information, and cache hints.
The content model can change
Administrators can add collections and fields in the admin panel. Developers can export the
model as a seed file and generate TypeScript declarations for collection names and fields.
Generated declarations describe the model at the time they were generated. During local
development, EmDash refreshes `emdash-env.d.ts` when the model changes. Other workflows that use
`` emdash types `` need to regenerate their output after a schema change.
## Comparison with other Astro content sources <a id="comparison-with-other-astro-content-sources"></a>
[Section titled “Comparison with other Astro content sources”](#comparison-with-other-astro-content-sources)

The following options solve different problems. A file-based collection keeps content in the
repository. A separate headless CMS runs its own admin application and supplies content over a
network API. EmDash keeps the admin and content runtime inside the Astro application.
```mermaid
block-beta
columns 4
  h_0["<b>Decision</b>"]
  h_1["<b>EmDash</b>"]
  h_2["<b>File-based Astro collection</b>"]
  h_3["<b>Separate headless CMS</b>"]
  c_0_0["Where editors work"]
  c_0_1["Admin panel served by the Astro application"]
  c_0_2["Repository files and development tools"]
  c_0_3["CMS provider or separately operated admin application"]
  c_1_0["When pages load content"]
  c_1_1["When a server-rendered page is requested"]
  c_1_2["During development or a site build"]
  c_1_3["During a build or request, through a network API"]
  c_2_0["Where the model is defined"]
  c_2_1["EmDash database, through the admin panel or CLI"]
  c_2_2["Source code in the repository"]
  c_2_3["CMS configuration"]
  c_3_0["What the team operates"]
  c_3_1["Astro application, database, and media storage"]
  c_3_2["Astro application and build pipeline"]
  c_3_3["Astro application plus the CMS account or service"]
  c_4_0["How releases are separated"]
  c_4_1["Admin and frontend deploy together"]
  c_4_2["Content and frontend usually build together"]
  c_4_3["CMS and frontend deploy independently"]
```

| Decision | EmDash | File-based Astro collection | Separate headless CMS |
|---|---|---|---|
| Where editors work | Admin panel served by the Astro application | Repository files and development tools | CMS provider or separately operated admin application |
| When pages load content | When a server-rendered page is requested | During development or a site build | During a build or request, through a network API |
| Where the model is defined | EmDash database, through the admin panel or CLI | Source code in the repository | CMS configuration |
| What the team operates | Astro application, database, and media storage | Astro application and build pipeline | Astro application plus the CMS account or service |
| How releases are separated | Admin and frontend deploy together | Content and frontend usually build together | CMS and frontend deploy independently |


Choose file-based collections when content belongs in version control and contributors are
comfortable with a Git workflow. Choose a separate headless CMS when several applications need one
independently deployed content service. Choose EmDash when editors and the Astro site benefit from
one application and your team accepts the shared deployment.
## Hosting and data <a id="hosting-and-data"></a>
[Section titled “Hosting and data”](#hosting-and-data)

EmDash supports two main deployment shapes:
- **Cloudflare Workers:** Cloudflare D1 stores content and R2 stores media.
- **Node.js:** SQLite, libSQL, or PostgreSQL stores content. The local filesystem or an
S3-compatible service stores media.

The database contains the content model as well as entries. Administrators can change that model
while the site is running. Adding a field preserves existing entries, but the existing entries have
no value for the new field until an editor or migration supplies one.
## Plugins <a id="plugins"></a>
[Section titled “Plugins”](#plugins)

Plugins can react to content and media events and add settings, routes, admin pages, dashboard
widgets, or editor controls. EmDash has two plugin formats with different trust boundaries:
- Native plugins run as part of the host application and have its access.
- Standard-format plugins can run in an isolated runtime when you configure a sandbox runner and
grant the capabilities they need.

Review the [plugin formats](/plugins/creating-plugins/choosing-a-format/) before choosing or building
an extension.
## Reasons to choose another approach <a id="reasons-to-choose-another-approach"></a>
[Section titled “Reasons to choose another approach”](#reasons-to-choose-another-approach)

EmDash is unlikely to fit when the project is not built with Astro, all content must remain in the
source repository, or several unrelated frontends need a CMS that deploys independently. It also
adds operational work: the team is responsible for the database, media storage, backups, upgrades,
and the application that serves the admin panel.
If this model fits, follow [Create your first EmDash site](/getting-started/) for a local tutorial or
[Add EmDash to an existing Astro project](/existing-project/) for an existing application.