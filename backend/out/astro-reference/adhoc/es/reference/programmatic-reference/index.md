---
title: Programmatic Astro API (experimental) | Docs
source_url: https://docs.astro.build/es/reference/programmatic-reference
tech: astro-reference
version: adhoc
scraped_at: '2026-11-30T21:40:05.444588Z'
content_hash: fd887ceb6836906413dfe0118c63bd40e1c80759300545316cee878b901446f9
breadcrumbs: []
parent: null
order: 189
license: null
source_type: file
extracted_at: '2026-11-30T21:40:05.444588+00:00'
---

# Programmatic Astro API (experimental) <a id="_top"></a>


	
	Esta página aún no está disponible en tu idioma.
If you need more control when running Astro, the `"astro"` package exports APIs to programmatically run the CLI commands. There are also two `astro:config` helpers that can programmatically [validate](#validateconfig) and [merge](#mergeconfig) configurations.
These APIs are experimental and their API signature may change. Any updates will be mentioned in the [Astro changelog](https://github.com/withastro/astro/blob/main/packages/astro/CHANGELOG.md) and the information below will always show the current, up-to-date information.
## Commands <a id="commands"></a>
[Section titled “Commands”](#commands)

The following [CLI commands](/en/reference/cli-reference/) can be run programmatically.
### `dev()` <a id="dev"></a>
[Section titled “dev()”](#dev)

**Type:** `` (inlineConfig: AstroInlineConfig) => Promise<DevServer> ``
Similar to [`` astro dev ``](/en/reference/cli-reference/#astro-dev), it runs Astro’s development server.
```js
import { dev } from "astro";
const devServer = await dev({  root: "./my-project",});
// Stop the server if neededawait devServer.stop();
```

#### `DevServer` <a id="devserver"></a>
[Section titled “DevServer”](#devserver)

```ts
export interface DevServer {  address: AddressInfo;  handle: (req: http.IncomingMessage, res: http.ServerResponse<http.IncomingMessage>) => void;  watcher: vite.FSWatcher;  stop(): Promise<void>;}
```

##### `DevServer.address` <a id="devserveraddress"></a>
[Section titled “DevServer.address”](#devserveraddress)

**Type:** `AddressInfo`
The address the dev server is listening on.
This property contains the value returned by Node’s [`net.Server#address()` method](https://nodejs.org/api/net.html#serveraddress).
##### `DevServer.handle()` <a id="devserverhandle"></a>
[Section titled “DevServer.handle()”](#devserverhandle)

**Type:** `` (req: http.IncomingMessage, res: http.ServerResponse<http.IncomingMessage>) => void ``
A handle for raw Node HTTP requests. You can call `handle()` with an [`http.IncomingMessage`](https://nodejs.org/api/http.html#class-httpincomingmessage) and an [`http.ServerResponse`](https://nodejs.org/api/http.html#class-httpserverresponse) instead of sending a request through the network.
##### `DevServer.watcher` <a id="devserverwatcher"></a>
[Section titled “DevServer.watcher”](#devserverwatcher)

**Type:** `vite.FSWatcher`
The [Chokidar file watcher](https://github.com/paulmillr/chokidar#getting-started) as exposed by [Vite’s development server](https://vite.dev/guide/api-javascript#vitedevserver).
##### `DevServer.stop()` <a id="devserverstop"></a>
[Section titled “DevServer.stop()”](#devserverstop)

**Type:** `Promise<void>`
Stops the development server. This closes all idle connections and stops listening for new connections.
Returns a `Promise` that resolves once all pending requests have been fulfilled and all idle connections have been closed.
### `build()` <a id="build"></a>
[Section titled “build()”](#build)

**Type:** `` (inlineConfig: AstroInlineConfig, options?: BuildOptions) => Promise<void> ``
Similar to [`` astro build ``](/en/reference/cli-reference/#astro-build), it builds your site for deployment.
```js
import { build } from "astro";
await build({  root: "./my-project",});
```

#### `BuildOptions` <a id="buildoptions"></a>
[Section titled “BuildOptions”](#buildoptions)

```ts
export interface BuildOptions {  devOutput?: boolean;  timings?: boolean;}
```

##### `BuildOptions.devOutput` <a id="buildoptionsdevoutput"></a>
[Section titled “BuildOptions.devOutput”](#buildoptionsdevoutput)

**Type:** `boolean`  

**Default:** `false`

	**Agregado en:**
	`astro@5.4.0`
	
	

Output a development-based build similar to code transformed in `` astro dev ``. This can be useful to test build-only issues with additional debugging information included.
##### `BuildOptions.timings` <a id="buildoptionstimings"></a>
[Section titled “BuildOptions.timings”](#buildoptionstimings)

**Type:** `boolean`  

**Default:** `false`

	**Agregado en:**
	`astro@7.4.0`
	Nuevo
	

Prints a summary of where the build spent its time once it finishes. This is the same as running `` astro build `` with the [`--timings` flag](/en/reference/cli-reference/#--timings).
### `preview()` <a id="preview"></a>
[Section titled “preview()”](#preview)

**Type:** `` (inlineConfig: AstroInlineConfig) => Promise<PreviewServer> ``
Similar to [`` astro preview ``](/en/reference/cli-reference/#astro-preview), it starts a local server to serve your build output.
If no adapter is set in the configuration, the preview server will only serve the built static files.
If an adapter is set in the configuration, the preview server is provided by the adapter. Adapters are not required to provide a preview server, so this feature may not be available depending on your adapter of choice.
```js
import { preview } from "astro";
const previewServer = await preview({  root: "./my-project",});
// Stop the server if neededawait previewServer.stop();
```

### `sync()` <a id="sync"></a>
[Section titled “sync()”](#sync)

**Type:** `` (inlineConfig: AstroInlineConfig) => Promise<void> ``
Similar to [`` astro sync ``](/en/reference/cli-reference/#astro-sync), it generates TypeScript types for all Astro modules.
```js
import { sync } from "astro";
await sync({  root: "./my-project",});
```

## Utilities <a id="utilities"></a>
[Section titled “Utilities”](#utilities)

The following utilities can be [imported from `astro/config`](/en/reference/modules/astro-config/#imports-from-astroconfig) and used to manipulate or validate the configuration before passing it to CLI commands.
### `mergeConfig()` <a id="mergeconfig"></a>
[Section titled “mergeConfig()”](#mergeconfig)

**Type:** `` (defaults: AstroConfig, overrides: DeepPartial<AstroConfig>) => AstroConfig ``

	**Agregado en:**
	`astro@5.4.0`
	
	

Takes an Astro configuration object and a partial object containing any set of valid Astro configuration options, and returns a valid Astro configuration combining the two values such that:
- Arrays are concatenated (including integrations).
- Objects are merged recursively.
- Vite options are merged using [Vite’s own `mergeConfig()` function](https://vite.dev/guide/api-javascript#mergeconfig) with the default `isRoot` flag.
- Options that can be provided as functions are wrapped into new functions that recursively merge the return values from both configurations with these same rules.
- All other options override the existing config.

```ts
import mdx from "@astrojs/mdx";import partytown from "@astrojs/partytown";import type { AstroInlineConfig } from "astro";import { mergeConfig } from "astro/config";
const defaultConfig: AstroInlineConfig = {  output: "static",  site: "https://example.com",  integrations: [partytown()],  server: ({ command }) => ({    port: command === "dev" ? 4321 : 1234,  }),  build: {    client: "./custom-client",  },};
const overrideConfig: AstroInlineConfig = {  output: "server",  base: "/astro",  integrations: [mdx()],  server: ({ command }) => ({    host: command === "dev" ? "localhost" : "site.localhost",  }),  build: {    server: "./custom-server",  },};
const finalConfig = mergeConfig(defaultConfig, overrideConfig);
// `finalConfig` is equivalent to:{  output: "server",  site: "https://example.com",  base: "/astro",  integrations: [partytown(), mdx()],  server: ({ command }) => ({    port: command === "dev" ? 4321 : 1234,    host: command === "dev" ? "localhost" : "site.localhost",  }),  build: {    client: "./custom-client",    server: "./custom-server",  },}
```

### `validateConfig()` <a id="validateconfig"></a>
[Section titled “validateConfig()”](#validateconfig)

**Type:** `` (userConfig: any, root: string, cmd: string) => Promise<AstroConfig> ``

	**Agregado en:**
	`astro@5.4.0`
	
	

Validates an object as if it were exported from `astro.config.mjs` and imported by Astro. This takes the following arguments:
- The configuration to be validated.
- The [root directory of the project](/en/reference/configuration-reference/#root).
- The [Astro command that is being executed](/en/reference/cli-reference/#astro-commands) (e.g. `build`, `dev`, `sync`)

The returned promise resolves to the validated configuration, filled with all default values appropriate for the given Astro command.
```ts
import { validateConfig } from "astro/config";import partytown from "@astrojs/partytown";import { rm } from "node:fs/promises";
const config = await validateConfig(  { integrations: [partytown()] },  "./my-project",  "build",);
// defaults are appliedawait rm(config.outDir, { recursive: true, force: true });
```

## `astro` types <a id="astro-types"></a>
[Section titled “astro types”](#astro-types)

```ts
import type {  AstroInlineConfig,  PreviewServer,} from "astro";
```

### `AstroInlineConfig` <a id="astroinlineconfig"></a>
[Section titled “AstroInlineConfig”](#astroinlineconfig)

The `AstroInlineConfig` type is used by all of the [command APIs](#commands). It extends from the user [Astro config](/en/reference/configuration-reference/) type:
```ts
interface AstroInlineConfig extends AstroUserConfig {  configFile?: string | false;  mode?: string;  logLevel?: "debug" | "info" | "warn" | "error" | "silent";}
```

#### `AstroInlineConfig.configFile` <a id="astroinlineconfigconfigfile"></a>
[Section titled “AstroInlineConfig.configFile”](#astroinlineconfigconfigfile)

**Type:** `` string | false ``  

**Default:** `undefined`
A custom path to the Astro config file.
If this value is undefined (default) or unset, Astro will search for an `astro.config.(js,mjs,ts,mts)` file relative to the `root` and load the config file if found.
If a relative path is set, it will resolve based on the `root` option.
Set to `false` to disable loading any config files.
The inline config passed in this object will take highest priority when merging with the loaded user config.
#### `AstroInlineConfig.mode` <a id="astroinlineconfigmode"></a>
[Section titled “AstroInlineConfig.mode”](#astroinlineconfigmode)

**Type:** `string`  

**Default:** `"development"` when running `` astro dev ``, `"production"` when running `` astro build ``

	**Agregado en:**
	`astro@5.0.0`
	
	

The mode used when developing or building your site (e.g. `"production"`, `"testing"`).
This value is passed to Vite using [the `--mode` flag](/en/reference/cli-reference/#--mode-string) when the `` astro build `` or `` astro dev `` commands are run to determine the value of `import.meta.env.MODE`. This also determines which `.env` files are loaded, and therefore the values of `astro:env`. See the [environment variables page](/en/guides/environment-variables/) for more details.
To output a development-based build, you can run `` astro build `` with the [`--devOutput` flag](/en/reference/cli-reference/#--devoutput).
#### `AstroInlineConfig.logLevel` <a id="astroinlineconfigloglevel"></a>
[Section titled “AstroInlineConfig.logLevel”](#astroinlineconfigloglevel)

**Type:** `` "debug" | "info" | "warn" | "error" | "silent" ``  

**Default:** `"info"`
The logging level to filter messages logged by Astro.
- `"debug"`: Log everything, including noisy debugging diagnostics.
- `"info"`: Log informational messages, warnings, and errors.
- `"warn"`: Log warnings and errors.
- `"error"`: Log errors only.
- `"silent"`: No logging.

### `PreviewServer` <a id="previewserver"></a>
[Section titled “PreviewServer”](#previewserver)

```ts
export interface PreviewServer {  host?: string;  port: number;  closed(): Promise<void>;  stop(): Promise<void>;}
```

#### `PreviewServer.host` <a id="previewserverhost"></a>
[Section titled “PreviewServer.host”](#previewserverhost)

**Type:** `string`
The host where the server is listening for connections.
Adapters are allowed to leave this field unset. The value of `host` is implementation-specific.
#### `PreviewServer.port` <a id="previewserverport"></a>
[Section titled “PreviewServer.port”](#previewserverport)

**Type:** `number`
The port where the server is listening for connections.
#### `PreviewServer.stop()` <a id="previewserverstop"></a>
[Section titled “PreviewServer.stop()”](#previewserverstop)

**Type:** `Promise<void>`
Asks the preview server to close, stop accepting requests, and drop idle connections.
The returned `Promise` resolves when the close request has been sent. This does not mean that the server has closed yet. Use the [`closed()`](#previewserverclosed) method if you need to ensure the server has fully closed.
#### `PreviewServer.closed()` <a id="previewserverclosed"></a>
[Section titled “PreviewServer.closed()”](#previewserverclosed)

**Type:** `Promise<void>`
Returns a `Promise` that will resolve once the server is closed and reject if an error happens on the server.
Reference
[
		
		Contribuir
	](/es/contribute/)
[
		
			
		
		Comunidad
	](https://astro.build/chat)
[
		
		Patrocinador
	](https://opencollective.com/astrodotbuild)