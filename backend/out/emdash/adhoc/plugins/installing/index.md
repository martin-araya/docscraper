---
title: Installing plugins | EmDash
source_url: https://docs.emdashcms.com/plugins/installing
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:21.551381Z'
content_hash: f387d5de3cb1636b79cbf88fad6372a0ca983a140e389241e4a21030b815fe02
breadcrumbs: []
parent: null
order: 75
license: null
---

# Installing plugins <a id="_top"></a>

Administrators can install sandboxed plugins from the [plugin registry](/plugins/registry/) or register npm packages in `astro.config.mjs`. Config-based plugins can run in the sandbox or in the site process.
## Prepare for admin installs <a id="prepare-for-admin-installs"></a>
[Section titled “Prepare for admin installs”](#prepare-for-admin-installs)

Registry installs require:
- An administrator account with the `plugins:manage` permission.
- [Configured storage](/deployment/storage/) for downloaded plugin bundles.
- An available sandbox runner.

On Cloudflare Workers, use `sandbox()` from `@emdash-cms/cloudflare`:
*astro.config.mjs*

```typescript
import { sandbox } from "@emdash-cms/cloudflare";import { defineConfig } from "astro/config";import emdash from "emdash/astro";
export default defineConfig({  integrations: [    emdash({      sandboxRunner: sandbox(),    }),  ],});
```

The Cloudflare runner uses Worker Loader to create a separate Worker for each plugin. It requires the Workers Paid plan and a `worker_loaders` binding named `LOADER`. Sandboxed plugins reach content, media, storage, network, and email APIs through `PluginBridge`, so the site’s Worker entry point must export that class.
The `*-cloudflare` templates export `PluginBridge` but leave the Worker Loader binding commented out, so new projects can deploy on the Workers free plan. Enable sandboxed plugins during scaffolding or follow the [Cloudflare sandbox setup](/deployment/plugin-sandbox/#cloudflare-workers) to add the binding later. The `sandbox()` helper reads the effective Wrangler config at build time, or selects the runner without a check when the project has a `cloudflare.config.ts`. Without `LOADER`, registry browsing remains available, but config-managed sandboxed plugins do not load and install or update requests return `SANDBOX_NOT_AVAILABLE`.
On Node.js, install the runner and its `workerd` peer dependency:
*Terminal window*

```bash
npm install @emdash-cms/sandbox-workerd workerd
```

The `workerd` process runs the plugin code separately from the Node.js server. Select the runner in the EmDash integration:
*astro.config.mjs*

```typescript
import { defineConfig } from "astro/config";import emdash from "emdash/astro";
export default defineConfig({  integrations: [    emdash({      sandboxRunner: "@emdash-cms/sandbox-workerd/sandbox",    }),  ],});
```

See [Plugin sandbox](/deployment/plugin-sandbox/) for development setup, runtime requirements, resource limits, and unavailable-runner errors on both platforms.
## Install from the registry <a id="install-from-the-registry"></a>
[Section titled “Install from the registry”](#install-from-the-registry)

1. Open **Registry** in the admin panel.
2. Search for a plugin and open its detail page.
3. Select a release and review its publisher, metadata, requested permissions, and verification status.
4. Select **Install**.
5. Review the verified release identifiers and permissions in the consent dialog, then confirm.

EmDash verifies the publisher’s current signed records and checks the downloaded bundle before loading it through the sandbox runner. The plugin appears under **Plugins**, where you can disable or configure it. See [The plugin registry](/plugins/registry/#install-a-registry-plugin) for the complete verification and trust model.
## Review permissions <a id="review-permissions"></a>
[Section titled “Review permissions”](#review-permissions)

The consent dialog shows every permission declared by the plugin. Common permissions include:
```mermaid
block-beta
columns 2
  h_0["<b>Permission</b>"]
  h_1["<b>Access granted</b>"]
  c_0_0["`content:read`"]
  c_0_1["Read site content"]
  c_1_0["`content:write`"]
  c_1_1["Create, update, and delete content"]
  c_2_0["`content:revisions:read`"]
  c_2_1["Read retained content revision history"]
  c_3_0["`schema:read`"]
  c_3_1["Read collection and field definitions"]
  c_4_0["`bylines:read`"]
  c_4_1["Read public byline profiles and content credits"]
  c_5_0["`redirects:read`"]
  c_5_1["Read redirect rules"]
  c_6_0["`redirects:write`"]
  c_6_1["Change where visitors are sent"]
  c_7_0["`media:read`"]
  c_7_1["Read safe metadata for ready media"]
  c_8_0["`media:bytes:read`"]
  c_8_1["Read the file contents and content hash of ready media"]
  c_9_0["`media:metadata:write`"]
  c_9_1["Change media alt text, captions, and focal points"]
  c_10_0["`media:write`"]
  c_10_1["Upload, replace, and delete media"]
  c_11_0["`network:request`"]
  c_11_1["Send requests to the plugin’s allowed host list"]
```

| Permission | Access granted |
|---|---|
| `content:read` | Read site content |
| `content:write` | Create, update, and delete content |
| `content:revisions:read` | Read retained content revision history |
| `schema:read` | Read collection and field definitions |
| `bylines:read` | Read public byline profiles and content credits |
| `redirects:read` | Read redirect rules |
| `redirects:write` | Change where visitors are sent |
| `media:read` | Read safe metadata for ready media |
| `media:bytes:read` | Read the file contents and content hash of ready media |
| `media:metadata:write` | Change media alt text, captions, and focal points |
| `media:write` | Upload, replace, and delete media |
| `network:request` | Send requests to the plugin’s allowed host list |


The dialog also identifies plugin routes exposed as Model Context Protocol (MCP) tools when a plugin declares them. See [Capabilities and security](/plugins/creating-plugins/capabilities/) for the complete permission model.
## Update a plugin <a id="update-a-plugin"></a>
[Section titled “Update a plugin”](#update-a-plugin)

1. Open **Plugins** in the admin panel.
2. Select **Check for updates**.
3. Select **Update** on a registry plugin with an available release.
4. Review the consent dialog, then confirm the update.

Registry updates require another confirmation when they add permissions or MCP tools, or when a route changes from authenticated to public. EmDash leaves the installed version in place until you approve the change.
Explicit updates move forward only. Updates that follow the registry’s latest release can roll back if the publisher withdraws the newest release. To return to an older release any other time, uninstall the plugin and install that version from its registry page. Uninstalling keeps the plugin’s stored data unless you choose to delete it.
## Uninstall a plugin <a id="uninstall-a-plugin"></a>
[Section titled “Uninstall a plugin”](#uninstall-a-plugin)

1. Open **Plugins** in the admin panel and expand the installed plugin.
2. Select **Uninstall**.
3. Select **Also delete plugin storage data** only if you do not need the plugin’s stored data for a later reinstall.
4. Confirm the uninstall.

EmDash removes the installed bundle and stops loading the plugin. Plugin storage data remains by default.
## Install from npm <a id="install-from-npm"></a>
[Section titled “Install from npm”](#install-from-npm)

Native plugins and config-managed sandboxed plugins install as npm dependencies. Follow the package’s instructions to choose `` plugins: [] `` or `` sandboxed: [] ``.
The following example registers the native Field Kit plugin:
*astro.config.mjs*

```typescript
import { defineConfig } from "astro/config";import emdash from "emdash/astro";import { fieldKitPlugin } from "@emdash-cms/plugin-field-kit";
export default defineConfig({  integrations: [    emdash({      plugins: [fieldKitPlugin()],    }),  ],});
```

Config-managed plugins change when you update the npm dependency and deploy the site. They cannot be installed or removed from the admin panel.
## Choose an install method <a id="choose-an-install-method"></a>
[Section titled “Choose an install method”](#choose-an-install-method)

```mermaid
block-beta
columns 4
  h_0["<b>-</b>"]
  h_1["<b>Registry</b>"]
  h_2["<b>npm with `` sandboxed: () ``</b>"]
  h_3["<b>npm with `` plugins: () ``</b>"]
  c_0_0["Install and update"]
  c_0_1["Admin panel"]
  c_0_2["Dependency change and deploy"]
  c_0_3["Dependency change and deploy"]
  c_1_0["Execution"]
  c_1_1["Configured sandbox runner"]
  c_1_2["Configured sandbox runner"]
  c_1_3["Site process"]
  c_2_0["Access to EmDash"]
  c_2_1["Only declared plugin APIs"]
  c_2_2["Only declared plugin APIs"]
  c_2_3["Declared plugin APIs plus direct process access"]
  c_3_0["Node.js APIs and direct `fetch()`"]
  c_3_1["Unavailable"]
  c_3_2["Unavailable"]
  c_3_3["Available"]
  c_4_0["React admin components"]
  c_4_1["Unavailable"]
  c_4_2["Unavailable"]
  c_4_3["Available"]
  c_5_0["Portable Text renderers"]
  c_5_1["Unavailable"]
  c_5_2["Unavailable"]
  c_5_3["Available"]
```

|   | Registry | npm with `` sandboxed: [] `` | npm with `` plugins: [] `` |
|---|---|---|---|
| Install and update | Admin panel | Dependency change and deploy | Dependency change and deploy |
| Execution | Configured sandbox runner | Configured sandbox runner | Site process |
| Access to EmDash | Only declared plugin APIs | Only declared plugin APIs | Declared plugin APIs plus direct process access |
| Node.js APIs and direct `fetch()` | Unavailable | Unavailable | Available |
| React admin components | Unavailable | Unavailable | Available |
| Portable Text renderers | Unavailable | Unavailable | Available |


Use a native plugin when it needs React admin components, Portable Text renderers, page fragments, or direct access to the site process. Use a sandboxed plugin when it can work through the declared [plugin APIs](/plugins/creating-plugins/choosing-a-format/).