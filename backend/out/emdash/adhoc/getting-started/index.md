---
title: Create your first EmDash site | EmDash
source_url: https://docs.emdashcms.com/getting-started
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:19.497289Z'
content_hash: f2d65dd6597aa948224cf73a121bed4ebc00252d9907e3a92324735cfb6951f4
breadcrumbs: []
parent: null
order: 25
license: null
---

# Create your first EmDash site <a id="_top"></a>

This tutorial creates a Node.js site from the Starter template. The result uses SQLite and local
media storage, so you can complete the tutorial without a cloud account.
If you already have an Astro site, follow [Add EmDash to an existing Astro
project](/existing-project/) instead.
## Prerequisites <a id="prerequisites"></a>
[Section titled “Prerequisites”](#prerequisites)

Install Node.js 22.23.4 or later and npm. Check the installed Node.js version before continuing:
*Terminal window*

```bash
node --version
```

The command must report `v22.23.4` or a later version.
## Scaffold the site <a id="scaffold-the-site"></a>
[Section titled “Scaffold the site”](#scaffold-the-site)

1. Start the interactive scaffolder:
[npm](#tab-panel-0-0)[pnpm](#tab-panel-0-1)[yarn](#tab-panel-0-2)[bun](#tab-panel-0-3)Terminal window`` npm create emdash@latest ``Terminal window`` pnpm create emdash@latest ``Terminal window`` yarn create emdash ``Terminal window`` bun create emdash@latest ``
2. Choose the following options when prompted:

These choices create a general-purpose Node.js site with Posts and Pages. The scaffolder also
writes a generated `EMDASH_ENCRYPTION_KEY` to the gitignored `.env` file.
If dependency installation fails, the project files remain in place. Run the retry command
printed by the scaffolder before continuing.

  - **Project name:** `my-emdash-site`
  - **Where will you deploy?** **Node.js**
  - **Which template?** **Starter**
  - **Which package manager?** Keep the package manager detected from the command in step 1.
  - **Install dependencies?** **Yes**
3. Enter the project directory and start the development server:
[npm](#tab-panel-1-0)[pnpm](#tab-panel-1-1)[yarn](#tab-panel-1-2)[bun](#tab-panel-1-3)Terminal window`` cd my-emdash-sitenpm run dev ``Terminal window`` cd my-emdash-sitepnpm dev ``Terminal window`` cd my-emdash-siteyarn dev ``Terminal window`` cd my-emdash-sitebun dev ``
Keep this terminal open. Astro prints the local site URL, normally `http://localhost:4321/`.

## Complete setup <a id="complete-setup"></a>
[Section titled “Complete setup”](#complete-setup)

Open `http://localhost:4321/_emdash/admin/`. A new site redirects to the setup wizard.
1. Enter a **Site Title** and optional **Tagline**. Leave **Include sample content** selected so the
tutorial starts with the template’s Welcome post and About page, then select **Continue**.
2. Enter **Your Email** and an optional **Your Name**, then select **Continue**.
3. Register a passkey when the browser opens its credential prompt. After registration, select
**Open the dashboard**.

The dashboard opens with Posts and Pages in the navigation. The setup wizard has applied the
Starter template’s content model and sample content to the local SQLite database.
## Publish an edit <a id="publish-an-edit"></a>
[Section titled “Publish an edit”](#publish-an-edit)

1. Open **Posts**, then open **Welcome**.
2. Change the title to `` Hello from EmDash ``, then select **Save**.
3. Select **Publish changes** so the saved draft becomes the version shown to visitors.
4. Open `http://localhost:4321/` in another tab. The home page lists **Hello from EmDash**.

The Starter template calls `getEmDashCollection("posts")` when Astro renders the home page. Reloading
the page reads the published version from EmDash at runtime.
## How the generated site works <a id="how-the-generated-site-works"></a>
[Section titled “How the generated site works”](#how-the-generated-site-works)

The scaffold produces a normal Astro project with EmDash connected in three places.
`astro.config.mjs` enables server rendering and the Node.js adapter. It also registers React for the
admin panel and gives EmDash a SQLite database and a directory for uploaded media. The
`src/live.config.ts` file connects that database-backed content to Astro’s Live Content Collections.
The home page then queries the `posts` collection. Its query is equivalent to the following part of
the generated page:
*src/pages/index.astro*

```text
---import { getEmDashCollection } from "emdash";
const { entries: posts, cacheHint } = await getEmDashCollection("posts", {  orderBy: { published_at: "desc" },});
if (Astro.cache?.enabled) Astro.cache.set(cacheHint);---
<ul>  {posts.map((post) => <li>{post.data.title}</li>)}</ul>
```

`seed/seed.json` defines the Posts and Pages collections, their fields, and the sample content that
the setup wizard applied. During local development, EmDash reads that model and refreshes
`emdash-env.d.ts`, so your editor can check collection names and fields in query code.
The generated `.env` supplies the encryption key at runtime. It is separate from the SQLite file
that stores the model and content.
## Next steps <a id="next-steps"></a>
[Section titled “Next steps”](#next-steps)

Read [Architecture](/concepts/architecture/) for how these parts work together. To add EmDash to a
site that already exists, follow [Add EmDash to an existing Astro project](/existing-project/).
The [Querying content guide](/guides/querying-content/) covers filters, pagination, drafts, and error
handling. When the site is ready to leave your machine, deploy it to [Cloudflare
Workers](/deployment/cloudflare/) or [Node.js](/deployment/nodejs/).
The [Media library guide](/guides/media-library/) explains uploads, media fields, replacement, and
deletion.