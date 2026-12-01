---
title: Choosing a plugin format | EmDash
source_url: https://docs.emdashcms.com/plugins/creating-plugins/choosing-a-format
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:19.821687Z'
content_hash: f3ceadd75b2d3e6f0e68e856070ce1223ef18ad699ca0c9a6102ea9f1c91bc99
breadcrumbs: []
parent: null
order: 63
license: null
---

# Choosing a plugin format <a id="_top"></a>

EmDash plugins use one of two formats: **sandboxed** or **native**. Choose the format before writing the plugin because the authoring shape, installation path, and trust boundary differ.
Choose a sandboxed plugin unless the plugin needs a native-only integration. Sandboxed plugins can be published to the registry and installed from the admin UI. A native plugin is an npm package that a site operator installs in the project and adds to `astro.config.mjs` before redeploying.
## At a glance <a id="at-a-glance"></a>
[Section titled “At a glance”](#at-a-glance)

```mermaid
block-beta
columns 3
  h_0["<b>-</b>"]
  h_1["<b>Sandboxed</b>"]
  h_2["<b>Native</b>"]
  c_0_0["Authoring shape"]
  c_0_1["`emdash-plugin.jsonc` + `src/plugin.ts`"]
  c_0_2["`definePlugin()` descriptor"]
  c_1_0["Install method"]
  c_1_1["One-click from the admin registry"]
  c_1_2["`` npm install `` + edit `astro.config`"]
  c_2_0["Runs in"]
  c_2_1["An isolated runtime provided by a sandbox runner"]
  c_2_2["Same process as your Astro site"]
  c_3_0["Capability-gated `ctx` APIs"]
  c_3_1["Enforced by the sandbox bridge"]
  c_3_2["Gated by `PluginContext`, but not a security boundary"]
  c_4_0["Resource limits"]
  c_4_1["Runner limits for CPU, subrequests, and wall time; platform memory ceiling"]
  c_4_2["No per-plugin limits"]
  c_5_0["Network access"]
  c_5_1["`ctx.http`, restricted to declared access"]
  c_5_2["`ctx.http` follows declarations; native code can also call `fetch()`"]
  c_6_0["Direct `fetch()` / `process.env`"]
  c_6_1["Blocked by the runner"]
  c_6_2["Possible (plugin code shares the runtime)"]
  c_7_0["Distribution"]
  c_7_1["Signed release in the plugin registry"]
  c_7_2["npm package"]
  c_8_0["Admin UI"]
  c_8_1["Block Kit (JSON-described) routes"]
  c_8_2["React components, or Block Kit"]
  c_9_0["Settings UI"]
  c_9_1["Block Kit page + `ctx.settings`"]
  c_9_2["`admin.settingsSchema` (auto-form) or Block Kit"]
  c_10_0["Portable Text rendering components"]
  c_10_1["Not available"]
  c_10_2["`componentsEntry` provides Astro components"]
  c_11_0["Page metadata contributions"]
  c_11_1["`page:metadata` hook — meta/property tags, allowlisted `` rels, JSON-LD"]
  c_11_2["`page:metadata` hook (same surface)"]
  c_12_0["Page fragment injection"]
  c_12_1["Not available — meta/JSON-LD only via `page:metadata`"]
  c_12_2["`page:fragments` hook — inline scripts, external scripts, raw HTML"]
  c_13_0["Constructor options"]
  c_13_1["None — read settings from KV at runtime"]
  c_13_2["`options` on the descriptor"]
```

|   | Sandboxed | Native |
|---|---|---|
| Authoring shape | `emdash-plugin.jsonc` + `src/plugin.ts` | `definePlugin()` descriptor |
| Install method | One-click from the admin registry | `` npm install `` + edit `astro.config` |
| Runs in | An isolated runtime provided by a sandbox runner | Same process as your Astro site |
| Capability-gated `ctx` APIs | Enforced by the sandbox bridge | Gated by `PluginContext`, but not a security boundary |
| Resource limits | Runner limits for CPU, subrequests, and wall time; platform memory ceiling | No per-plugin limits |
| Network access | `ctx.http`, restricted to declared access | `ctx.http` follows declarations; native code can also call `fetch()` |
| Direct `fetch()` / `process.env` | Blocked by the runner | Possible (plugin code shares the runtime) |
| Distribution | Signed release in the plugin registry | npm package |
| Admin UI | Block Kit (JSON-described) routes | React components, or Block Kit |
| Settings UI | Block Kit page + `ctx.settings` | `admin.settingsSchema` (auto-form) or Block Kit |
| Portable Text rendering components | Not available | `componentsEntry` provides Astro components |
| Page metadata contributions | `page:metadata` hook — meta/property tags, allowlisted `<link>` rels, JSON-LD | `page:metadata` hook (same surface) |
| Page fragment injection | Not available — meta/JSON-LD only via `page:metadata` | `page:fragments` hook — inline scripts, external scripts, raw HTML |
| Constructor options | None — read settings from KV at runtime | `options` on the descriptor |


## Costs of a native plugin <a id="costs-of-a-native-plugin"></a>
[Section titled “Costs of a native plugin”](#costs-of-a-native-plugin)

Native plugins have a different installation and trust model:
- **Project-level installation.** Every site has to install your npm package, edit `astro.config.mjs`, and redeploy.
- **No isolation.** A bug in your plugin can crash the host process or burn its CPU budget. An unhandled rejection in a hook can take the surrounding request down with it.
- **Trust burden on the user.** Native plugins have the same access as the host site. Capability declarations alone cannot show everything their code can do.

If your plugin can do its job in the sandbox, it should.
## When to go native <a id="when-to-go-native"></a>
[Section titled “When to go native”](#when-to-go-native)

Choose native for features that need build-time integration with the host site:
1. **Custom React admin pages or widgets.** Sandboxed plugins describe their admin UI with Block Kit — a JSON schema that the admin renders on the plugin’s behalf. If you need full React (custom hooks, third-party components, complex state), you need native.
2. **Custom Portable Text block types.** Their editing configuration and Astro rendering components are loaded from the installed npm package. Only native plugins can provide that build-time surface.
3. **Injecting raw HTML, scripts, or stylesheets into public pages.** The `page:fragments` hook ships first-party code to visitors’ browsers — outside any sandbox boundary. It’s restricted to native plugins. Sandboxed plugins can still contribute to public pages through the `page:metadata` hook, which covers a lot of real use cases:

If your “page injection” need is structured data or SEO metadata, stay sandboxed and use `page:metadata`. If you actually need to ship JavaScript or HTML into the visitor’s browser, that’s the case for going native.

  - `meta` tags (`name` + `content`) — SEO descriptions, robots directives, Twitter cards
  - `property` tags — OpenGraph and other property-based meta
  - `link` tags with a security-locked rel allowlist (`canonical`, `alternate`, `author`, `license`, `nlweb`, `site.standard.document`) — `stylesheet`, `prefetch`, and similar resource-loading rels are deliberately not allowed
  - JSON-LD graphs

If none of these features apply, use the sandboxed format.
## Sandbox runners and platform support <a id="sandbox-runners-and-platform-support"></a>
[Section titled “Sandbox runners and platform support”](#sandbox-runners-and-platform-support)

The sandbox itself is pluggable. EmDash exposes a `sandboxRunner` config option and the runner decides how plugin code is isolated — there’s nothing Cloudflare-specific in the plugin format itself.
Two runners ship with EmDash: `sandbox()` from `@emdash-cms/cloudflare`, which runs each plugin as a Dynamic Worker through Cloudflare’s Worker Loader, and `@emdash-cms/sandbox-workerd/sandbox`, which runs plugins in a `workerd` child process on Node.js. [Plugin Sandbox](/deployment/plugin-sandbox/) covers the setup of each runner, the resource limits it enforces, and the differences between the two.
If no runner is configured, plugins listed under `` sandboxed: [] `` are not loaded. If the configured runner is unavailable on the current platform, they are not loaded either, and EmDash logs a warning at startup.
If you want a sandboxed plugin to run on a platform without a sandbox runner, move it from `` sandboxed: [] `` into the `` plugins: [] `` array — it’ll execute in-process. Capability declarations are still honoured (the same `PluginContext` factory gates `ctx.content`, `ctx.http`, and friends), but there is no isolation boundary, no resource limits, and a buggy or malicious plugin can call `fetch()` directly, read environment variables, or block the event loop. Without a sandbox runner active, treat every plugin as a native plugin for trust purposes.
## Next <a id="next"></a>
[Section titled “Next”](#next)
[Your first sandboxed plugin](/plugins/creating-plugins/your-first-plugin/)Build, register, and run a sandboxed content-save plugin.
[When to go native](/plugins/creating-native-plugins/your-first-native-plugin/)The three native-only features, in detail.