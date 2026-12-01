---
title: Configure the plugin sandbox | EmDash
source_url: https://docs.emdashcms.com/deployment/plugin-sandbox
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:19.544261Z'
content_hash: 5a42b3f8d5568d55b2ab49ab243972d289585a5515a6e01f4f32b57eb484846c
breadcrumbs: []
parent: null
order: 17
license: null
---

# Configure the plugin sandbox <a id="_top"></a>

Sandboxed plugins need a platform runner in addition to their plugin declaration. Marketplace and registry installs always use that runner, as do plugins listed under `` sandboxed: [] ``. Native plugins under `` plugins: [] `` run in the EmDash server process and do not gain sandbox isolation.
The runner depends on the deployment platform. On Cloudflare Workers, each plugin runs as a [Dynamic Worker](https://developers.cloudflare.com/dynamic-workers/) created through the Worker Loader binding. On Node.js, the server starts [`workerd`](https://github.com/cloudflare/workerd), the open-source Workers runtime, as a child process and runs each plugin as a service inside it. The `sandboxRunner` option of `emdash()` selects the runner and enables the hosted registry catalog. Without it, plugins under `` sandboxed: [] `` are not loaded. An explicitly configured registry remains browseable, but installing or updating a sandboxed plugin fails with `SANDBOX_NOT_AVAILABLE`.
The following table summarizes what each runner needs and enforces.
```mermaid
block-beta
columns 3
  h_0["<b>-</b>"]
  h_1["<b>Cloudflare Workers</b>"]
  h_2["<b>Node.js</b>"]
  c_0_0["`sandboxRunner`"]
  c_0_1["`sandbox()` from `@emdash-cms/cloudflare`"]
  c_0_2["`'@emdash-cms/sandbox-workerd/sandbox'`"]
  c_1_0["Requirements"]
  c_1_1["Workers Paid plan, a `worker_loaders` binding, `PluginBridge` exported from the Worker entry point"]
  c_1_2["The `workerd` package"]
  c_2_0["Database access"]
  c_2_1["The `DB` D1 binding, independent of the configured adapter"]
  c_2_2["The configured database"]
  c_3_0["Enforced limits"]
  c_3_1["CPU time, subrequests, wall time"]
  c_3_2["Wall time"]
```

|   | Cloudflare Workers | Node.js |
|---|---|---|
| `sandboxRunner` | `sandbox()` from `@emdash-cms/cloudflare` | `"@emdash-cms/sandbox-workerd/sandbox"` |
| Requirements | Workers Paid plan, a `worker_loaders` binding, `PluginBridge` exported from the Worker entry point | The `workerd` package |
| Database access | The `DB` D1 binding, independent of the configured adapter | The configured database |
| Enforced limits | CPU time, subrequests, wall time | Wall time |


## Cloudflare Workers <a id="cloudflare-workers"></a>
[Section titled “Cloudflare Workers”](#cloudflare-workers)

Dynamic Workers are available on the [Workers Paid plan](https://developers.cloudflare.com/dynamic-workers/pricing/). The `*-cloudflare` templates include the entry point export below but leave the binding commented out, so new projects deploy on the Workers free plan unless you enable sandboxed plugins during scaffolding.
1. Enable the Worker Loader binding in `wrangler.jsonc`. The runner reads it under the name `LOADER` and selects the Cloudflare sandbox only when this binding is present:

If the Wrangler config uses named environments, set `CLOUDFLARE_ENV` during the Astro build. The Cloudflare Vite plugin and `sandbox()` then read the same environment. Bindings are not inherited, so add `LOADER` to each named environment that runs sandboxed plugins.
Projects on `@astrojs/cloudflare` 15 are configured with `cloudflare.config.ts` instead. Add the binding under `worker.env`:

*wrangler.jsonc*

```jsonc
{  "worker_loaders": [    {      "binding": "LOADER",    },  ],}
```

*cloudflare.config.ts*

```ts
import { bindings, defineConfig } from "cf/config";
export default defineConfig({  worker: {    name: "my-site",    compatibilityDate: "2026-07-01",    entrypoint: "./src/worker.ts",    env: {      LOADER: bindings.workerLoader(),    },  },});
```
2. Re-export `EmDashWorker` as the default from the Worker entry point, and point `main` at that file. `PluginBridge` is the entrypoint through which sandboxed plugins reach content, media, storage, and email; the runner looks it up on the exports of the entry module:

For custom fetch or scheduled handlers, extend `EmDashWorker` as shown in [Cloudflare deployment](/deployment/cloudflare/#a-custom-fetch-handler).

In `cloudflare.config.ts`, set `worker.entrypoint` to that file instead, as in the example in step 1.

*src/worker.ts*

```ts
export { EmDashWorker as default, EmDashRoom, EmDashRoomSite, PluginBridge,} from "@emdash-cms/cloudflare/worker";
```

*wrangler.jsonc*

```jsonc
{  "main": "./src/worker.ts",}
```
3. Select the runner in the `emdash()` integration:

*astro.config.mjs*

```js
import { d1, r2, sandbox } from "@emdash-cms/cloudflare";
emdash({  database: d1({ binding: "DB" }),  storage: r2({ binding: "MEDIA" }),  sandboxRunner: sandbox(),});
```

## Node.js <a id="nodejs"></a>
[Section titled “Node.js”](#nodejs)

1. Install the runner together with `workerd`, which is a peer dependency:

The `workerd` package installs the binary for the current platform (Linux, macOS, and Windows on x64; Linux and macOS on arm64) through an optional dependency. Install with optional dependencies enabled, on the platform the server runs on. In a multi-stage Docker build, run the install in a stage with the same platform as the runtime stage.

*Terminal window*

```bash
npm install @emdash-cms/sandbox-workerd workerd
```
2. Select the runner in the `emdash()` integration:

*astro.config.mjs*

```js
import { sqlite } from "emdash/db";
emdash({  database: sqlite({ url: "file:./data/emdash.db" }),  sandboxRunner: "@emdash-cms/sandbox-workerd/sandbox",});
```

The runner declares Miniflare as an optional dependency. Package managers install it by default. When `NODE_ENV` is `development`, which `` astro dev `` sets, the runner hands the plugins to Miniflare, which manages its own `workerd` process; the crash policy below does not apply. If optional dependencies were omitted, the runner uses `workerd` instead. `` astro preview `` sets `NODE_ENV` to `production` and `` node ./dist/server/entry.mjs `` leaves it unset; both use `workerd`.
### How the `workerd` process runs <a id="how-the-workerd-process-runs"></a>
[Section titled “How the workerd process runs”](#how-the-workerd-process-runs)

EmDash starts `workerd` while it initializes on the first request to the site, once the sandboxed plugins are loaded, and waits up to 10 seconds for the plugin services to answer. Installing or updating a plugin from the admin schedules a restart, subject to any pending restart delay. Everything `workerd` writes to stdout or stderr appears in the server’s output with the prefix `[emdash:workerd]`.
Plugin services listen on `127.0.0.1`, and the channel back to the server is a Unix domain socket (a `127.0.0.1` TCP port on Windows). No inbound port needs to be opened.
The child process receives only `PATH`, `HOME`, `TMPDIR`, `TMP`, `TEMP`, `LANG`, and `LC_ALL` from the server’s environment, so secrets in the server’s environment stay out of the sandbox. To pass more variables, set `EMDASH_WORKERD_PASSTHROUGH_ENV` to a comma-separated list of variable names.
If `workerd` exits unexpectedly, the runner logs `` [emdash:workerd] workerd exited with <reason> `` and restarts it on the next invocation, with a delay that starts at 1 second and doubles up to 30 seconds. When `workerd` crashes more than five times within 60 seconds, the runner stops restarting it and logs `` [emdash:workerd] workerd crashed 5 times in 60 seconds, giving up ``. From then on, every sandboxed plugin hook and route fails with `` Plugin sandbox unavailable for <plugin>: workerd crashed 5 times in 60 seconds and the runner stopped retrying; restart the server ``. Restarting the server starts `workerd` again, as does installing or updating a plugin from the admin. A `SIGTERM` to the server terminates `workerd` with it.
## Resource limits <a id="resource-limits"></a>
[Section titled “Resource limits”](#resource-limits)

Each runner applies resource limits per plugin invocation. The built-in runners use the defaults below. Neither `sandbox()` nor `emdash()` accepts a direct `limits` option; use a [custom runner module](#custom-resource-limits) to override them.
```mermaid
block-beta
columns 4
  h_0["<b>Limit</b>"]
  h_1["<b>Value</b>"]
  h_2["<b>Cloudflare Workers</b>"]
  h_3["<b>Node.js</b>"]
  c_0_0["CPU time"]
  c_0_1["50 ms"]
  c_0_2["Enforced by the Worker Loader; the plugin throws when it hits the limit"]
  c_0_3["Not enforced"]
  c_1_0["Subrequests"]
  c_1_1["30"]
  c_1_2["Enforced by the Worker Loader; the plugin throws when it hits the limit"]
  c_1_3["Not enforced"]
  c_2_0["Memory"]
  c_2_1["128 MB"]
  c_2_2["Not enforced per plugin; the platform’s isolate memory ceiling applies"]
  c_2_3["Not enforced"]
  c_3_0["Wall time"]
  c_3_1["30 s"]
  c_3_2["Enforced by the runner"]
  c_3_3["Enforced by the runner"]
```

| Limit | Value | Cloudflare Workers | Node.js |
|---|---|---|---|
| CPU time | 50 ms | Enforced by the Worker Loader; the plugin throws when it hits the limit | Not enforced |
| Subrequests | 30 | Enforced by the Worker Loader; the plugin throws when it hits the limit | Not enforced |
| Memory | 128 MB | Not enforced per plugin; the platform’s isolate memory ceiling applies | Not enforced |
| Wall time | 30 s | Enforced by the runner | Enforced by the runner |


Cloudflare’s [32-invocation limit](https://developers.cloudflare.com/workers/runtime-apis/bindings/service-bindings/#limits) caps one plugin call at 30 bridge calls, so a custom runner can lower this limit but cannot raise it.
Settings reads, storage operations, and HTTP requests through the plugin bridge all count toward the Cloudflare subrequest limit. The allowance covers the whole invocation, including any settings page rebuilt after an action.
When a hook or route exceeds the wall-time limit, the invocation fails with `` Plugin <id> exceeded wall-time limit of 30000ms during hook:<name> `` (or `route:<name>`). For a hook, EmDash logs the failure with the prefix `` EmDash: Sandboxed plugin <id> `` and continues the request without that plugin’s result. A plugin route that exceeds the limit fails for its caller.
On Node.js, the production `workerd` runner probes the timed-out plugin’s listener for up to 500 ms. It also allows the invocation one additional `wallTimeMs` interval, measured from the initial timeout, to settle. A responsive handler that completes or fails within that grace period does not trigger a restart or interrupt other plugins’ in-flight calls. The timed-out handler can still run and make bridge calls during the grace period.
If the listener does not respond, or the invocation remains unsettled when the grace period expires, the runner force-stops and restarts `workerd` with the loaded plugins. This also stops yielding loops and handlers that enter a CPU loop after waiting on I/O. All plugins share that process, so recovery interrupts other in-flight calls and resets their in-memory state. New calls wait for pending probes and any resulting restart. The intentional stop does not count toward the crash-retry budget above; startup failures still follow the crash-retry policy.
### Custom resource limits <a id="custom-resource-limits"></a>
[Section titled “Custom resource limits”](#custom-resource-limits)

To use a different Cloudflare subrequest ceiling, supply a module that exports a `createSandboxRunner` factory through the `sandboxRunner` integration option. Pass `limits` in the factory’s `SandboxOptions`, rather than to `sandbox()` or `emdash()` directly. The runner APIs are exported from the runtime-only `@emdash-cms/cloudflare/sandbox` entry point; do not import that entry point into `astro.config.mjs`.
The following module sets a 10-subrequest ceiling while preserving the other options supplied by EmDash.
*src/sandbox-runner.ts*

```ts
import type { SandboxRunnerFactory } from "emdash";import { CloudflareSandboxRunner } from "@emdash-cms/cloudflare/sandbox";
export const createSandboxRunner: SandboxRunnerFactory = (options) =>  new CloudflareSandboxRunner({    ...options,    limits: { ...options.limits, subrequests: 10 },  });
```

In the existing `emdash()` integration configuration, replace `` sandboxRunner: sandbox() `` with the absolute path to that module. The absolute path avoids resolving a relative specifier from EmDash’s generated virtual module.
*astro.config.mjs*

```js
import { fileURLToPath } from "node:url";import emdash from "emdash/astro";
emdash({  sandboxRunner: fileURLToPath(new URL("./src/sandbox-runner.ts", import.meta.url)).replaceAll("\\", "/"),});
```

Keep the Worker Loader binding and `PluginBridge` export described above. A ceiling of 10 is too low for the AT Protocol plugin’s settings and first-login publication sync. Token-refresh sync and publishing with cross-posting can still exceed 30 bridge calls; these paths need plugin-side changes to avoid settings-rendering failures or unsaved external-write results.
## When the runner is unavailable <a id="when-the-runner-is-unavailable"></a>
[Section titled “When the runner is unavailable”](#when-the-runner-is-unavailable)

On Cloudflare Workers, `sandbox()` checks `wrangler.jsonc` at build time. Without a `worker_loaders` binding named `LOADER`, it leaves the runner unset and logs the following warning:
```text
[emdash] Sandboxed plugins are disabled because wrangler.jsonc has no LOADER Worker Loader binding. Worker Loader requires a Workers paid plan.
```

When the project has a `cloudflare.config.ts`, `sandbox()` skips this build-time check and always selects the runner, so a missing binding shows up as the runtime warning below.
A selected runner can still be unavailable at runtime: on Cloudflare Workers when the deployed `LOADER` binding or `PluginBridge` export is missing, and on Node.js when `workerd` is not installed or its binary does not run. EmDash then logs a warning with the cause the runner reports after the colon. The following warning is logged on Cloudflare Workers when the binding is missing:
```text
EmDash: Plugin sandbox is configured but not available on this platform: the worker has no worker_loaders binding named LOADER. Sandboxed plugins will not be loaded.
```

Plugins under `` sandboxed: [] `` are not loaded, installed marketplace and registry plugins do not run, and a new install from the admin fails with the error code `SANDBOX_NOT_AVAILABLE`. The rest of the site is unaffected.
### Running sandboxed plugins in-process <a id="running-sandboxed-plugins-in-process"></a>
[Section titled “Running sandboxed plugins in-process”](#running-sandboxed-plugins-in-process)

Set `` sandbox: false `` in `emdash()` to run the plugins under `` sandboxed: [] `` and installed marketplace plugins in the server process, without isolation or limits. It is a debugging option that tells a bug in a plugin from a bug in the sandbox. The following configuration turns the sandbox off on a Node.js site:
*astro.config.mjs*

```js
emdash({  sandboxRunner: "@emdash-cms/sandbox-workerd/sandbox",  sandbox: false,});
```

On Cloudflare Workers, the runtime refuses to start with `` sandbox: false is not supported in Cloudflare Workers ``.
## Troubleshooting <a id="troubleshooting"></a>
[Section titled “Troubleshooting”](#troubleshooting)

Each entry is headed by the message as the server logs it, or by the error code the admin returns.
### “\[emdash\] Sandboxed plugins are disabled because wrangler.jsonc has no LOADER Worker Loader binding” <a id="emdash-sandboxed-plugins-are-disabled-because-wranglerjsonc-has-no-loader-worker-loader-binding"></a>
[Section titled ““\[emdash\] Sandboxed plugins are disabled because wrangler.jsonc has no LOADER Worker Loader binding””](#emdash-sandboxed-plugins-are-disabled-because-wranglerjsonc-has-no-loader-worker-loader-binding)

The Cloudflare adapter did not select a sandbox runner because the build-time Wrangler config has no `worker_loaders` binding named `LOADER`. This is the expected configuration on the Workers free plan. On a Workers paid plan, enable the binding in `wrangler.jsonc` and rebuild the site.
### “Plugin sandbox is configured but not available on this platform” <a id="plugin-sandbox-is-configured-but-not-available-on-this-platform"></a>
[Section titled ““Plugin sandbox is configured but not available on this platform””](#plugin-sandbox-is-configured-but-not-available-on-this-platform)

The text after the colon names the cause. On Cloudflare Workers, `` the worker has no worker_loaders binding named LOADER `` means the Worker config needs a Worker Loader binding named `LOADER` (`worker_loaders` in `wrangler.jsonc`, or `` LOADER: bindings.workerLoader() `` under `worker.env` in `cloudflare.config.ts`). `` the worker entrypoint does not export PluginBridge `` means the entry file (`main` in `wrangler.jsonc`, or `worker.entrypoint` in `cloudflare.config.ts`) must export `PluginBridge`. Deploying the binding needs the Workers Paid plan.
On Node.js, `` workerd is missing or its binary does not run on this platform `` means the runner could not run `workerd`. Run the installed binary directly so the check cannot download a missing package:
*Terminal window*

```bash
./node_modules/.bin/workerd --version
```

On Windows, run `` node_modules\\.bin\\workerd.cmd --version ``. If the command fails, `workerd` is missing from `node_modules` or the installed binary does not run on this platform. Reinstall on the target platform with optional dependencies enabled.
### “workerd failed to start” <a id="workerd-failed-to-start"></a>
[Section titled ““workerd failed to start””](#workerd-failed-to-start)

Plugin hook and route calls receive this fixed reason when startup fails. Check the server log entry prefixed `` [emdash:workerd] startup failed: `` for the cause. Output from `workerd` itself also appears with the prefix `[emdash:workerd]`.
### “workerd failed to start within 10 seconds” <a id="workerd-failed-to-start-within-10-seconds"></a>
[Section titled ““workerd failed to start within 10 seconds””](#workerd-failed-to-start-within-10-seconds)

The child process started, but its plugin services did not answer within 10 seconds. The lines prefixed `[emdash:workerd]` before this message carry the output of `workerd` itself, including configuration and startup errors. The runner retries on the next invocation after the restart delay, while the retry budget remains available.
### “workerd crashed 5 times in 60 seconds, giving up” <a id="workerd-crashed-5-times-in-60-seconds-giving-up"></a>
[Section titled ““workerd crashed 5 times in 60 seconds, giving up””](#workerd-crashed-5-times-in-60-seconds-giving-up)

The runner has stopped restarting `workerd`. The `` [emdash:workerd] workerd exited with <reason> `` lines before this message name the exit code or signal of each crash. Fix the cause, then restart the server or install or update a plugin to retry.
### `SANDBOX_NOT_AVAILABLE` when installing a plugin <a id="sandbox_not_available-when-installing-a-plugin"></a>
[Section titled “SANDBOX\_NOT\_AVAILABLE when installing a plugin”](#sandbox_not_available-when-installing-a-plugin)

The admin’s install request was refused because the runner is missing or unavailable. When a runner is configured, the error message ends with the same cause as the startup warning above. Configure the runner for the platform, or fix that cause, and redeploy.