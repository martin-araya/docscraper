---
title: AI Search | EmDash
source_url: https://docs.emdashcms.com/plugins/ai-search
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:22.626144Z'
content_hash: ae11c6afb6d49703f1adf96c0d8c4748f35ed3f03db01290f39d9b5f11fb4d4c
breadcrumbs: []
parent: null
order: 54
license: null
---

# AI Search <a id="_top"></a>

AI Search is a first-party native plugin that indexes published content into a [Cloudflare AI Search](https://developers.cloudflare.com/ai-search/) instance and serves search results to the site. It keeps the index current as content changes, and runs on Cloudflare Workers and Node.js.
## Installation <a id="installation"></a>
[Section titled “Installation”](#installation)

Install the package from npm:
*Terminal window*

```sh
pnpm add @emdash-cms/plugin-ai-search
```

Add `aiSearch()` to `plugins` in `astro.config.mjs`:
*astro.config.mjs*

```js
import { defineConfig } from "astro/config";import emdash from "emdash/astro";import { aiSearch } from "@emdash-cms/plugin-ai-search";
export default defineConfig({  integrations: [    emdash({      plugins: [aiSearch()],    }),  ],});
```

Then connect the plugin to AI Search with a Workers binding or an API token. When a site has both, the plugin uses the binding.
### Connect with a Workers binding <a id="connect-with-a-workers-binding"></a>
[Section titled “Connect with a Workers binding”](#connect-with-a-workers-binding)

On Cloudflare Workers, add an AI Search namespace binding to `wrangler.jsonc`:
*wrangler.jsonc*

```jsonc
{  "ai_search_namespaces": [{ "binding": "AI_SEARCH", "namespace": "default" }],}
```

### Connect with an API token <a id="connect-with-an-api-token"></a>
[Section titled “Connect with an API token”](#connect-with-an-api-token)

On any platform, the plugin can reach AI Search through the Cloudflare REST API. It needs your Cloudflare account ID and an API token with the **AI Search Edit** and **AI Search Run** account permissions. Create an [account API token](https://developers.cloudflare.com/fundamentals/api/get-started/account-owned-tokens/) under **Manage account** \> **Account API tokens** in the Cloudflare dashboard. Unlike a user token, it keeps working if the person who created it leaves the account. A user token with the same permissions also works.
Set the credentials as environment variables:
*.env*

```sh
EMDASH_AI_SEARCH_ACCOUNT_ID=your-account-idEMDASH_AI_SEARCH_API_TOKEN=your-api-token
```

Alternatively, enter them on the plugin’s settings page in the admin. EmDash stores the token encrypted, so saving it there requires `EMDASH_ENCRYPTION_KEY`; see [Secrets](/deployment/secrets/#the-encryption-key). An environment variable takes precedence over a value saved in the admin, and the admin shows that it is set without showing its value.
The plugin uses the account’s `default` namespace. To use another, set `EMDASH_AI_SEARCH_NAMESPACE`. Choose the namespace before building the index, because the plugin keeps its instance in that namespace. If you change it later, the settings page reports that the instance is missing. Choose **Edit setup** and finish it to create the instance and rebuild the index. Changing the account on the settings page does this automatically.
With an API token, indexing, the admin, and every visitor search make Cloudflare API requests, and Cloudflare [limits each token](https://developers.cloudflare.com/fundamentals/api/reference/limits/) to 1,200 requests every 5 minutes. A Workers binding does not count against that limit, so busy sites on Workers should use one.
To stay within the limit, indexing uses at most half of it, so building the index takes about an hour per 7,000 records. Each EmDash process also allows a visitor 30 searches a minute, counted by IP address. A self-hosted site behind a reverse proxy must configure [`trustedProxyHeaders`](/reference/configuration/#trustedproxyheaders) for the search limit to apply; without a trusted client IP, searches are not limited.
## Options <a id="options"></a>
[Section titled “Options”](#options)

```mermaid
block-beta
columns 3
  h_0["<b>Option</b>"]
  h_1["<b>Default</b>"]
  h_2["<b>Description</b>"]
  c_0_0["`binding`"]
  c_0_1["`AI_SEARCH`"]
  c_0_2["Name of the `ai_search_namespaces` binding in `wrangler.jsonc`."]
  c_1_0["`instance`"]
  c_1_1["`emdash`"]
  c_1_2["AI Search instance the plugin creates and owns inside the namespace."]
```

| Option | Default | Description |
|---|---|---|
| `binding` | `AI_SEARCH` | Name of the `ai_search_namespaces` binding in `wrangler.jsonc`. |
| `instance` | `emdash` | AI Search instance the plugin creates and owns inside the namespace. |


## Environment variables <a id="environment-variables"></a>
[Section titled “Environment variables”](#environment-variables)

```mermaid
block-beta
columns 2
  h_0["<b>Variable</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`EMDASH_AI_SEARCH_ACCOUNT_ID`"]
  c_0_1["Cloudflare account ID for the REST API."]
  c_1_0["`EMDASH_AI_SEARCH_API_TOKEN`"]
  c_1_1["Cloudflare API token with AI Search Edit and AI Search Run."]
  c_2_0["`EMDASH_AI_SEARCH_NAMESPACE`"]
  c_2_1["AI Search namespace for the REST API. Defaults to `default`."]
```

| Variable | Description |
|---|---|
| `EMDASH_AI_SEARCH_ACCOUNT_ID` | Cloudflare account ID for the REST API. |
| `EMDASH_AI_SEARCH_API_TOKEN` | Cloudflare API token with AI Search Edit and AI Search Run. |
| `EMDASH_AI_SEARCH_NAMESPACE` | AI Search namespace for the REST API. Defaults to `default`. |


The plugin ignores these variables when a Workers binding is available.
## Add search to the site <a id="add-search-to-the-site"></a>
[Section titled “Add search to the site”](#add-search-to-the-site)

Add the `AiSearch` component to a layout. It renders a search button and opens the search modal, also with `Cmd`/`Ctrl`+`K`, so render it once per page:
*src/layouts/Base.astro*

```text
---import { AiSearch } from "@emdash-cms/plugin-ai-search/astro";---
<AiSearch placeholder="Search content" />
```

## Build the index <a id="build-the-index"></a>
[Section titled “Build the index”](#build-the-index)

After deploying, open **AI Search** in the admin. If the plugin cannot reach AI Search yet, the page asks for an account ID and API token. The setup wizard then chooses the content to index, shows an example result address for each source, and builds the index when you select **Build index**. Search is live once the build starts, with results appearing as documents are indexed. Later content changes update the index automatically.