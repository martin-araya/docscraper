---
title: Migrating to the plugin CLI | EmDash
source_url: https://docs.emdashcms.com/plugins/creating-plugins/migrating-to-the-cli
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:18.944347Z'
content_hash: 44eadcffccd41324a151dbb1d08a218c51169306379cf266944430c71c558afd
breadcrumbs: []
parent: null
order: 68
license: null
---

# Migrating to the plugin CLI <a id="_top"></a>

This guide is for authors of **sandboxed** plugins written against the previous `definePlugin()` shape. Work through the breaking changes in order. None of them change how your hooks or routes behave at runtime; they change how the plugin is declared, built, and published.
For the full list of changes in each package, see its entry on the [releases page](https://github.com/emdash-cms/emdash/releases).
## Breaking changes <a id="breaking-changes"></a>
[Section titled “Breaking changes”](#breaking-changes)

### Renamed: `@emdash-cms/registry-cli` is now `@emdash-cms/plugin-cli` <a id="renamed-emdash-cmsregistry-cli-is-now-emdash-cmsplugin-cli"></a>
[Section titled “Renamed: @emdash-cms/registry-cli is now @emdash-cms/plugin-cli”](#renamed-emdash-cmsregistry-cli-is-now-emdash-cmsplugin-cli)

Earlier releases shipped the CLI as `@emdash-cms/registry-cli`, with an `emdash-registry` binary.
The package is now `@emdash-cms/plugin-cli` and the binary is `emdash-plugin`. The old package is no longer published.
#### What should I do? <a id="what-should-i-do"></a>
[Section titled “What should I do?”](#what-should-i-do)

Replace the dependency:
*Terminal window*

```sh
pnpm remove @emdash-cms/registry-clipnpm add -D @emdash-cms/plugin-cli
```

Replace `emdash-registry` with `emdash-plugin` everywhere you call it. Every subcommand keeps its name (`bundle`, `publish`, `login`, `whoami`, `switch`, `validate`), and `init`, `build`, and `dev` are added. See [The plugin CLI](/plugins/creating-plugins/cli/).
### Renamed: capability names use resource-first spelling <a id="renamed-capability-names-use-resource-first-spelling"></a>
[Section titled “Renamed: capability names use resource-first spelling”](#renamed-capability-names-use-resource-first-spelling)

Earlier manifests used capability names such as `read:content` and `network:fetch`. The authoring manifest accepts only the current names, although the runtime still normalizes legacy names in already-published bundles during the compatibility window.
#### What should I do? <a id="what-should-i-do-1"></a>
[Section titled “What should I do?”](#what-should-i-do-1)

Replace every legacy name in the manifest:
```mermaid
block-beta
columns 2
  h_0["<b>Earlier name</b>"]
  h_1["<b>Current name</b>"]
  c_0_0["`network:fetch`"]
  c_0_1["`network:request`"]
  c_1_0["`network:fetch:any`"]
  c_1_1["`network:request:unrestricted`"]
  c_2_0["`read:content`"]
  c_2_1["`content:read`"]
  c_3_0["`write:content`"]
  c_3_1["`content:write`"]
  c_4_0["`read:media`"]
  c_4_1["`media:read`"]
  c_5_0["`write:media`"]
  c_5_1["`media:write`"]
  c_6_0["`read:users`"]
  c_6_1["`users:read`"]
  c_7_0["`email:provide`"]
  c_7_1["`hooks.email-transport:register`"]
  c_8_0["`email:intercept`"]
  c_8_1["`hooks.email-events:register`"]
  c_9_0["`page:inject`"]
  c_9_1["`hooks.page-fragments:register`"]
```

| Earlier name | Current name |
|---|---|
| `network:fetch` | `network:request` |
| `network:fetch:any` | `network:request:unrestricted` |
| `read:content` | `content:read` |
| `write:content` | `content:write` |
| `read:media` | `media:read` |
| `write:media` | `media:write` |
| `read:users` | `users:read` |
| `email:provide` | `hooks.email-transport:register` |
| `email:intercept` | `hooks.email-events:register` |
| `page:inject` | `hooks.page-fragments:register` |


Use `network:request` with a non-empty `allowedHosts` list. Use `network:request:unrestricted` with an empty list only when an operator chooses the destination at runtime. [Capabilities and security](/plugins/creating-plugins/capabilities/) explains the current permissions and network rules.
### Changed: sandboxed plugins use an explicit `SandboxedPlugin` annotation <a id="changed-sandboxed-plugins-use-an-explicit-sandboxedplugin-annotation"></a>
[Section titled “Changed: sandboxed plugins use an explicit SandboxedPlugin annotation”](#changed-sandboxed-plugins-use-an-explicit-sandboxedplugin-annotation)

Earlier releases wrapped the plugin’s hooks and routes in `definePlugin()` imported from `emdash`, with each handler’s parameters annotated by hand.
A sandboxed plugin assigns its definition to a `SandboxedPlugin`-typed constant and exports that constant as default. Import the type from `emdash/plugin` with `` import type ``; the bundler erases that import. The same subpath also exports the lightweight `pluginRoute()` and `pluginResponse()` runtime helpers. TypeScript infers each handler’s `event` and `ctx` from the hook or route name, so handler parameters need no annotations. The explicit annotation also keeps generated declarations portable under isolated package-manager layouts.
#### What should I do? <a id="what-should-i-do-2"></a>
[Section titled “What should I do?”](#what-should-i-do-2)

Make four changes to the plugin’s source file. Replace the import:
```ts
import { definePlugin, type ContentHookEvent, type PluginContext } from "emdash";import type { SandboxedPlugin } from "emdash/plugin";
```

Replace the `definePlugin()` wrapper with an explicitly typed constant:
```ts
export default definePlugin({ /* hooks, routes */ });const plugin: SandboxedPlugin = { /* hooks, routes */ };
export default plugin;
```

Remove the parameter annotations from every handler:
```ts
handler: async (event: ContentHookEvent, ctx: PluginContext) => {handler: async (event, ctx) => {
```

The result is one default-exported object:
*src/plugin.ts*

```ts
import type { SandboxedPlugin } from "emdash/plugin";
const plugin: SandboxedPlugin = {  hooks: {    "content:beforeSave": {      handler: async (event, ctx) => {        return event.content;      },    },  },};
export default plugin;
```

To name an event type in a helper function, import it from `emdash/plugin`:
```ts
import type { ContentHookEvent, PluginContext } from "emdash/plugin";
```

A handler’s `event` is always the canonical type for that hook. Annotating a handler with a narrower interface no longer type-checks. Validate any fields you depend on at runtime with a `typeof` check or a guard, which is the correct approach for data that comes from outside the type system.
### Changed: a plugin is one `src/plugin.ts` plus `emdash-plugin.jsonc` <a id="changed-a-plugin-is-one-srcplugints-plus-emdash-pluginjsonc"></a>
[Section titled “Changed: a plugin is one src/plugin.ts plus emdash-plugin.jsonc”](#changed-a-plugin-is-one-srcplugints-plus-emdash-pluginjsonc)

Earlier releases split a plugin into two files: `src/index.ts` returned a `PluginDescriptor` (id, version, capabilities, storage, entrypoint), and `src/sandbox-entry.ts` held the hooks and routes.
A plugin is now one runtime file, `src/plugin.ts` (hooks and routes), and one hand-edited manifest, `emdash-plugin.jsonc` (identity and the trust contract). The `entrypoint` and `format` fields are gone; the build wires them up.
#### What should I do? <a id="what-should-i-do-3"></a>
[Section titled “What should I do?”](#what-should-i-do-3)

Move the hooks and routes into `src/plugin.ts` using the shape above. Move the descriptor’s metadata into `emdash-plugin.jsonc` next to `package.json`. The descriptor `id` becomes the manifest `slug`; `capabilities`, `allowedHosts`, and `storage` keep their shape; `version` is read from `package.json`, so omit it.
The following example shows the manifest equivalent of a descriptor that declared one storage collection:
*emdash-plugin.jsonc*

```jsonc
{  "$schema": "./node_modules/@emdash-cms/plugin-cli/schemas/emdash-plugin.schema.json",
  "slug": "plugin-hello",  "publisher": "did:plc:abc123def456",
  "license": "MIT",  "author": { "name": "Jane Doe", "url": "https://example.com" },  "security": { "email": "security@example.com" },
  "capabilities": [],  "allowedHosts": [],  "storage": { "events": { "indexes": ["timestamp"] } }}
```

See [The plugin manifest](/plugins/creating-plugins/manifest/) for every field, and [Publisher pinning](/plugins/creating-plugins/manifest/#publisher-pinning) for the `publisher` field.
In `package.json`, point the `"./sandbox"` export at the built runtime file:
```json
"./sandbox": "./dist/sandbox-entry.mjs""./sandbox": "./dist/plugin.mjs"
```

Add the manifest to `files` so it ships with the package:
```json
"files": ["dist"]"files": ["dist", "emdash-plugin.jsonc"]
```

### Changed: build with `` emdash-plugin build `` <a id="changed-build-with-emdash-plugin-build"></a>
[Section titled “Changed: build with emdash-plugin build”](#changed-build-with-emdash-plugin-build)

Earlier releases built the two source files with a hand-written `tsdown` script.
`` emdash-plugin build `` reads `emdash-plugin.jsonc` and `src/plugin.ts` and emits the `dist/` artifacts. `` emdash-plugin dev `` watches and rebuilds.
#### What should I do? <a id="what-should-i-do-4"></a>
[Section titled “What should I do?”](#what-should-i-do-4)

Replace the build script and add a watch script:
*package.json*

```json
"scripts": {  "build": "tsdown src/index.ts src/sandbox-entry.ts --format esm --dts --clean"  "build": "emdash-plugin build",  "dev": "emdash-plugin dev"}
```

Then validate and build:
*Terminal window*

```sh
emdash-plugin validateemdash-plugin build
```

### Removed: standard-format type and function exports from `emdash` <a id="removed-standard-format-type-and-function-exports-from-emdash"></a>
[Section titled “Removed: standard-format type and function exports from emdash”](#removed-standard-format-type-and-function-exports-from-emdash)

Earlier releases exported `StandardPluginDefinition`, `StandardHookHandler`, `StandardHookEntry`, `StandardRouteHandler`, `StandardRouteEntry`, and the function `isStandardPluginDefinition` from `emdash`.
These are removed. They were helper aliases for the previous `definePlugin` shape.
#### What should I do? <a id="what-should-i-do-5"></a>
[Section titled “What should I do?”](#what-should-i-do-5)

Use `SandboxedPlugin` from `emdash/plugin` for the same purpose. A sandboxed plugin’s exported definition is already typed by its `SandboxedPlugin` annotation, so there is no replacement for `isStandardPluginDefinition`; identify a plugin by its structure (`` { hooks?, routes? } ``) if you need to.
### Renamed: sandbox-runner handles use `SandboxedPluginInstance` <a id="renamed-sandbox-runner-handles-use-sandboxedplugininstance"></a>
[Section titled “Renamed: sandbox-runner handles use SandboxedPluginInstance”](#renamed-sandbox-runner-handles-use-sandboxedplugininstance)

This affects only authors of a custom `SandboxRunner`, such as `@emdash-cms/cloudflare`. Most plugin authors can skip it.
The author-facing `SandboxedPlugin` type is available from the `emdash/plugin` authoring entry point. The runtime handle returned by `SandboxRunner.load` is exported from `emdash` as `SandboxedPluginInstance`.
#### What should I do? <a id="what-should-i-do-6"></a>
[Section titled “What should I do?”](#what-should-i-do-6)

If you import `SandboxedPlugin` from `emdash` to type a sandbox runner or hold runtime plugin handles, change the import to `SandboxedPluginInstance`:
```ts
import type { SandboxedPlugin } from "emdash";import type { SandboxedPluginInstance } from "emdash";
```

## Tell your users <a id="tell-your-users"></a>
[Section titled “Tell your users”](#tell-your-users)

Sites that install your plugin also need to change their import. Point them at the new shape: drop the braces and the `()`.
*astro.config.mjs*

```js
import { helloPlugin } from "@my-org/plugin-hello";import hello from "@my-org/plugin-hello";
export default defineConfig({  integrations: [    emdash({      sandboxed: [helloPlugin()],      sandboxed: [hello],    }),  ],});
```

If your plugin accepted configuration through its factory, move that configuration to an admin settings page and read it from `ctx.settings`. Sandboxed plugin descriptors are plain objects and cannot receive constructor options. See [Settings](/plugins/creating-plugins/settings/).
## Verify the migrated plugin <a id="verify-the-migrated-plugin"></a>
[Section titled “Verify the migrated plugin”](#verify-the-migrated-plugin)

Run the plugin’s tests, validate the authoring manifest, and execute the complete build and bundle checks:
*Terminal window*

```sh
pnpm testpnpm exec emdash-plugin validatepnpm exec emdash-plugin buildpnpm exec emdash-plugin bundle --validate-only
```

Then install the local package into a development site and exercise each migrated hook and route. The build can confirm their names and shapes, but it cannot confirm that a route returns the intended data or that a hook preserves content correctly.
## Next <a id="next"></a>
[Section titled “Next”](#next)

- [The plugin manifest](/plugins/creating-plugins/manifest/)
- [The plugin CLI](/plugins/creating-plugins/cli/)
- [Your first sandboxed plugin](/plugins/creating-plugins/your-first-plugin/)