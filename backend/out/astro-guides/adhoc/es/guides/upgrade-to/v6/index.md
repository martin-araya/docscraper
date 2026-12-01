---
title: Upgrade to Astro v6 | Docs
source_url: https://docs.astro.build/es/guides/upgrade-to/v6
tech: astro-guides
version: adhoc
scraped_at: '2026-11-30T21:39:41.460807Z'
content_hash: f081365542edb91047afc3c4a1ee2777c11d3463d467c8165caf5a2d799d6e9b
breadcrumbs: []
parent: null
order: 166
license: null
source_type: file
extracted_at: '2026-11-30T21:39:41.460807+00:00'
---

# Upgrade to Astro v6 <a id="_top"></a>


	
	Esta página aún no está disponible en tu idioma.
This guide will help you migrate from Astro v5 to Astro v6.
Need to upgrade an older project to v5 first? See our [older migration guide](/en/guides/upgrade-to/v5/).
Need to see the v5 docs? Visit this [older version of the docs site (unmaintained v5.18.0 snapshot)](https://v5.docs.astro.build/).
## Upgrade Astro <a id="upgrade-astro"></a>
[Section titled “Upgrade Astro”](#upgrade-astro)

Update your project’s version of Astro to the latest version using your package manager:
- 
							[
								
								npm
							](#tab-panel-0-0)
						
- 
							[
								
								pnpm
							](#tab-panel-0-1)
						
- 
							[
								
								Yarn
							](#tab-panel-0-2)
						

*Terminal window*

```shell
# Upgrade Astro and official integrations togethernpx @astrojs/upgrade
```

*Terminal window*

```shell
# Upgrade Astro and official integrations togetherpnpm dlx @astrojs/upgrade
```

*Terminal window*

```shell
# Upgrade Astro and official integrations togetheryarn dlx @astrojs/upgrade
```

You can also [upgrade your Astro integrations manually](/en/guides/integrations/#manual-upgrading) if needed, and you may also need to upgrade other dependencies in your project.
Astro v6.0 includes [potentially breaking changes](#breaking-changes), as well as the removal and deprecation of some features.
If your project doesn’t work as expected after upgrading to v6.0, check this guide for an overview of all breaking changes and instructions on how to update your codebase.
See [the Astro changelog](https://github.com/withastro/astro/blob/main/packages/astro/CHANGELOG.md) for full release notes.
## Dependency Upgrades <a id="dependency-upgrades"></a>
[Section titled “Dependency Upgrades”](#dependency-upgrades)

Any major upgrades to Astro’s dependencies may cause breaking changes in your project.
### Node 22 <a id="node-22"></a>
[Section titled “Node 22”](#node-22)
[Implementación PR: feat!: drop node 18 and 20 (#14427)](https://github.com/withastro/astro/pull/14427)

Node 18 reached its End of Life in March 2025 and Node 20 reached its End of Life in April 2026.
Astro v6.0 drops Node 18 and Node 20 support entirely so that all Astro users can take advantage of Node’s more modern features.
#### What should I do? <a id="what-should-i-do"></a>
[Section titled “What should I do?”](#what-should-i-do)

Check that both your development environment and your deployment environment are using **Node `22.12.0` or higher**.
1. Check your local version of Node using:

*Terminal window*

```sh
node -v
```
2. Check your [deployment environment’s](/en/guides/deploy/) own documentation to verify that they support Node 22.
You can specify Node `22.12.0` for your Astro project either in a dashboard configuration setting or a `.nvmrc` file.

*.nvmrc*

```bash
22.12.0
```

### Vite 7.0 <a id="vite-70"></a>
[Section titled “Vite 7.0”](#vite-70)
[Implementación PR: feat: update vite (#14445)](https://github.com/withastro/astro/pull/14445)

Astro v6.0 upgrades to Vite v7.0 as the development server and production bundler.
#### What should I do? <a id="what-should-i-do-1"></a>
[Section titled “What should I do?”](#what-should-i-do-1)

If you are using Vite-specific plugins, configuration, or APIs, check the [Vite migration guide](https://vite.dev/guide/migration) for their breaking changes and upgrade your project as needed.
Using [Astro’s `getViteConfig()` helper](/en/guides/testing/#vitest) requires at least Vitest v3.2 or v4.1 beta 5.
### Vite Environment API <a id="vite-environment-api"></a>
[Section titled “Vite Environment API”](#vite-environment-api)
[Implementación PR: feat: integrate vite environments (#14306)](https://github.com/withastro/astro/pull/14306)

Astro v6.0 introduces significant changes to how Astro manages different runtime environments (client, server, and prerender) after an internal refactor to use [Vite’s new Environments API](https://vite.dev/guide/api-environment).
#### What should I do? <a id="what-should-i-do-2"></a>
[Section titled “What should I do?”](#what-should-i-do-2)

Integration and adapter maintainers should pay special attention to changes affecting these parts of the Integration API and Adapter API (full details included below with other breaking changes to these APIs):
- [Rollup output file name config path](#changed-rollup-output-file-name-config-path-vite-config)
- [integration hooks and HMR access patterns](#changed-integration-hooks-and-hmr-access-patterns-integration-api)
- [`SSRManifest` structure](#changed-ssrmanifest-interface-structure-adapter-api)
- [generating routes with `RouteData`](#removed-routedatagenerate-adapter-api)
- [routes with percent-encoded percent signs (e.g. `%25`)](#removed-percent-encoding-in-routes)
- [`astro:ssr-manifest` virtual module](#removed-astrossr-manifest-virtual-module-integration-api)
- [`NodeApp` from `astro/app/node`](#deprecated-nodeapp-from-astroappnode-adapter-api)
- [`loadManifest()` and `loadApp()` from `astro/app/node`](#deprecated-loadmanifest-and-loadapp-from-astroappnode-adapter-api)
- [`createExports()` and `start()`](#deprecated-createexports-and-start-adapter-api)

### Zod 4 <a id="zod-4"></a>
[Section titled “Zod 4”](#zod-4)

Astro v6.0 upgrades to Zod 4, a major dependency update that may require changes to custom Zod schemas in your project.
#### What should I do? <a id="what-should-i-do-3"></a>
[Section titled “What should I do?”](#what-should-i-do-3)

If you have custom Zod schemas in your `content.config.ts` or other configuration files, you’ll need to update them for Zod 4. Refer to the [Zod migration guide](https://zod.dev/v4/changelog) for detailed changes in the Zod API.
Notably, [many `string()` formats have been deprecated](https://zod.dev/v4/changelog#deprecates-email-etc) (e.g. `z.string().email()`, `z.string().url()`), and their APIs have been moved to the top-level `z` namespace. You may need to update how you validate form input for your Astro Actions:
*src/actions/index.ts*

```ts
email: z.string().email(),email: z.email(),
```

Additionally, Zod has made some [changes to handling error messages](https://zod.dev/v4/changelog#error-customization) and has dropped support for a custom `errorsMap` which was useful to redefine or translate your error messages. You may need to update any custom error messages:
*src/actions/index.ts*

```ts
z.string().min(5, { message: "Too short." });z.string().min(5, { error: "Too short." });
```

Also, if you use [`.default()` with transforms](https://zod.dev/v4/changelog#default-updates), you may need to update your schemas. In Zod 4, default values must match the output type (after transforms), not the input type. The default value short-circuits parsing when the input is `undefined`:
*src/content.config.ts*

```ts
import { z } from 'astro/zod';
const blog = defineCollection({  schema: z.object({    // Zod 3: default matched input type (string)    views: z.string().transform(Number).default("0"),    // Zod 4: default must match output type (number)    views: z.string().transform(Number).default(0),  })});
```

For the old behavior where defaults are parsed, use the new `.prefault()` method.
These are only some of the many changes upgrading from Zod 3 to Zod 4. If you encounter any issues with your Zod schemas after upgrading to Astro 6, please consult the [Zod 4 changelog](https://zod.dev/v4/changelog) for complete upgrade guidance.
Additionally, a [community codemod](https://github.com/nicoespeon/zod-v3-to-v4), which can potentially automate some of these changes when migrating from Zod 3 to Zod 4, is also available.
You can ensure you’re using the same version of Zod that Astro uses internally by [importing Zod from `astro/zod`](#deprecated-astroschema-and-z-from-astrocontent).
```ts
import { z } from 'astro/zod';
```
See more about [the `astro/zod` module](/en/reference/modules/astro-zod/).

### Shiki 4.0 <a id="shiki-40"></a>
[Section titled “Shiki 4.0”](#shiki-40)
[Implementación PR: chore(deps): update shiki to v4 (#15726)](https://github.com/withastro/astro/pull/15726)

Astro v6.0 upgrades to Shiki v4.0 for syntax highlighting.
#### What should I do? <a id="what-should-i-do-4"></a>
[Section titled “What should I do?”](#what-should-i-do-4)

If you are using Shiki-specific APIs, check the [Shiki migration guide](https://shiki.style/blog/v4) for their breaking changes and upgrade your project as needed.
### Official Astro integrations <a id="official-astro-integrations"></a>
[Section titled “Official Astro integrations”](#official-astro-integrations)

All of [Astro’s official server adapters](/en/guides/on-demand-rendering/#server-adapters) have also updated to a new major version to accompany the upgrade to Vite v7.0 with Vite’s Environment API as the development server and production bundler.
In particular, Astro’s Cloudflare adapter has undergone significant changes, and breaking changes to your existing Cloudflare setup are expected.
See the [Cloudflare adapter upgrade instructions](/en/guides/integrations-guide/cloudflare/#upgrading-to-v13-and-astro-6) for detailed migration guidance.
#### What should I do? <a id="what-should-i-do-5"></a>
[Section titled “What should I do?”](#what-should-i-do-5)

If you are using an Astro adapter for on-demand rendering or other platform-specific features, please check your specific adapter’s changelog for upgrade guidance:
- [`@astrojs/cloudflare` CHANGELOG](https://github.com/withastro/astro/blob/next/packages/integrations/cloudflare/CHANGELOG.md)
- [`@astrojs/netlify` CHANGELOG](https://github.com/withastro/astro/blob/next/packages/integrations/netlify/CHANGELOG.md)
- [`@astrojs/node` CHANGELOG](https://github.com/withastro/astro/blob/next/packages/integrations/node/CHANGELOG.md)
- [`@astrojs/vercel` CHANGELOG](https://github.com/withastro/astro/blob/next/packages/integrations/vercel/CHANGELOG.md)

## Legacy <a id="legacy"></a>
[Section titled “Legacy”](#legacy)

The following features are now considered legacy features. They should function normally but are no longer recommended and are in maintenance mode. They will see no future improvements and documentation will not be updated. These features will eventually be deprecated, and then removed entirely.
### Legacy: content collections backwards compatibility <a id="legacy-content-collections-backwards-compatibility"></a>
[Section titled “Legacy: content collections backwards compatibility”](#legacy-content-collections-backwards-compatibility)

In Astro 5.x, projects could delay upgrading to the new Content Layer API introduced for content collections because of some existing automatic backwards compatibility that was not previously behind a flag. This meant that it was possible to upgrade from Astro 4 to Astro 5 without updating your content collections, even if you had not enabled the `legacy.collections` flag. Projects would continue to build, and no errors or warnings would be displayed.
Astro v6.0 removes this automatic legacy content collections support, along with [the `legacy.collections` flag](#removed-legacy-content-collections). All content collections must now use [the Content Layer API introduced in Astro v5.0](https://astro.build/blog/content-layer-deep-dive/) that powers all content collections.
#### What should I do? <a id="what-should-i-do-6"></a>
[Section titled “What should I do?”](#what-should-i-do-6)

If you experience content collections errors after updating to v6, [check your project for any removed legacy features](#if-you-have) that may need updating to the Content Layer API.
See [the Astro v5 upgrade guide](/en/guides/upgrade-to/v5/#legacy-v20-content-collections-api) for detailed instructions on upgrading legacy collections to the new Content Layer API.
If you are unable to update immediately, you can enable [the `legacy.collectionsBackwardsCompat` flag](/en/reference/legacy-flags/#collectionsbackwardscompat) as a temporary migration helper:
*astro.config.mjs*

```js
export default defineConfig({  legacy: {    collectionsBackwardsCompat: true,  },});
```

This flag preserves some legacy v4 content collections features:
- Supports the legacy configuration file `src/content/config.ts`
- Supports `` type: 'content' `` and `` type: 'data' `` without loaders
- Preserves legacy entry API: `entry.slug` and `entry.render()`
- Uses path-based entry IDs instead of slug-based IDs

**This is a temporary migration helper.** Migrate your collections to the Content Layer API as soon as possible, then disable this flag.
## Deprecated <a id="deprecated"></a>
[Section titled “Deprecated”](#deprecated)

The following deprecated features are no longer supported and are no longer documented. Please update your project accordingly.
Some deprecated features may temporarily continue to function until they are completely removed. Others may silently have no effect, or throw an error prompting you to update your code.
### Deprecated: `Astro` in `getStaticPaths()` <a id="deprecated-astro-in-getstaticpaths"></a>
[Section titled “Deprecated: Astro in getStaticPaths()”](#deprecated-astro-in-getstaticpaths)
[Implementación PR: feat: deprecate Astro in getStaticPaths (#14432)](https://github.com/withastro/astro/pull/14432)

In Astro 5.x, it was possible to access an `Astro` object inside `getStaticPaths()`. However, despite being typed the same as the `Astro` object accessible in the frontmatter, this object only had `site` and `generator` properties. This could lead to confusion about which `Astro` object properties were available inside `getStaticPaths()`.
Astro 6.0 deprecates this object for `getStaticPaths()` to avoid confusion and improves error handling when attempting to access `Astro` values that are unavailable. Using `Astro.site` or `Astro.generator` within `getStaticPaths()` will now log a deprecation warning, and accessing any other property will throw a specific error with a helpful message. In a future major version, this object will be removed entirely, and accessing `Astro.site` or `Astro.generator` will also throw an error.
#### What should I do? <a id="what-should-i-do-7"></a>
[Section titled “What should I do?”](#what-should-i-do-7)

Update your `getStaticPaths()` function if you were attempting to access any `Astro` properties inside its scope. Remove `Astro.generator` entirely, and replace all occurrences of `Astro.site` with `import.meta.env.SITE`:
*src/pages/blog/\[slug\].astro*

```text
---import { getPages } from "../../../utils/data";
export async function getStaticPaths() {  console.log(Astro.generator);  return getPages(Astro.site);  return getPages(import.meta.env.SITE);}---
```
Read more about [built-in environment variables such as `import.meta.env.SITE`](/en/guides/environment-variables/#default-environment-variables) that are accessible when [using `getStaticPaths()` to dynamically generate static routes](/en/guides/routing/#static-ssg-mode).

### Deprecated: `import.meta.env.ASSETS_PREFIX` <a id="deprecated-importmetaenvassets_prefix"></a>
[Section titled “Deprecated: import.meta.env.ASSETS\_PREFIX”](#deprecated-importmetaenvassets_prefix)
[Implementación PR: feat: deprecate import.meta.env.ASSETS\_PREFIX (#14461)](https://github.com/withastro/astro/pull/14461)

In Astro 5.x, it was possible to access `build.assetsPrefix` in your Astro config via the built-in environment variable `import.meta.env.ASSETS_PREFIX`. However, Astro v5.7.0 introduced the `astro:config` virtual module to expose a non-exhaustive, serializable, type-safe version of the Astro configuration which included access to `build.assetsPrefix` directly. This became the preferred way to access the prefix for Astro-generated asset links when set, although the environment variable still existed.
Astro 6.0 deprecates this variable in favor of `build.assetsPrefix` from the `astro:config/server` module.
#### What should I do? <a id="what-should-i-do-8"></a>
[Section titled “What should I do?”](#what-should-i-do-8)

Replace any occurrences of `import.meta.env.ASSETS_PREFIX` with the `build.assetsPrefix` import from `astro:config/server`. This is a drop-in replacement to provide the existing value, and no other changes to your code should be necessary:
```ts
import { someLogic } from "./utils"import { build } from "astro:config/server"
someLogic(import.meta.env.ASSETS_PREFIX)someLogic(build.assetsPrefix)
```
Read more about the [`astro:config` virtual module](/en/reference/modules/astro-config/).

### Deprecated: `astro:schema` and `z` from `astro:content` <a id="deprecated-astroschema-and-z-from-astrocontent"></a>
[Section titled “Deprecated: astro:schema and z from astro:content”](#deprecated-astroschema-and-z-from-astrocontent)
[Implementación PR: feat!: consolidate zod export (#14923)](https://github.com/withastro/astro/pull/14923)

In Astro 5.x, `astro:schema` was introduced as an alias of `astro/zod`. `z` was also exported from `astro:content` for convenience. However this occasionally created confusion for users who were unsure about where they should be importing from.
Astro 6.0 deprecates `astro:schema` and `z` from `astro:content` in favor of `astro/zod`.
#### What should I do? <a id="what-should-i-do-9"></a>
[Section titled “What should I do?”](#what-should-i-do-9)

Replace any occurrences of `astro:schema` with `astro/zod`:
```ts
import { z } from "astro:schema"import { z } from "astro/zod"
```

Remove `z` from your `astro:content` imports and import `z` separately from `astro/zod` instead:
*src/content.config.ts*

```ts
import { defineCollection, z } from "astro:content"import { defineCollection } from "astro:content"import { z } from "astro/zod"
```
See more about [defining collection schemas with Zod](/en/guides/content-collections/#defining-datatypes-with-zod).

### Deprecated: exposed `astro:transitions` internals <a id="deprecated-exposed-astrotransitions-internals"></a>
[Section titled “Deprecated: exposed astro:transitions internals”](#deprecated-exposed-astrotransitions-internals)
[Implementación PR: feat!: deprecate transitions exports (#14989)](https://github.com/withastro/astro/pull/14989)

In Astro 5.x, some internals were exported from `astro:transitions` and `astro:transitions/client` that were not meant to be exposed for public use.
Astro 6.0 removes the following functions and types as exports from the `astro:transitions` and `astro:transitions/client` virtual modules. These can no longer be imported in your project files:
- `createAnimationScope()`
- `isTransitionBeforePreparationEvent()`
- `isTransitionBeforeSwapEvent()`
- `TRANSITION_BEFORE_PREPARATION`
- `TRANSITION_AFTER_PREPARATION`
- `TRANSITION_BEFORE_SWAP`
- `TRANSITION_AFTER_SWAP`
- `TRANSITION_PAGE_LOAD`

#### What should I do? <a id="what-should-i-do-10"></a>
[Section titled “What should I do?”](#what-should-i-do-10)

Remove any occurrences of `createAnimationScope()`:
```ts
import { createAnimationScope } from 'astro:transitions';
```

Update any occurrences of the other deprecated exports:
```ts
import {  isTransitionBeforePreparationEvent,  TRANSITION_AFTER_SWAP,} from 'astro:transitions/client';
console.log(isTransitionBeforePreparationEvent(event));console.log(event.type === 'astro:before-preparation');
console.log(TRANSITION_AFTER_SWAP);console.log('astro:after-swap');
```
Learn more about all utilities available in the [View Transitions Router API Reference](/en/reference/modules/astro-transitions/).

### Deprecated: session driver string signature <a id="deprecated-session-driver-string-signature"></a>
[Section titled “Deprecated: session driver string signature”](#deprecated-session-driver-string-signature)
[Implementación PR: feat(sessions): drivers (#15006)](https://github.com/withastro/astro/pull/15006)

In Astro 5.x, any [unstorage provider](https://unstorage.unjs.io/drivers) name or a custom entrypoint could be provided to define a session driver, and options were also provided directly to the `session` configuration. However, we felt that this API was limited and inconsistent with other parts of the Astro config.
Astro 6.0 deprecates the driver string signature and options in favor of a new object shape.
#### What should I do? <a id="what-should-i-do-11"></a>
[Section titled “What should I do?”](#what-should-i-do-11)

Update your session config to use the newly exported `sessionDrivers`:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config'import { defineConfig, sessionDrivers } from 'astro/config'
export default defineConfig({  session: {    driver: 'redis',    options: {      url: process.env.REDIS_URL    },    driver: sessionDrivers.redis({      url: process.env.REDIS_URL    }),    cookie: {      secure: true    },    ttl: 3600  }})
```
Learn more about [available session drivers](/en/reference/session-driver-reference/#building-a-session-driver).

### Deprecated: `NodeApp` from `astro/app/node` (Adapter API) <a id="deprecated-nodeapp-from-astroappnode-adapter-api"></a>
[Section titled “Deprecated: NodeApp from astro/app/node (Adapter API)”](#deprecated-nodeapp-from-astroappnode-adapter-api)
[Implementación PR: feat: deprecate NodeApp (#15535)](https://github.com/withastro/astro/pull/15535)

In Astro 5.x, adapters could implement their server entrypoint using `App` for standard web requests/responses, or `NodeApp` for node requests/responses.
Astro 6.0 deprecates `NodeApp` in favor of `createApp()` and new utilities: `createRequest()` and `writeResponse()`. This allows a more consistent API while preserving the same features as before. It also deprecates the `NodeAppHeadersJson` type.
#### What should I do? <a id="what-should-i-do-12"></a>
[Section titled “What should I do?”](#what-should-i-do-12)

If you have built an adapter, update any usage of `NodeApp` with `createApp()`:
*my-adapter/server.js*

```js
import { NodeApp } from 'astro/app/node';
export function createExports(manifest) {  const app = new NodeApp(manifest);
  const handler = async (req, res) => {    const response = await app.render(req);    await NodeApp.writeResponse(response, res);  };
  return { handler };}import { createApp } from 'astro/app/entrypoint';import { createRequest, writeResponse } from 'astro/app/node';
const app = createApp();
export const handler = async (req, res) => {  const request = createRequest(req);  const response = await app.render(request);  await writeResponse(response, res);}
```
Learn more about [the `astro/app/node` module](/en/reference/modules/astro-app/#imports-from-astroappnode).

### Deprecated: `loadManifest()` and `loadApp()` from `astro/app/node` (Adapter API) <a id="deprecated-loadmanifest-and-loadapp-from-astroappnode-adapter-api"></a>
[Section titled “Deprecated: loadManifest() and loadApp() from astro/app/node (Adapter API)”](#deprecated-loadmanifest-and-loadapp-from-astroappnode-adapter-api)
[Implementación PR: feat: deprecate NodeApp (#15535)](https://github.com/withastro/astro/pull/15535)

In Astro 5.x, the `astro/app/node` exposed `loadManifest()` and `loadApp()` utilities to allow loading the SSR manifest or a `NodeApp` instance from a `URL` instance. However, these were not documented and are no longer recommended usage with the v6 Adapter API.
Astro 6.0 deprecates both functions.
#### What should I do? <a id="what-should-i-do-13"></a>
[Section titled “What should I do?”](#what-should-i-do-13)

If you have built an adapter, remove `loadManifest()` and replace `loadApp()` by `createApp()`:
*my-adapter/server.js*

```js
import { loadManifest, loadApp, NodeApp } from 'astro/app/node';
const manifest = await loadManifest(new URL(import.meta.url));const app1 = new NodeApp(loadManifest);const app2 = await loadApp(new URL(import.meta.url));import { createApp } from 'astro/app/entrypoint';
const app = createApp();
```
Learn more about [the `astro/app/entrypoint` module](/en/reference/modules/astro-app/#imports-from-astroappentrypoint).

### Deprecated: `createExports()` and `start()` (Adapter API) <a id="deprecated-createexports-and-start-adapter-api"></a>
[Section titled “Deprecated: createExports() and start() (Adapter API)”](#deprecated-createexports-and-start-adapter-api)
[Implementación PR: feat: improve naming of new adapter api (#15461)](https://github.com/withastro/astro/pull/15461)

In Astro 5.x, adapters had to provide the exports required by the host in their server entrypoint using a `createExports()` function before passing them to `setAdapter()` as an `exports` list.
Astro 6.0 introduces a simpler yet more powerful way of making server entrypoints. This relies on passing a new option `` entrypointResolution: "auto" `` to `setAdapter()`.
However, for backwards compatibility with existing adapters, the default value of `entrypointResolution` (`"explicit"`) mimics Astro 5.x API behavior. This means that your adapters can continue to function until you can fully migrate your adapter to the `auto` value, as shown below.
Note that `` entrypointResolution: "explicit" `` (maintaining v5 API behavior) is considered deprecated usage, but the option has been provided so that no immediate change to your adapter is required and to allow adapter authors time to update. This option will be removed in a future major version in favor of all adapters using `` entrypointResolution: "auto" ``.
#### What should I do? <a id="what-should-i-do-14"></a>
[Section titled “What should I do?”](#what-should-i-do-14)

If you are an adapter author with a public repository and [include the `astro-adapter` keyword in your `package.json`](/en/guides/integrations/#categories), the Astro core team will attempt to make a PR to your repository directly to help you migrate your code if you have not yet followed the steps below.
If you are seeing warnings because you are using a community adapter that is not yet updated, please reach out to the adapter author directly to let them know. It is ultimately their responsibility to update their adapters. You can also let the Astro core team know in the [`#integrations` channel of our Discord](https://astro.build/chat) and we will attempt to help the adapter author upgrade.
If you have built an adapter, follow these steps to remove the legacy v5 behavior:
1. Update your `setAdapter()`: set `` entrypointResolution: "auto" ``, remove `exports` and `args`

*my-adapter.mjs*

```js
setAdapter({  // ...  entrypointResolution: 'auto',  exports: ['handler'],  args: { assets: config.build.assets }})
```
2. Update your server entrypoint to provide any required exports without `createExports()`:

*my-adapter/server.js*

```js
import { App } from 'astro/app';
export function createExports(manifest) {  const app = new App(manifest);
  const handler = (event, context) => {    // ...  };
  return { handler };}import { createApp } from 'astro/app/entrypoint';
const app = createApp();
export const handler = (event, context) => {  // ...}
```
3. If your adapter provides a `start()` function, update your server entrypoint to call the code directly:

*my-adapter/server.js*

```js
import { App } from 'astro/app';
export function start(manifest) {  const app = new App(manifest);
  addEventListener('fetch', event => {    // ...  });}import { createApp } from 'astro/app/entrypoint';
const app = createApp();
addEventListener('fetch', event => {  // ...});
```
4. If you were relying on `args`, [create a virtual module to pass the build time configuration](/en/reference/adapter-reference/#passing-build-time-configuration) and import them from the virtual module instead:

*my-adapter/server.js*

```js
export function createExports(manifest, { assets }) {  // ...}import { assets } from 'virtual:@example/my-adapter:config';
```
Learn more about [the Adapter API](/en/reference/adapter-reference/).

## Removed <a id="removed"></a>
[Section titled “Removed”](#removed)

The following features have now been entirely removed from the code base and can no longer be used. Some of these features may have continued to work in your project even after deprecation. Others may have silently had no effect.
Projects now containing these removed features will be unable to build, and there will no longer be any supporting documentation prompting you to remove these features.
### Removed: legacy content collections <a id="removed-legacy-content-collections"></a>
[Section titled “Removed: legacy content collections”](#removed-legacy-content-collections)
[Implementación PR: fix: remove legacy content collections (#14407)](https://github.com/withastro/astro/pull/14407)

In Astro 5.x, it was still possible to use [the original Content Collections API first introduced in Astro v2.0](https://astro.build/blog/introducing-content-collections/), **either through a `legacy` configuration flag or via built-in backwards compatibility**. These methods allowed you to upgrade to Astro v5 even if you were not yet ready or able to update your existing content collections to those powered by the new Content Layer API.
Astro v6.0 removes this previously deprecated Content Collections API support entirely, including the `legacy.collections` flag **and some existing backwards compatibility that was not previously behind a flag**. All content collections must now use [the Content Layer API introduced in Astro v5.0](https://astro.build/blog/content-layer-deep-dive/) that powers all content collections. **No backwards compatibility support is available.**
#### What should I do? <a id="what-should-i-do-15"></a>
[Section titled “What should I do?”](#what-should-i-do-15)

If you had previously enabled the legacy flag, you must remove it.
*astro.config.mjs*

```ts
import { defineConfig } from 'astro/config';
export default defineConfig({  legacy: {    collections: true,  }})
```

Additionally, if you did not upgrade your collections for Astro v5.0, ensure that your content collections are **fully updated** for the new API.
Astro v5.x included some automatic backwards compatibility to allow content collections to continue to work even if they had not been updated to use the new API. Therefore, your v5 collections may contain one or more legacy features that need updating to the newer API for v6, even if your project was previously error-free.
If you have [content collections errors](/en/reference/error-reference/#content-collection-errors) or warnings after upgrading to v6, use the following list to help you identify and upgrade any legacy features that may exist in your code.
##### If you have… <a id="if-you-have"></a>
[Section titled “If you have…”](#if-you-have)

> **no content collections configuration file**

Create 
`src/content.config.ts`
 and 
[define your collections](/en/guides/content-collections/#defining-build-time-content-collections)
 in it.

> **a configuration file located at `src/content/config.ts` / ([`LegacyContentConfigError`](/en/reference/errors/legacy-content-config-error/))**

Rename and move this file to 
`src/content.config.ts`

> **a collection that does not define a `loader` / ([`ContentCollectionMissingALoaderError`](/en/reference/errors/content-collection-missing-loader/))**

Import [Astro’s built-in `glob()` loader](/en/guides/content-collections/#the-glob-loader) and define the `pattern` and `base` for your collection entries:
*src/content.config.ts*

```ts
import { defineCollection } from 'astro:content';import { z } from 'astro/zod';import { glob } from 'astro/loaders';
const blog = defineCollection({  loader: glob({ pattern: '**/[^_]*.{md,mdx}', base: "./src/data/blog" }),  schema: z.object({    title: z.string(),    description: z.string(),    pubDate: z.coerce.date(),    updatedDate: z.coerce.date().optional(),  }),});
```

> **a collection that defines a collection type (`` type: 'content' `` or `` type: 'data' ``) / ([`ContentCollectionInvalidTypeError`](/en/reference/errors/content-collection-invalid-type/))**

There are no longer different types of collections. This must be deleted from your collection definition.

*src/content.config.ts*

```ts
import { defineCollection } from 'astro:content';import { z } from 'astro/zod';import { glob } from 'astro/loaders';
const blog = defineCollection({  // For content layer you no longer define a `type`  type: 'content',  loader: glob({ pattern: '**/[^_]*.{md,mdx}', base: "./src/data/blog" }),  schema: z.object({    title: z.string(),    description: z.string(),    pubDate: z.coerce.date(),    updatedDate: z.coerce.date().optional(),  }),});
```

> **legacy collection querying methods `getDataEntryById()` and `getEntryBySlug()` / ([`GetEntryDeprecationError`](/en/reference/errors/get-entry-deprecation-error/))**

Replace both methods with 
[`getEntry()`](/en/reference/modules/astro-content/#getentry)
.

> **legacy collection querying and rendering methods that depend on a `slug` property / ([`ContentSchemaContainsSlugError`](/en/reference/errors/content-schema-contains-slug-error/))**

Previously, the 
`id`
 was based on the filename, and there was a 
`slug`
 property that could be used in a URL. Now the 
[`CollectionEntry`](/en/reference/modules/astro-content/#collectionentry)
`id`
 is a slug. If you need access to the filename (previously available as the 
`id`
), use the 
`filePath`
 property. Replace instances of 
`slug`
 with 
`id`
:

*src/pages/\[slug\].astro*

```text
---export async function getStaticPaths() {  const posts = await getCollection('blog');  return posts.map((post) => ({    params: { slug: post.slug },    params: { slug: post.id },    props: post,  }));}---
```

> **content rendered using `entry.render()`**

Collection entries no longer have a 
`render()`
 method. Instead, import the 
`render()`
 function from 
`astro:content`
 and use 
`render(entry)`
:

*src/pages/index.astro*

```text
---import { getEntry, render } from 'astro:content';
const post = await getEntry('pages', 'homepage');
const { Content, headings } = await post.render();const { Content, headings } = await render(post);---<Content />
```
 See [the Astro v5 upgrade guide](/en/guides/upgrade-to/v5/#legacy-v20-content-collections-api) for previous guidance about backwards compatibility of legacy collections in Astro v5 and full step-by-step instructions for upgrading legacy collections to the new Content Layer API.

### Removed: `` <ViewTransitions /> `` component <a id="removed-viewtransitions--component"></a>
[Section titled “Removed: \<ViewTransitions /\> component”](#removed-viewtransitions--component)
[Implementación PR: Remove deprecated ViewTransitions component (#14400)](https://github.com/withastro/astro/pull/14400)

In Astro 5.0, the `` <ViewTransitions /> `` component was renamed to `` <ClientRouter /> `` to clarify the role of the component. The new name makes it more clear that the features you get from Astro’s `` <ClientRouter /> `` routing component are slightly different from the native CSS-based MPA router. However, a deprecated version of the `` <ViewTransitions /> `` component still existed and may have functioned in Astro 5.x.
Astro 6.0 removes the `` <ViewTransitions /> `` component entirely and it can no longer be used in your project. Update to the `` <ClientRouter /> `` component to continue to use these features.
#### What should I do? <a id="what-should-i-do-16"></a>
[Section titled “What should I do?”](#what-should-i-do-16)

Replace all occurrences of the `ViewTransitions` import and component with `ClientRouter`:
*src/layouts/MyLayout.astro*

```text
import { ViewTransitions } from 'astro:transitions';import { ClientRouter } from 'astro:transitions';
<html>  <head>    ...    <ViewTransitions />    <ClientRouter />  </head></html>
```
Read more about [view transitions and client-side routing in Astro](/en/guides/view-transitions/).

### Removed: `emitESMImage()` <a id="removed-emitesmimage"></a>
[Section titled “Removed: emitESMImage()”](#removed-emitesmimage)
[Implementación PR: feat!: remove emitESMImage() (#14426)](https://github.com/withastro/astro/pull/14426)

In Astro 5.6.2, the `emitESMImage()` function was deprecated in favor of `emitImageMetadata()`, which removes two deprecated arguments that were not meant to be exposed for public use: `_watchMode` and `experimentalSvgEnabled`.
Astro 6.0 removes `emitESMImage()` entirely. Update to `emitImageMetadata()` to keep your current behavior.
#### What should I do? <a id="what-should-i-do-17"></a>
[Section titled “What should I do?”](#what-should-i-do-17)

Replace all occurrences of the `emitESMImage()` with `emitImageMetadata()` and remove unused arguments:
```ts
import { emitESMImage } from 'astro/assets/utils';import { emitImageMetadata } from 'astro/assets/utils';
const imageId = '/images/photo.jpg';const result = await emitESMImage(imageId, false, false);const result = await emitImageMetadata(imageId);
```
Read more about [`emitImageMetadata()`](/en/reference/modules/astro-assets/#emitimagemetadata).

### Removed: `Astro.glob()` <a id="removed-astroglob"></a>
[Section titled “Removed: Astro.glob()”](#removed-astroglob)
[Implementación PR: feat!: remove Astro.glob (#14421)](https://github.com/withastro/astro/pull/14421)

In Astro 5.0, `Astro.glob()` was deprecated in favor of using `getCollection()` to query your collections, and `import.meta.glob()` to query other source files in your project.
Astro 6.0 removes `Astro.glob()` entirely. Update to `import.meta.glob()` to keep your current behavior.
#### What should I do? <a id="what-should-i-do-18"></a>
[Section titled “What should I do?”](#what-should-i-do-18)

Replace all use of `Astro.glob()` with `import.meta.glob()`. Note that `import.meta.glob()` no longer returns a `Promise`, so you may have to update your code accordingly. You should not require any updates to your [glob patterns](/en/guides/imports/#glob-patterns).
*src/pages/blog.astro*

```text
---const posts = await Astro.glob('./posts/*.md');const posts = Object.values(import.meta.glob('./posts/*.md', { eager: true }));---
{posts.map((post) => <li><a href={post.url}>{post.frontmatter.title}</a></li>)}
```

Where appropriate, consider using [content collections](/en/guides/content-collections/) to organize your content, which has its own newer, more performant querying functions.
You may also wish to consider using glob packages from NPM, such as [`fast-glob`](https://www.npmjs.com/package/fast-glob).
Learn more about [importing files with `import.meta.glob`](/en/guides/imports/#importmetaglob).
### Removed: exposed `astro:actions` internals <a id="removed-exposed-astroactions-internals"></a>
[Section titled “Removed: exposed astro:actions internals”](#removed-exposed-astroactions-internals)
[Implementación PR: refactor: cleanup public actions API (#14844)](https://github.com/withastro/astro/pull/14844)

In Astro 5.x, some internals were exported from `astro:actions` that were not meant to be exposed for public use.
Astro 6.0 removes the following functions, classes and types as exports from the `astro:actions` virtual module. These can no longer be imported in your project files:
- `ACTION_ERROR_CODES`
- `ActionInputError`
- `appendForwardSlash`
- `astroCalledServerError`
- `callSafely`
- `deserializeActionResult`
- `formDataToObject`
- `getActionQueryString`
- `serializeActionResult`
- `` type Actions ``
- `` type ActionAccept ``
- `` type AstroActionContext ``
- `` type SerializedActionResult ``

#### What should I do? <a id="what-should-i-do-19"></a>
[Section titled “What should I do?”](#what-should-i-do-19)

Replace all imports of `serializeActionResult()` and `deserializeActionResult()` with `getActionContext()`. These two methods are now available through `getActionContext()`:
*src/middleware.ts*

```ts
import { defineMiddleware } from 'astro:middleware';import { serializeActionResult, deserializeActionResult } from 'astro:actions';import { getActionContext } from 'astro:actions';
export const onRequest = defineMiddleware(async (context, next) => {  const { serializeActionResult, deserializeActionResult } = getActionContext(context);  // ...});
```

Remove any occurrences of the other removed exports:
```ts
import {  ACTION_ERROR_CODES,  ActionInputError,  appendForwardSlash,  astroCalledServerError,  callSafely,  formDataToObject,  getActionQueryString,  type Actions,  type ActionAccept,  type AstroActionContext,  type SerializedActionResult,} from 'astro:actions';
```
Learn more about all utilities available in the [Actions API Reference](/en/reference/modules/astro-actions/).

### Removed: Percent-Encoding in routes <a id="removed-percent-encoding-in-routes"></a>
[Section titled “Removed: Percent-Encoding in routes”](#removed-percent-encoding-in-routes)
[Implementación PR: feat: integrate vite environments (#14306)](https://github.com/withastro/astro/pull/14306)

In Astro 5.x, it was possible to include a percent-encoded percent sign (`%25`) in filenames.
Astro 6.0 removes support for the characters `%25` in filenames for security reasons. This restriction prevents encoding-based security bypasses where `%25` decodes to `%`, potentially leading to ambiguous or invalid encoding sequences.
#### What should I do? <a id="what-should-i-do-20"></a>
[Section titled “What should I do?”](#what-should-i-do-20)

If you have route files with `%25` in the filename, rename them to use a different character:
*Terminal window*

```bash
src/pages/test%25file.astrosrc/pages/test-file.astro
```

### Removed: `astro:ssr-manifest` virtual module (Integration API) <a id="removed-astrossr-manifest-virtual-module-integration-api"></a>
[Section titled “Removed: astro:ssr-manifest virtual module (Integration API)”](#removed-astrossr-manifest-virtual-module-integration-api)
[Implementación PR: feat: integrate vite environments (#14306)](https://github.com/withastro/astro/pull/14306)

In Astro 5.x, the deprecated `astro:ssr-manifest` virtual module could still be used to access configuration values.
Astro 6.0 removes the `astro:ssr-manifest` virtual module entirely. It is no longer used by integrations or internally by Astro. The manifest is now passed directly through integration hooks and adapter APIs rather than through a virtual module. For build-specific manifest data, use the `astro:build:ssr` integration hook, which receives the manifest as a parameter.
#### What should I do? <a id="what-should-i-do-21"></a>
[Section titled “What should I do?”](#what-should-i-do-21)

If your integration or code imports from `astro:ssr-manifest`, use `astro:config/server` instead to access configuration values:
```ts
import { manifest } from 'astro:ssr-manifest';import { srcDir, outDir, root } from 'astro:config/server';// Use srcDir, outDir, root, etc. for configuration values
```
Learn more about [the `astro:config` virtual module](/en/reference/modules/astro-config/).

### Removed: `RouteData.generate()` (Adapter API) <a id="removed-routedatagenerate-adapter-api"></a>
[Section titled “Removed: RouteData.generate() (Adapter API)”](#removed-routedatagenerate-adapter-api)
[Implementación PR: feat: integrate vite environments (#14306)](https://github.com/withastro/astro/pull/14306)

In Astro 5.x, routes could be generated using the `generate()` method on `RouteData`.
Astro 6.0 removes `RouteData.generate()` because route generation is now handled internally by Astro.
#### What should I do? <a id="what-should-i-do-22"></a>
[Section titled “What should I do?”](#what-should-i-do-22)

Remove any calls to `route.generate()` in your code. This method is no longer needed:
```ts
const generated = route.generate(params);
```
Learn more about [the Adapter API](/en/reference/adapter-reference/).

### Removed: `routes` on `astro:build:done` hook (Integration API) <a id="removed-routes-on-astrobuilddone-hook-integration-api"></a>
[Section titled “Removed: routes on astro:build:done hook (Integration API)”](#removed-routes-on-astrobuilddone-hook-integration-api)
[Implementación PR: feat: cleanup integration api (#14446)](https://github.com/withastro/astro/pull/14446)

In Astro 5.0, accessing `routes` on the `astro:build:done` hook was deprecated.
Astro 6.0 removes the `routes` array passed to this hook entirely. Instead, the `astro:routes:resolved` hook should be used.
#### What should I do? <a id="what-should-i-do-23"></a>
[Section titled “What should I do?”](#what-should-i-do-23)

Remove any instance of `routes` passed to `astro:build:done` and replace it with the new `astro:routes:resolved` hook. Access `distURL` on the newly exposed `assets` map:
*my-integration.mjs*

```js
const integration = () => {    let routes    return {        name: 'my-integration',        hooks: {            'astro:routes:resolved': (params) => {                routes = params.routes            },            'astro:build:done': ({                routes                assets            }) => {                for (const route of routes) {                    const distURL = assets.get(route.pattern)                    if (distURL) {                        Object.assign(route, { distURL })                    }                }                console.log(routes)            }        }    }}
```
Learn more about [the Integration API `astro:routes:resolved` hook](/en/reference/integrations-reference/#astroroutesresolved) for building integrations.

### Removed: `entryPoints` on `astro:build:ssr` hook (Integration API) <a id="removed-entrypoints-on-astrobuildssr-hook-integration-api"></a>
[Section titled “Removed: entryPoints on astro:build:ssr hook (Integration API)”](#removed-entrypoints-on-astrobuildssr-hook-integration-api)
[Implementación PR: feat: cleanup integration api (#14446)](https://github.com/withastro/astro/pull/14446)

In Astro 5.0, [`functionPerRoute` was deprecated](/en/guides/upgrade-to/v5/#deprecated-functionperroute-adapter-api). That meant that `entryPoints` on the `astro:build:ssr` hook was always empty.
Astro 6.0 removes the `entryPoints` map passed to this hook entirely.
#### What should I do? <a id="what-should-i-do-24"></a>
[Section titled “What should I do?”](#what-should-i-do-24)

Remove any instance of `entryPoints` passed to `astro:build:ssr`:
*my-integration.mjs*

```js
const integration = () => {    return {        name: 'my-integration',        hooks: {            'astro:build:ssr': (params) => {                someLogic(params.entryPoints)            },        }    }}
```

### Removed: old `app.render()` signature (Adapter API) <a id="removed-old-apprender-signature-adapter-api"></a>
[Section titled “Removed: old app.render() signature (Adapter API)”](#removed-old-apprender-signature-adapter-api)
[Implementación PR: feat: clean deprecated APIs (#14462)](https://github.com/withastro/astro/pull/14462)

In Astro 4.0, the `app.render()` signature that allowed passing `routeData` and `locals` as optional arguments was deprecated in favor of a single optional `renderOptions` argument.
Astro 6.0 removes this signature entirely. Attempting to pass these separate arguments will now cause an error in your project.
#### What should I do? <a id="what-should-i-do-25"></a>
[Section titled “What should I do?”](#what-should-i-do-25)

Review your `app.render()` calls and pass `routeData` and `locals` as properties of an object instead of as multiple independent arguments:
*my-adapter/entrypoint.ts*

```ts
app.render(request, routeData, locals)app.render(request, { routeData, locals })
```
Learn more about the [Adapter API](/en/reference/adapter-reference/).

### Removed: `app.setManifestData()` (Adapter API) <a id="removed-appsetmanifestdata-adapter-api"></a>
[Section titled “Removed: app.setManifestData() (Adapter API)”](#removed-appsetmanifestdata-adapter-api)
[Implementación PR: chore(astro)!: remove app.setManifestData() (#14758)](https://github.com/withastro/astro/pull/14758)

In Astro 5.0, the `app.setManifestData()` method was available on `App` and `NodeApp`, but is no longer used nor needed.
Astro 6.0 removes this method entirely.
#### What should I do? <a id="what-should-i-do-26"></a>
[Section titled “What should I do?”](#what-should-i-do-26)

Remove any call to `app.setManifestData()`. If you need to update the manifest, create a new `App` instance.
Learn more about the [Adapter API](/en/reference/adapter-reference/).
### Removed: `handleForms` prop for the `` <ClientRouter /> `` component <a id="removed-handleforms-prop-for-the-clientrouter--component"></a>
[Section titled “Removed: handleForms prop for the \<ClientRouter /\> component”](#removed-handleforms-prop-for-the-clientrouter--component)
[Implementación PR: feat: clean deprecated APIs (#14462)](https://github.com/withastro/astro/pull/14462)

In Astro 4.0, the `handleForms` prop of the `` <ClientRouter /> `` component was deprecated, as it was no longer necessary to opt in to handling `submit` events for `form` elements. This functionality has been built in by default and the property, if still included in your project, silently had no impact on form submission.
Astro 6.0 removes this prop entirely and it now must be removed to avoid errors in your project.
#### What should I do? <a id="what-should-i-do-27"></a>
[Section titled “What should I do?”](#what-should-i-do-27)

Remove the `handleForms` property from your `` <ClientRouter /> `` component if it exists. It has provided no additional functionality, and so removing it should not change any behavior in your project:
*src/pages/index.astro*

```text
---import { ClientRouter } from "astro:transitions";---<html>  <head>    <ClientRouter handleForms />  </head>  <body>    <!-- stuff here -->  </body></html>
```
Learn more about [transitions with forms](/en/guides/view-transitions/#transitions-with-forms).

### Removed: `prefetch()` `with` option <a id="removed-prefetch-with-option"></a>
[Section titled “Removed: prefetch() with option”](#removed-prefetch-with-option)
[Implementación PR: feat: clean deprecated APIs (#14462)](https://github.com/withastro/astro/pull/14462)

In Astro 4.8.4, the `with` option of the programmatic `prefetch()` function was deprecated in favor of a more sensible default behavior that no longer required specifying the priority of prefetching for each page.
Astro 6.0 removes this option entirely and it is no longer possible to configure the priority of prefetching by passing the `with` option. Attempting to do so will now cause errors.
By default, Astro’s prefetching now uses an automatic approach that will always try to use `` <link rel="prefetch> `` if supported, or will fall back to `fetch()`.
#### What should I do? <a id="what-should-i-do-28"></a>
[Section titled “What should I do?”](#what-should-i-do-28)

Review your `prefetch()` calls and remove the `with` option if it still exists:
```ts
prefetch('/about', { with: 'fetch' });prefetch('/about');
```
Learn more about [prefetching](/en/guides/prefetch/).

### Removed: `rewrite()` from Actions context <a id="removed-rewrite-from-actions-context"></a>
[Section titled “Removed: rewrite() from Actions context”](#removed-rewrite-from-actions-context)
[Implementación PR: feat!: remove rewrite from action context (#14477)](https://github.com/withastro/astro/pull/14477)

In Astro 5.5.6, the `ActionAPIContext.rewrite()` method was deprecated because custom endpoints should be used instead of rewrites.
Astro 6.0 removes the `rewrite()` method from `ActionAPIContext` entirely and it may no longer be used.
#### What should I do? <a id="what-should-i-do-29"></a>
[Section titled “What should I do?”](#what-should-i-do-29)

Review your Actions handlers and remove any call to `rewrite()`:
*src/actions/index.ts*

```ts
import { defineAction } from 'astro:actions';import { z } from 'astro/zod';
export const server = {  getGreeting: defineAction({    input: z.object({      // ...    }),    handler: async (input, context) => {      context.rewrite('/')      // ...    }  })}
```
Learn more about [rewrites](/en/guides/routing/#rewrites).

### Removed: schema function signature (Content Loader API) <a id="removed-schema-function-signature-content-loader-api"></a>
[Section titled “Removed: schema function signature (Content Loader API)”](#removed-schema-function-signature-content-loader-api)
[Implementación PR: feat: loader.createSchema() (#14759)](https://github.com/withastro/astro/pull/14759)

In Astro 5.x, a content loader could choose to define a schema as a function instead of defining a Zod schema object for validation. This is useful to dynamically generate the schema based on the configuration options or by introspecting an API.
Astro 6.0 removes this signature and introduces a new `createSchema()` property as a replacement for those who still want to dynamically define a schema in their content loader.
Providing a schema function in the old way will log a warning message that the loader’s schema is being ignored, but otherwise the loader will continue to work as if no schema had been provided. In a future major version, loaders that provide a schema function will throw an error and cannot be used.
#### What should I do? <a id="what-should-i-do-30"></a>
[Section titled “What should I do?”](#what-should-i-do-30)

If you are building a content loader and using a function to dynamically return a collection `schema` property, you must remove your existing function and use the new `createSchema()` property to define your schema instead.
For example, you can reproduce Astro’s previous behavior by using `zod-to-ts` directly with `createSchema()` and any previous function logic:
```ts
import type { Loader } from 'astro/loaders'import { createTypeAlias, zodToTs } from 'zod-to-ts'import { getSchemaFromApi } from './utils'
function myLoader() {  return {    name: 'my-loader',    load: async (context) => {      // ...    },    schema: async () => await getSchemaFromApi(),    createSchema: async () => {      const schema = await getSchemaFromApi()      const identifier = 'Entry'      const { node } = zodToTs(schema, identifier)      const typeAlias = createTypeAlias(node, identifier)
      return {        schema,        types: `export ${typeAlias}`      }    }  } satisfies Loader}
```
Learn more about [`createSchema()`](/en/reference/content-loader-reference/#loadercreateschema) in the Content Loader API reference.

### Removed: session `test` driver <a id="removed-session-test-driver"></a>
[Section titled “Removed: session test driver”](#removed-session-test-driver)
[Implementación PR: feat(sessions): drivers (#15006)](https://github.com/withastro/astro/pull/15006)

In Astro 5.x, the internal session `test` driver was exported in the Astro config types, but it was not meant to be exposed for public use.
Astro 6.0 removes the session `test` driver as it is no longer used internally to test `context.session`.
#### What should I do? <a id="what-should-i-do-31"></a>
[Section titled “What should I do?”](#what-should-i-do-31)

It is unlikely that you are using this internal API. If you do, you must remove any usage of the session `test` driver:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config'import { createMockStorage } from './utils'
export default defineConfig({  session: {    driver: 'test',    options: {      mockStorage: createMockStorage()    }  }})
```
Learn more about the [Session Driver API](/en/reference/session-driver-reference/).

### Removed: support for CommonJS config files <a id="removed-support-for-commonjs-config-files"></a>
[Section titled “Removed: support for CommonJS config files”](#removed-support-for-commonjs-config-files)
[Implementación PR: Drop cjs config support (#15192)](https://github.com/withastro/astro/pull/15192)

In Astro 5.x, the Astro config file could use any of the following extensions: `.mjs`, `.js`, `.ts`, `.mts`, `.cjs` and `.cts`.
Astro 6.0 removes `.cjs` and `.cts` extensions.
#### What should I do? <a id="what-should-i-do-32"></a>
[Section titled “What should I do?”](#what-should-i-do-32)

If you have a `astro.config.cjs` or `astro.config.cts` file, update it to use of the supported extensions: `.mjs`, `.js`, `.ts` or `.mts`.
Learn more about the [Astro config file](/en/guides/configuring-astro/#the-astro-config-file).
### Experimental Flags <a id="experimental-flags"></a>
[Section titled “Experimental Flags”](#experimental-flags)

Experimental flags allow you to opt in to features while they are in early development. Astro may also use experimental flags to test breaking changes to default behavior. The following experimental flags have been removed in Astro 6.0 and are now stable, or the new default behavior.
Remove these experimental flags from your Astro config if you were previously using them:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';
export default defineConfig({  experimental: {    csp: true,    fonts: true,    liveContentCollections: true,    preserveScriptOrder: true,    staticImportMetaEnv: true,    headingIdCompat: true,    failOnPrerenderConflict: true  },})
```

#### Experimental features now stable: <a id="experimental-features-now-stable"></a>
[Section titled “Experimental features now stable:”](#experimental-features-now-stable)

- `csp` (See the [`security.csp` configuration reference](/en/reference/configuration-reference/#securitycsp) to learn more about Content Security Policy.)
- `fonts` (See the updated [fonts guide](/en/guides/fonts/) to learn more about adding custom fonts to your project.)
- `liveContentCollections` (See the updated [content collections docs](/en/guides/content-collections/) to learn more about live collections.)
- `failOnPrerenderConflict` (See the new [`prerenderConflictBehavior`](/en/reference/configuration-reference/#prerenderconflictbehavior) configuration option.)

#### New default or recommended behavior: <a id="new-default-or-recommended-behavior"></a>
[Section titled “New default or recommended behavior:”](#new-default-or-recommended-behavior)

- `preserveScriptOrder` (See below for breaking changes to [default `<script>` and `<style>` behavior](#changed-script-and-style-tags-are-rendered-in-the-order-they-are-defined).)
- `staticImportMetaEnv` (See below for breaking changes to [`import.meta.env`](#changed-importmetaenv-values-are-always-inlined).)
- `headingIdCompat` (See below for breaking changes to [Markdown heading ID generation](#changed-markdown-heading-id-generation).)
Read about exciting new features and more in [the v6.0 Blog post](https://astro.build/blog/astro-6/).

## Changed Defaults <a id="changed-defaults"></a>
[Section titled “Changed Defaults”](#changed-defaults)

Some default behavior has changed in Astro v6.0 and your project code may need updating to account for these changes.
In most cases, the only action needed is to review your existing project’s deployment and ensure that it continues to function as you expect, making updates to your code as necessary. In some cases, there may be a configuration setting to allow you to continue to use the previous default behavior.
### Changed: `i18n.routing.redirectToDefaultLocale` default value <a id="changed-i18nroutingredirecttodefaultlocale-default-value"></a>
[Section titled “Changed: i18n.routing.redirectToDefaultLocale default value”](#changed-i18nroutingredirecttodefaultlocale-default-value)
[Implementación PR: feat(astro)!: update i18n.redirectToDefaultLocale default (#14406)](https://github.com/withastro/astro/pull/14406)

In Astro v5.0, the `i18n.routing.redirectToDefaultLocale` default value was `true`. When combined with the `i18n.routing.prefixDefaultLocale` default value of `false`, the resulting redirects could cause infinite loops.
In Astro v6.0, `i18n.routing.redirectToDefaultLocale` now defaults to `false`. Additionally, it can now only be used if `i18n.routing.prefixDefaultLocale` is set to `true`.
#### What should I do? <a id="what-should-i-do-33"></a>
[Section titled “What should I do?”](#what-should-i-do-33)

Review your Astro `i18n` config as you may now need to explicitly set values for `redirectToDefaultLocale` and `prefixDefaultLocale` to recreate your project’s previous behavior.
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';
export default defineConfig({  i18n: {    routing: {      prefixDefaultLocale: true,      redirectToDefaultLocale: true    }  }})
```

If you are using manual routing, you may also need to update your middleware configuration:
*src/middleware.js*

```js
import { middleware } from "astro:i18n"; // Astro's own i18n routing config
export const onRequest = middleware({  prefixDefaultLocale: false,  prefixDefaultLocale: true,  redirectToDefaultLocale: true,})
```
Learn more about [Internationalization routing](/en/guides/internationalization/#routing).

### Changed: `<script>` and `<style>` tags are rendered in the order they are defined <a id="changed-script-and-style-tags-are-rendered-in-the-order-they-are-defined"></a>
[Section titled “Changed: \<script\> and \<style\> tags are rendered in the order they are defined”](#changed-script-and-style-tags-are-rendered-in-the-order-they-are-defined)
[Implementación PR: feat: stabilize experimental preserveScriptOrder option (#14480)](https://github.com/withastro/astro/pull/14480)

In Astro v5.5, the `experimental.preserveScriptOrder` flag was introduced to render multiple `<style>` and `<script>` tags in the same order as they were declared in the source code. Astro 5.x reversed their order in your generated HTML output. This could give unexpected results, for example, CSS styles being overridden by earlier defined style tags when your site was built.
Astro 6.0 removes this experimental flag and makes this the new default behavior in Astro: scripts and styles are now rendered in the order defined in your code.
#### What should I do? <a id="what-should-i-do-34"></a>
[Section titled “What should I do?”](#what-should-i-do-34)

If you were previously using this experimental feature, you must [remove this experimental flag from your configuration](#experimental-flags) as it no longer exists.
Review your `<script>` and `<style>` tags to make sure they behave as desired. You may need to reverse their order:
*src/components/MyComponent.astro*

```text
<p>I am a component</p><style>  body {    background: red;    background: yellow;  }</style><style>  body {    background: yellow;    background: red;  }</style><script>    console.log("hello")    console.log("world")</script><script>    console.log("world!")    console.log("hello!")</script>
```
Read more about [using `script`](/en/guides/client-side-scripts/) and [`style`](/en/guides/styling/) tags.

### Changed: how responsive image styles are emitted <a id="changed-how-responsive-image-styles-are-emitted"></a>
[Section titled “Changed: how responsive image styles are emitted”](#changed-how-responsive-image-styles-are-emitted)
[Implementación PR: support responsive images (#15407)](https://github.com/withastro/astro/pull/15407)

In Astro 5.x, images were computed at runtime and the `fit` and `pos` responsive image styles were injected in a `style` attribute. This did not allow compatibility with Astro’s Content Security Policy (CSP) for many reasons.
Astro 6 generates image styles inside a virtual module at build time based on project configuration, resulting in a hash class and `data-*` attributes to apply responsive styling to your images.
#### What should I do? <a id="what-should-i-do-35"></a>
[Section titled “What should I do?”](#what-should-i-do-35)

Visually inspect your images to ensure that they are rendering as expected. This is an implementation detail that should not affect the expected use of responsive images.
However, if you were relying on the inline styles previously generated for your images:
```html
<img style="--fit: <value>; --pos: <value>" >
```

then you will need to update your project code to account for the new `data-*` attributes instead:
```html
<img class="__a_HaSh350" data-astro-fit="value" data-astro-pos="value" >
```

## Breaking Changes <a id="breaking-changes"></a>
[Section titled “Breaking Changes”](#breaking-changes)

The following changes are considered breaking changes in Astro v6.0. Breaking changes may or may not provide temporary backwards compatibility. If you were using these features, you may have to update your code as recommended in each entry.
### Changed: endpoints with a file extension cannot be accessed with a trailing slash <a id="changed-endpoints-with-a-file-extension-cannot-be-accessed-with-a-trailing-slash"></a>
[Section titled “Changed: endpoints with a file extension cannot be accessed with a trailing slash”](#changed-endpoints-with-a-file-extension-cannot-be-accessed-with-a-trailing-slash)
[Implementación PR: feat!: trailing slash never for endpoints with file extension (#14457)](https://github.com/withastro/astro/pull/14457)

In Astro v5.0, custom endpoints whose URL ended in a file extension (e.g. `/src/pages/sitemap.xml.ts` ) could be accessed with a trailing slash (`/sitemap.xml/`) or without (`/sitemap.xml`), regardless of the value configured for `build.trailingSlash`.
In Astro v6.0, these endpoints can only be accessed without a trailing slash. This is true regardless of your `build.trailingSlash` configuration.
#### What should I do? <a id="what-should-i-do-36"></a>
[Section titled “What should I do?”](#what-should-i-do-36)

Review your links to your custom endpoints that include a file extension in the URL and remove any trailing slashes:
*src/pages/index.astro*

```html
<a href="/sitemap.xml/">Sitemap</a><a href="/sitemap.xml">Sitemap</a>
```
Learn more about [custom endpoints](/en/guides/endpoints/).

### Changed: `import.meta.env` values are always inlined <a id="changed-importmetaenv-values-are-always-inlined"></a>
[Section titled “Changed: import.meta.env values are always inlined”](#changed-importmetaenv-values-are-always-inlined)
[Implementación PR: feat: stabilize static import meta env (#14485)](https://github.com/withastro/astro/pull/14485)

In Astro 5.13, the `experimental.staticImportMetaEnv` flag was introduced to update the behavior when accessing `import.meta.env` directly to align with [Vite’s handling of environment variables](https://vite.dev/guide/env-and-mode.html#env-variables) and ensures that `import.meta.env` values are always inlined.
In Astro 5.x, non-public environment variables were replaced by a reference to `process.env`. Additionally, Astro could also convert the value type of your environment variables used through `import.meta.env`, which could prevent access to some values such as the strings `"true"` (which was converted to a boolean value), and `"1"` (which was converted to a number).
Astro 6 removes this experimental flag and makes this the new default behavior in Astro: `import.meta.env` values are always inlined and never coerced.
#### What should I do? <a id="what-should-i-do-37"></a>
[Section titled “What should I do?”](#what-should-i-do-37)

If you were previously using this experimental feature, you must [remove this experimental flag from your configuration](#experimental-flags) as it no longer exists.
If you were relying on coercion, you may need to update your project code to apply it manually:
*src/components/MyComponent.astro*

```ts
const enabled: boolean = import.meta.env.ENABLED;const enabled: boolean = import.meta.env.ENABLED === "true";
```

If you were relying on the transformation into `process.env`, you may need to update your project code to apply it manually:
*src/components/MyComponent.astro*

```ts
const enabled: boolean = import.meta.env.DB_PASSWORD;const enabled: boolean = process.env.DB_PASSWORD;
```

You may also need to update types:
*src/env.d.ts*

```ts
interface ImportMetaEnv {  readonly PUBLIC_POKEAPI: string;  readonly DB_PASSWORD: string;  readonly ENABLED: boolean;  readonly ENABLED: string;}
interface ImportMeta {  readonly env: ImportMetaEnv;}
namespace NodeJS {  interface ProcessEnv {    DB_PASSWORD: string;  }}
```

If you need more control over environment variables in Astro, we recommend you use `astro:env`.
Learn more about [environment variables](/en/guides/environment-variables/) in Astro, including `astro:env`.
### Changed: Cropping by default in default image service <a id="changed-cropping-by-default-in-default-image-service"></a>
[Section titled “Changed: Cropping by default in default image service”](#changed-cropping-by-default-in-default-image-service)
[Implementación PR: feat(assets): Always allow cropping and never upscale (#14629)](https://github.com/withastro/astro/pull/14629)

In Astro 5.0, the default image service would only apply cropping when the `fit` option was provided.
Astro 6.0 applies cropping by default without requiring setting the `fit` option.
#### What should I do? <a id="what-should-i-do-38"></a>
[Section titled “What should I do?”](#what-should-i-do-38)

No changes are needed to your existing cropped images as the `fit` property is still valid. However, if you were previously setting `fit` to `contain` (its default value) in order to crop your images, you may now remove this option and still achieve the same cropping behavior by specifying `width` and `height` alone:
*src/components/MyImage.astro*

```ts
---import { Image } from 'astro:assets';import myImage from '../assets/photo.jpg';---<Image src={myImage} width={400} height={300} fit="contain" /><Image src={myImage} width={400} height={300} />
```

### Changed: Never upscale images in default image service <a id="changed-never-upscale-images-in-default-image-service"></a>
[Section titled “Changed: Never upscale images in default image service”](#changed-never-upscale-images-in-default-image-service)
[Implementación PR: feat(assets): Always allow cropping and never upscale (#14629)](https://github.com/withastro/astro/pull/14629)

In Astro 5.x, the default image service would upscale images when the requested dimensions were larger than the source image.
Astro 6.0 removes this behavior: the default image service never upscales images.
#### What should I do? <a id="what-should-i-do-39"></a>
[Section titled “What should I do?”](#what-should-i-do-39)

Review your images and update dimensions as needed. If you do need to upscale images, you may consider upscaling the images manually or using a custom image service that supports upscaling.
### Changed: SVG rasterization <a id="changed-svg-rasterization"></a>
[Section titled “Changed: SVG rasterization”](#changed-svg-rasterization)
[Implementación PR: add support for SVG rasterization (#15180)](https://github.com/withastro/astro/pull/15180)

In Astro v5.x, Astro’s default Sharp image service was unable to convert SVG files to raster files (e.g. PNG, WebP). This meant that the `` <Image /> `` component would ignore any value set for `format` when optimizing and transforming SVG files.
Astro 6.0 now supports SVG rasterization. This is subject to [many limitations](https://github.com/lovell/sharp/issues?q=is%3Aissue%20state%3Aopen%20svg), for instance, SVGs with embedded fonts might not be converted properly. However, when the `format` property is set, the image service will now attempt to convert SVG images.
#### What should I do? <a id="what-should-i-do-40"></a>
[Section titled “What should I do?”](#what-should-i-do-40)

If you were previously relying on the fact that the image service would automatically skip converting SVGs, you must now check the format of your images beforehand to avoid converting SVGs to raster images:
```text
<Image src={imageThatMightBeAnSvg} format="avif" alt="example" />
<Image  src={imageThatMightBeAnSvg}  format={imageThatMightBeAnSvg.format === "svg" ? "svg" : "avif"}  alt="example"/>
```
Learn more about [the `format` image property](/en/reference/modules/astro-assets/#format).

### Changed: `getImage()` throws when called on the client <a id="changed-getimage-throws-when-called-on-the-client"></a>
[Section titled “Changed: getImage() throws when called on the client”](#changed-getimage-throws-when-called-on-the-client)
[Implementación PR: feat: disallow getImage on the client (#15800)](https://github.com/withastro/astro/pull/15800)

In Astro 5.x, calling `getImage()` from `astro:assets` on the client would silently fail or produce incorrect results.
Astro 6.0 throws a runtime error when `getImage()` is called on the client.
#### What should I do? <a id="what-should-i-do-41"></a>
[Section titled “What should I do?”](#what-should-i-do-41)

Call `getImage()` on the server and pass the resulting `src` to the client instead:
*src/components/ClientImage.astro*

```text
---import { getImage } from "astro:assets";import myBackground from "../background.png";
const optimizedBackground = await getImage({ src: myBackground, format: "avif" });---
<div id="background" data-src={optimizedBackground.src}></div>
<script>  const src = document.getElementById("background").dataset.src;  // use src client-side as needed</script>
```
See [generating images with `getImage()`](/en/guides/images/#generating-images-with-getimage) for a full example.

### Changed: Markdown heading ID generation <a id="changed-markdown-heading-id-generation"></a>
[Section titled “Changed: Markdown heading ID generation”](#changed-markdown-heading-id-generation)
[Implementación PR: feat!: stabilize experimental.headingIdCompat (#14494)](https://github.com/withastro/astro/pull/14494)

In Astro 5.x, an additional default processing step to Markdown stripped trailing hyphens from the end of IDs for section headings ending in special characters. This provided a cleaner `id` value, but could lead to incompatibilities rendering your Markdown across platforms.
In Astro 5.5, the `experimental.headingIdCompat` flag was introduced to allow you to make the IDs generated by Astro for Markdown headings compatible with common platforms like GitHub and npm, using the popular [`github-slugger`](https://github.com/Flet/github-slugger) package.
Astro 6.0 removes this experimental flag and makes this the new default behavior in Astro: trailing hyphens from the end of IDs for headings ending in special characters are no longer removed.
#### What should I do? <a id="what-should-i-do-42"></a>
[Section titled “What should I do?”](#what-should-i-do-42)

If you have manual links to headings, you may need to update the anchor link value with a new trailing hyphen. For example, the following Markdown heading:
```md
## `<Picture />`
```

will now generate the following HTML with a trailing hyphen in the heading `id`:
```html
<h2 id="picture-"><code>&lt;Picture /&gt;</code></h2>
```

and must now be linked to as:
```markdown
See [the Picture component](/en/guides/images/#picture-) for more details.
```

If you were previously using the experimental feature to enforce trailing hyphens, you must [remove this experimental flag from your configuration](#experimental-flags) as it no longer exists.
If you were previously using the `rehypeHeadingIds` plugin directly to enforce compatibility, remove the `headingIdCompat` option as it no longer exists:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import { rehypeHeadingIds } from '@astrojs/markdown-remark';import { otherPluginThatReliesOnHeadingIDs } from 'some/plugin/source';
export default defineConfig({  markdown: {    rehypePlugins: [      [rehypeHeadingIds, { headingIdCompat: true }],      [rehypeHeadingIds],      otherPluginThatReliesOnHeadingIDs,    ],  },});
```

If you want to keep the old ID generation for backward compatibility reasons, you can create a custom rehype plugin that will generate headings IDs like Astro 5.x. This will allow you to continue to use your existing anchor links without adding trailing hyphens.
> **Create a custom rehype plugin to strip trailing hyphens**

1. Install required dependencies:




	
				
					
							[
								
								npm
							](#tab-panel-1-0)
						
							[
								
								pnpm
							](#tab-panel-1-1)
						
							[
								
								Yarn
							](#tab-panel-1-2)
						
				
			
	
	
	
		Terminal window`` npm i github-slugger hast-util-heading-rank unist-util-visit hast-util-to-string ``
	

	
	
		Terminal window`` pnpm add github-slugger hast-util-heading-rank unist-util-visit hast-util-to-string ``
	

	
	
		Terminal window`` yarn add github-slugger hast-util-heading-rank unist-util-visit hast-util-to-string ``
2. Create a custom rehype plugin that will generate headings IDs like Astro v5:

*plugins/rehype-slug.mjs*

```js
import GithubSlugger from 'github-slugger';import { headingRank } from 'hast-util-heading-rank';import { visit } from 'unist-util-visit';import { toString } from 'hast-util-to-string';
const slugs = new GithubSlugger();
export function rehypeSlug() {  /**   * @param {import('hast').Root} tree   */  return (tree) => {    slugs.reset();    visit(tree, 'element', (node) => {      if (headingRank(node) && !node.properties.id) {        let slug = slugs.slug(toString(node));        // Strip trailing hyphens like in Astro v5 and below:        if (slug.endsWith('-')) slug = slug.slice(0, -1);        node.properties.id = slug;      }    });  };}
```
3. Add the custom plugin to your Markdown configuration in `astro.config.mjs`:

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import { rehypeSlug } from './plugins/rehype-slug';
export default defineConfig({  markdown: {    rehypePlugins: [rehypeSlug],  },});
```
Learn more about [Heading IDs](/en/guides/markdown-content/#heading-ids).

### Changed: Route pathname normalization <a id="changed-route-pathname-normalization"></a>
[Section titled “Changed: Route pathname normalization”](#changed-route-pathname-normalization)
[Implementación PR: feat: integrate vite environments (#14306)](https://github.com/withastro/astro/pull/14306)

Since Astro v6, route pathnames may be partially decoded during route normalization. This means `Astro.url.pathname` may differ from `` new URL(Astro.request.url).pathname `` for percent-encoded route segments.
This also affects route params derived from normalized pathnames.
#### What should I do? <a id="what-should-i-do-43"></a>
[Section titled “What should I do?”](#what-should-i-do-43)

If you need access to the original encoded pathname, use `` new URL(Astro.request.url).pathname `` instead of `Astro.url.pathname`.
If you were previously relying on the automatic decoding, use [`decodeURI()`](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/decodeURI):
*src/pages/\[slug\].astro*

```text
---const decodedPathname = decodeURI(Astro.url.pathname);---
<p>You are currently browsing: {decodedPathname}</p>
```

### Changed: `getStaticPaths()` cannot return `params` of type number <a id="changed-getstaticpaths-cannot-return-params-of-type-number"></a>
[Section titled “Changed: getStaticPaths() cannot return params of type number”](#changed-getstaticpaths-cannot-return-params-of-type-number)
[Implementación PR: fix!: disallow number in getStaticPaths params (#14586)](https://github.com/withastro/astro/pull/14586)

In Astro 5.x, `getStaticPaths()` could return `params` of type number, which would always be stringified by Astro. However, that could be confusing because it conflicted with `Astro.params` types.
Astro 6.0 removes this behavior: `getStaticPaths()` must now return string or undefined `params` values.
#### What should I do? <a id="what-should-i-do-44"></a>
[Section titled “What should I do?”](#what-should-i-do-44)

Review your dynamic routes using `getStaticPaths()` and convert any number params to strings:
*src/pages/post/\[id\]/\[label\].astro*

```text
---export function getStaticPaths() {  return [    {      params: {        id: 1,        id: "1",        label: "foo",      }    },    {      params: {        id: 2,        id: "2",        label: "bar",      }    },  ]}---
```
Learn more about [dynamic SSG routes with `getStaticPaths()`](/en/guides/routing/#static-ssg-mode).

### Changed: Astro components cannot be rendered in Vitest client environments (Container API) <a id="changed-astro-components-cannot-be-rendered-in-vitest-client-environments-container-api"></a>
[Section titled “Changed: Astro components cannot be rendered in Vitest client environments (Container API)”](#changed-astro-components-cannot-be-rendered-in-vitest-client-environments-container-api)
[Implementación PR: feat: remove Vitest workaround for client environment (#14895)](https://github.com/withastro/astro/pull/14895)

In Astro 5.x, rendering an Astro component on the client was forbidden. However we temporarily allowed this behavior in Vitest client environments such as `jsdom` or `happy-dom` using the [experimental Container API](/en/reference/container-reference/).
Astro 6.0 removes the ability to render Astro components in Vitest client environments: tests that render Astro components must now run in a server environment like `node`.
#### What should I do? <a id="what-should-i-do-45"></a>
[Section titled “What should I do?”](#what-should-i-do-45)

If you use Vitest to run tests that render Astro components in client environments like `jsdom` or `happy-dom`, update your Vitest config to use the `node` environment for these:
*vitest.config.ts*

```ts
import { defineConfig } from 'vitest/config';
export default defineConfig({  test: {    environment: 'jsdom',    environment: 'node',  },});
```
Learn more about [testing Astro components](/en/guides/testing/).

### Changed: Rollup output file name config path (Vite config) <a id="changed-rollup-output-file-name-config-path-vite-config"></a>
[Section titled “Changed: Rollup output file name config path (Vite config)”](#changed-rollup-output-file-name-config-path-vite-config)
[Implementación PR: feat: integrate vite environments (#14306)](https://github.com/withastro/astro/pull/14306)

In Astro 5.x, custom Rollup output file name options for client assets could be configured at `vite.build.rollupOptions.output`.
Astro 6.0 scopes client build output configuration to Vite’s client environment. If you customize `entryFileNames`, `chunkFileNames`, or `assetFileNames` for client assets, use `vite.environments.client.build.rollupOptions.output`.
#### What should I do? <a id="what-should-i-do-46"></a>
[Section titled “What should I do?”](#what-should-i-do-46)

Move your config from `vite.build.rollupOptions.output` to `vite.environments.client.build.rollupOptions.output`:
*astro.config.mjs*

```js
export default defineConfig({  vite: {    environments: {      client: {        build: {          rollupOptions: {            output: {              entryFileNames: 'js/[name]-[hash].js',            },          },        },      },    },  },});
```

### Changed: Integration hooks and HMR access patterns (Integration API) <a id="changed-integration-hooks-and-hmr-access-patterns-integration-api"></a>
[Section titled “Changed: Integration hooks and HMR access patterns (Integration API)”](#changed-integration-hooks-and-hmr-access-patterns-integration-api)
[Implementación PR: feat: integrate vite environments (#14306)](https://github.com/withastro/astro/pull/14306)

In Astro 5.x, Astro relied on certain patterns for integration hooks and HMR access that were incompatible with or could be improved by integrating Vite’s Environment API.
Astro 6.0 uses Vite’s new Environment API for build configuration and dev server interactions. This primarily enables dev mode in runtimes like workerd, but means that some integration hooks and HMR access patterns have changed.
#### What should I do? <a id="what-should-i-do-47"></a>
[Section titled “What should I do?”](#what-should-i-do-47)

**For integrations using `astro:build:setup`:**
The hook is now called once with all environments configured (`ssr`, `client`, `prerender`), instead of being called separately for each build target. Remove the `target` parameter and use `vite.environments` to configure specific environments:
*my-integration.mjs*

```ts
{  hooks: {    'astro:build:setup': ({ target, vite }) => {      if (target === 'client') {        vite.build.minify = false;      }    }    'astro:build:setup': ({ vite }) => {      vite.environments.client.build.minify = false;    }  }}
```

**For dev toolbar and integration code accessing HMR:**
Replace `server.hot.send()` with `server.environments.client.hot.send()`:
```ts
server.hot.send(event)server.environments.client.hot.send(event)
```
Learn more about the [Vite Environment API](https://vite.dev/guide/api-environment) and Astro [integration hooks](/en/reference/integrations-reference/#astrobuildsetup).

### Changed: `SSRManifest` interface structure (Adapter API) <a id="changed-ssrmanifest-interface-structure-adapter-api"></a>
[Section titled “Changed: SSRManifest interface structure (Adapter API)”](#changed-ssrmanifest-interface-structure-adapter-api)
[Implementación PR: feat: integrate vite environments (#14306)](https://github.com/withastro/astro/pull/14306)

In Astro 5.x, path properties of the `SSRManifest` interface like `srcDir`, `outDir`, `cacheDir`, `publicDir`, `buildClientDir`, and `buildServerDir` were URL strings.
Astro 6.0 changes the form of these path properties to `URL` objects instead of URL strings. With this change, several new properties are now available on the manifest, and others have been updated or removed.
#### What should I do? <a id="what-should-i-do-48"></a>
[Section titled “What should I do?”](#what-should-i-do-48)

If you were treating these path properties as strings, you will now need to handle the `URL` object. For example, you will now need to access the `href` property of the `URL` object:
```ts
// To retrieve the same format (e.g., "file:///path/to/src"), make the following change:const srcPath = manifest.srcDir;const srcPath = manifest.srcDir.href;
```

If you were accessing the `hrefRoot` property, you will need to remove it, as it is no longer available on the manifest.
Update any use of `serverIslandMappings` and `sessionDriver`. These are now async methods:
```ts
const mappings = manifest.serverIslandMappings;const driver = manifest.sessionDriver;const mappings = await manifest.serverIslandMappings?.();const driver = await manifest.sessionDriver?.();
```
Learn more about [the Adapter API](/en/reference/adapter-reference/).

### Changed: schema types are inferred instead of generated (Content Loader API) <a id="changed-schema-types-are-inferred-instead-of-generated-content-loader-api"></a>
[Section titled “Changed: schema types are inferred instead of generated (Content Loader API)”](#changed-schema-types-are-inferred-instead-of-generated-content-loader-api)
[Implementación PR: feat: loader.createSchema() (#14759)](https://github.com/withastro/astro/pull/14759)

In Astro 5.x, the types for content collections were generated using `zod-to-ts` when provided by a content loader and not defined by a user-provided schema.
Astro 6.0 removes this behavior: types are no longer generated using `zod-to-ts`. Instead, types are inferred.
#### What should I do? <a id="what-should-i-do-49"></a>
[Section titled “What should I do?”](#what-should-i-do-49)

If you are providing a `schema` in a content loader, you must use the [TypeScript’ `satisfies` operator](https://www.typescriptlang.org/docs/handbook/release-notes/typescript-4-9.html#the-satisfies-operator):
```ts
import type { Loader } from 'astro/loaders'
function myLoader(): Loader {function myLoader() {  return {    name: 'my-loader',    load: async (context) => {      // ...    },    schema: z.object({/* ... */})  }  } satisfies Loader}
```
Learn more about [defining loader schema types](/en/reference/content-loader-reference/#the-loader-object).

## Known Issues <a id="known-issues"></a>
[Section titled “Known Issues”](#known-issues)

Please check [Astro’s issues on GitHub](https://github.com/withastro/astro/issues/) for any reported issues, or to file an issue yourself.
Upgrade Guides
[
		
		Contribuir
	](/es/contribute/)
[
		
			
		
		Comunidad
	](https://astro.build/chat)
[
		
		Patrocinador
	](https://opencollective.com/astrodotbuild)