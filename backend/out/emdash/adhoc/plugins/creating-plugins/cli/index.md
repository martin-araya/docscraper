---
title: The `emdash-plugin` CLI | EmDash
source_url: https://docs.emdashcms.com/plugins/creating-plugins/cli
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:21.095833Z'
content_hash: 973d50ce102a2004adf6dde1d53fd5dd9ee015613cac308d3db3171d59ebc282
breadcrumbs: []
parent: null
order: 64
license: null
---

# The \`emdash-plugin\` CLI <a id="_top"></a>

`@emdash-cms/plugin-cli` scaffolds, builds, validates, and publishes sandboxed plugins. It also manages publisher sign-in, package profiles, registry discovery, and automated releases. The installed binary is `emdash-plugin`.
The CLI uses an [Atmosphere account](/plugins/creating-plugins/publishing/#your-atmosphere-account) as the publisher identity for package profiles and releases.
## Install the CLI <a id="install-the-cli"></a>
[Section titled “Install the CLI”](#install-the-cli)

Plugins created with `` pnpm dlx @emdash-cms/plugin-cli init `` already include the CLI as a pinned development dependency. Add it to an existing plugin before using the other commands:
*Terminal window*

```sh
pnpm add -D @emdash-cms/plugin-cli
```

The examples use `` pnpm exec emdash-plugin `` so each command runs the version installed in the plugin. Use `` pnpm dlx `` for the one-off `init` command, not for repeated build, login, or release commands.
## Commands <a id="commands"></a>
[Section titled “Commands”](#commands)

The CLI provides the following commands:
```text
emdash-plugin init [name]                    Scaffold a new sandboxed pluginemdash-plugin build                          Build dist/ (plugin.mjs, manifest.json, index.mjs)emdash-plugin dev                            Watch sources and rebuild on changeemdash-plugin bundle                         Pack dist/ + assets into a registry tarballemdash-plugin validate [path]                Validate emdash-plugin.jsonc against the schemaemdash-plugin publish                        Build, upload, and publish a releaseemdash-plugin update-package [--yes]         Preview or apply package-profile changesemdash-plugin profile setup                  Prepare the signed package profile for delegated releasesemdash-plugin release setup                  Create the delegated-release GitHub Actions workflowemdash-plugin release plan                   Plan repository releases for GitHub Actionsemdash-plugin release prepare <slug[@ver]>   Prepare one repository package for GitHub Actionsemdash-plugin login <handle-or-did>          Sign in with your Atmosphere accountemdash-plugin logout [--did <did>]           Revoke the active sessionemdash-plugin whoami                         Show stored sessionsemdash-plugin switch <did>                   Switch the active publisher sessionemdash-plugin search <query>                 Free-text registry searchemdash-plugin info <handle-or-did> <slug>    Show package details or listing-check status
```

Run `` emdash-plugin <command> --help `` for the current arguments and flags. Commands intended for scripts, including `validate`, `publish`, `update-package`, `search`, `info`, `login`, and `whoami`, provide JSON output where their help lists `--json`. Discovery commands accept `` --registry-url <url> `` or the `EMDASH_REGISTRY_URL` environment variable.
Human-readable output identifies registry packages as `@<publisher-handle>/<slug>`. An npm package name is labelled **npm package** when build diagnostics need to show it.
The following example shows the two scripts most plugins add to `package.json`:
*package.json*

```json
{  "scripts": {    "build": "emdash-plugin build",    "dev": "emdash-plugin dev"  }}
```

## `init` <a id="init"></a>
[Section titled “init”](#init)

Create a new plugin with `init`:
*Terminal window*

```sh
pnpm dlx @emdash-cms/plugin-cli init my-plugin
```

This scaffolds `emdash-plugin.jsonc`, `src/plugin.ts`, `package.json`, `tsconfig.json`, `vitest.config.ts`, a workerd-backed test, a README, `AGENTS.md`, a local `creating-plugins` skill, and package-manager configuration. `.agents/skills` and `.claude/skills` link to the canonical `skills` directory, and `.claude/CLAUDE.md` links to `AGENTS.md`, so Codex and Claude use the same project guidance. The source starts with one route assigned to a `SandboxedPlugin`-typed constant and exported as default. The test invokes that route through EmDash’s production sandbox wrapper and host bridge.
Interactive setup asks for the publisher, author, security contact, and source repository, then shows the complete project summary before writing. Required fields cannot be skipped.
The CLI detects whether npm, pnpm, Yarn, or Bun launched it and generates matching commands. Override the choice with `--package-manager`. A pnpm scaffold includes the reviewed build-script policy needed by `esbuild`.
Non-interactive setup requires explicit ownership metadata. Use the following form in scripts:
*Terminal window*

```sh
pnpm dlx @emdash-cms/plugin-cli init my-plugin --yes \  --publisher did:plc:abc123def456 \  --author-name "Jane Doe" \  --security-email security@example.com
```

Pass `--use-detected` to opt into the active publisher session and local Git author or repository metadata. Without that flag, `--yes` does not copy identity-bearing local defaults.
## `build` <a id="build"></a>
[Section titled “build”](#build)

`build` reads `emdash-plugin.jsonc`, `src/plugin.ts`, and an optional sibling `package.json`, and emits the following files:
```mermaid
block-beta
columns 2
  h_0["<b>Artifact</b>"]
  h_1["<b>What it is</b>"]
  c_0_0["`dist/plugin.mjs` (+ `dist/plugin.d.mts`)"]
  c_0_1["The hooks and routes. Loaded in-process (`` plugins: () ``) and by the sandbox loader (`` sandboxed: () ``)."]
  c_1_0["`dist/manifest.json`"]
  c_1_1["The plugin’s manifest, including the hooks and routes read from `src/plugin.ts`. `bundle` includes this file as-is; n..."]
  c_2_0["`dist/index.mjs` (+ `dist/index.d.mts`)"]
  c_2_1["The descriptor module a site imports in `astro.config.mjs`. Emitted only when a sibling `package.json` exists; regist..."]
```

| Artifact | What it is |
|---|---|
| `dist/plugin.mjs` (+ `dist/plugin.d.mts`) | The hooks and routes. Loaded in-process (`` plugins: [] ``) and by the sandbox loader (`` sandboxed: [] ``). |
| `dist/manifest.json` | The plugin’s manifest, including the hooks and routes read from `src/plugin.ts`. `bundle` includes this file as-is; npm consumers read it without parsing the JSONC source. |
| `dist/index.mjs` (+ `dist/index.d.mts`) | The descriptor module a site imports in `astro.config.mjs`. Emitted only when a sibling `package.json` exists; registry-only plugins skip it, since nothing imports it. |


`dist/` is build output. Do not commit it. The scaffold’s `.gitignore` excludes it. Run `` emdash-plugin build `` before packing or publishing the npm package so its `files` list has the generated artifacts to include.
## `dev` <a id="dev"></a>
[Section titled “dev”](#dev)

Watches `src/**`, `emdash-plugin.jsonc`, and `package.json`, debouncing rebuilds at 150 ms. Rebuilds are serialised. On a **failed** rebuild it leaves the last good `dist/` in place, so a site importing the plugin via a workspace/file link keeps working until the next successful build. Ctrl-C drains cleanly.
Develop against a real site by running `` pnpm dev `` in the plugin directory and installing it into the site with `` pnpm add file:../path/to/plugin ``. Import the plugin’s default export into `` emdash({ sandboxed: [...] }) ``. The [first-plugin tutorial](/plugins/creating-plugins/your-first-plugin/#register-the-plugin) shows the complete setup.
## `validate` <a id="validate"></a>
[Section titled “validate”](#validate)

Validate the manifest in the current directory, or pass a different plugin directory:
*Terminal window*

```sh
emdash-plugin validate          # ./emdash-plugin.jsoncemdash-plugin validate path/    # a specific directory
```

Offline schema check with `tsc`-style `file:line:column` diagnostics, including the manifest’s cross-field rules. No network. Good as a pre-commit or CI gate. See [the manifest reference](/plugins/creating-plugins/manifest/).
## `bundle` <a id="bundle"></a>
[Section titled “bundle”](#bundle)

`bundle` is a thin packaging step on top of `build`:
1. Runs `build` to produce `dist/`.
2. Validates the bundle: no Node-builtin imports, no oversized files, capability sanity.
3. Collects optional assets — README, icon, screenshots.
4. Tarballs. Inside the tarball, `plugin.mjs` is packed as `backend.js` (the filename the registry expects). The output is `dist/<slug>-<version>.tar.gz`.

`--validate-only` skips tarball creation but still produces the `dist/` artifacts — “validate” implies “build first”.
## `publish` <a id="publish"></a>
[Section titled “publish”](#publish)

`publish` builds and validates the plugin, uploads the package and listing images to your PDS, then writes the release record.
*Terminal window*

```sh
emdash-plugin login alice.example.comemdash-plugin publish
```

`publish` reads the manifest for profile fields and enforces [publisher pinning](/plugins/creating-plugins/manifest/#publisher-pinning). Keep the license, author, security contact, and other package information in the manifest. The older profile flags and `--no-manifest` remain available for legacy scripted publishing; check `` publish --help `` before maintaining one of those flows.
Pass `` --url <https-url> `` to use an externally hosted package bundle. The CLI downloads and validates the URL before publishing. Add `` --local <path> `` to verify that a local tarball matches the downloaded bytes.
Follow [Bundling and publishing](/plugins/creating-plugins/publishing/) for the complete local release flow.
## `info` <a id="info"></a>
[Section titled “info”](#info)

`info` shows the approved package details from the aggregator. After publishing, pass the release version and `--watch` to follow the current profile and release listing checks:
*Terminal window*

```sh
emdash-plugin info plugins.emdashcms.com audit-log --version 0.2.2 --watch
```

Before approval, the command reads status directly from the labeler and prints only the package identifier and check state. It does not return unapproved package metadata from the aggregator. Once the package and release are public, it prints the approved details and canonical plugin-page URL. Stop watching with Ctrl-C without affecting the published records or listing checks.
Use `` --labeler-url <origin> `` or `EMDASH_LABELER_URL` when checking a registry that uses a different labeler.
## `update-package` <a id="update-package"></a>
[Section titled “update-package”](#update-package)

Use `update-package` to change an existing package profile without creating a release. It reads the profile fields in `emdash-plugin.jsonc`, fetches the current signed profile, and prints the proposed changes:
*Terminal window*

```sh
emdash-plugin update-package
```

The command is a dry run unless you pass `--yes`:
*Terminal window*

```sh
emdash-plugin update-package --yes
```

The write uses the current record CID as a precondition. If another process changes the profile after the command reads it, the update fails with `STALE_RECORD` instead of overwriting the newer record. Removing an optional property from the manifest leaves its published value unchanged; set the intended replacement explicitly.
## `` profile setup `` <a id="profile-setup"></a>
[Section titled “profile setup”](#profile-setup)

`` profile setup `` prepares the publisher-owned package profile for automated releases. It creates a missing profile from `emdash-plugin.jsonc`, or adds delegated-release settings to an existing valid profile without replacing its package metadata.
Run the interactive setup from the plugin directory. From elsewhere in a monorepo, pass `` --dir <plugin-directory> ``:
*Terminal window*

```sh
emdash-plugin profile setup
```

```mermaid
block-beta
columns 3
  h_0["<b>Flag</b>"]
  h_1["<b>Default</b>"]
  h_2["<b>Description</b>"]
  c_0_0["`` --dir ``"]
  c_0_1["Current directory"]
  c_0_2["Plugin source directory."]
  c_1_0["`` --repository ``"]
  c_1_1["Manifest `repo`, then Git `origin`"]
  c_1_2["Canonical public GitHub repository URL. Interactive setup pre-fills a detected GitHub remote or asks when none is ava..."]
  c_2_0["`` --provenance ``"]
  c_2_1["`required`"]
  c_2_2["Use `required` for provenance-backed releases or `optional` to permit local releases without provenance. Interactive ..."]
  c_3_0["`` --confirmation ``"]
  c_3_1["`escalation-only`"]
  c_3_2["Use `escalation-only` for permission increases or `always` for every release."]
  c_4_0["`--yes`, `-y`"]
  c_4_1["`false`"]
  c_4_2["Accept the default policy without prompting. Required when a non-interactive run would change the profile."]
```

| Flag | Default | Description |
|---|---|---|
| `` --dir <path> `` | Current directory | Plugin source directory. |
| `` --repository <url> `` | Manifest `repo`, then Git `origin` | Canonical public GitHub repository URL. Interactive setup pre-fills a detected GitHub remote or asks when none is available. |
| `` --provenance <mode> `` | `required` | Use `required` for provenance-backed releases or `optional` to permit local releases without provenance. Interactive setup asks. |
| `` --confirmation <mode> `` | `escalation-only` | Use `escalation-only` for permission increases or `always` for every release. |
| `--yes`, `-y` | `false` | Accept the default policy without prompting. Required when a non-interactive run would change the profile. |


The command uses the active CLI login to write the profile. It refuses to replace a different signed repository. Rerun it with `` --provenance required|optional `` to change the signed provenance policy while preserving the repository, approvers, and package metadata. Run `` emdash-plugin switch <did> `` when the active account does not match the manifest publisher. For provenance-backed releases, run `` emdash-plugin release setup `` after publishing the profile.
## `` release setup `` <a id="release-setup"></a>
[Section titled “release setup”](#release-setup)

`` release setup `` runs package-profile setup from one plugin directory, then creates one shared `.github/workflows/emdash-release.yml` at the Git repository root. Nested plugin packages reuse the same workflow. Run it from a plugin directory or pass `` --dir <plugin-directory> ``; the repository root does not identify which package profile to prepare.
*Terminal window*

```sh
emdash-plugin release setup
```

It accepts the `` profile setup `` flags plus the following workflow options:
```mermaid
block-beta
columns 3
  h_0["<b>Flag</b>"]
  h_1["<b>Default</b>"]
  h_2["<b>Description</b>"]
  c_0_0["`` --service-url ``"]
  c_0_1["`https://releases.emdashcms.com`"]
  c_0_2["HTTPS origin used by the generated Action."]
  c_1_0["`` --action-ref ``"]
  c_1_1["`main`"]
  c_1_2["EmDash repository ref containing the release Action."]
  c_2_0["`` --trigger ``"]
  c_2_1["`auto`"]
  c_2_2["Release source: `changesets`, `tags`, or `manual`. `auto` offers Changesets when `.changeset/config.json` exists."]
  c_3_0["`--force`"]
  c_3_1["`false`"]
  c_3_2["Replace an existing generated workflow. Without it, setup leaves the existing file unchanged."]
```

| Flag | Default | Description |
|---|---|---|
| `` --service-url <origin> `` | `https://releases.emdashcms.com` | HTTPS origin used by the generated Action. |
| `` --action-ref <ref> `` | `main` | EmDash repository ref containing the release Action. |
| `` --trigger <mode> `` | `auto` | Release source: `changesets`, `tags`, or `manual`. `auto` offers Changesets when `.changeset/config.json` exists. |
| `--force` | `false` | Replace an existing generated workflow. Without it, setup leaves the existing file unchanged. |


When setup detects Changesets in an interactive terminal, it asks how EmDash plugins should be released. **Follow Changesets releases** publishes the same versions for packages containing `emdash-plugin.jsonc`. The other choices follow `<slug>@<version>` tags or allow manual runs only. In non-interactive use, `auto` selects Changesets when a valid root configuration exists and package tags otherwise.
The Changesets variant is a reusable workflow. Add one caller job after the existing Changesets publish job and pass its official published-package JSON output. Private EmDash-only packages require `` privatePackages.version: true `` and `` privatePackages.tag: true ``; setup warns when either option is missing.
The command never pushes the generated workflow. The first automated run creates a repository connection request using GitHub OpenID Connect; no Actions secret is required. Follow [Automated plugin releases](/plugins/creating-plugins/delegated-releases/) to review the workflow, authorise the release service, connect the repository, and publish the first release.
## `` release plan `` <a id="release-plan"></a>
[Section titled “release plan”](#release-plan)

`` release plan `` is used by the generated workflow. With `` --published-packages <json> ``, it maps the Changesets Action output to packages containing `emdash-plugin.jsonc`, verifies their versions, and writes a JSON selector matrix to `GITHUB_OUTPUT`. With `` --package <slug[@version]> ``, it validates one manual selector. The command does not build or publish packages.
## `` release prepare `` <a id="release-prepare"></a>
[Section titled “release prepare”](#release-prepare)

`` release prepare `` is the generated workflow’s package resolver. It finds one plugin manifest in the repository, checks an optional tag version, builds the package, and writes its package, publisher, directory, and bundle outputs to `GITHUB_OUTPUT`.
The generated workflow passes a package tag automatically:
*Terminal window*

```sh
emdash-plugin release prepare gallery@1.2.3
```

Pass a plain plugin ID for a manual workflow run. The command uses the version from that package’s manifest. Duplicate plugin IDs, missing packages, and version mismatches fail before provenance is created.
## Programmatic API <a id="programmatic-api"></a>
[Section titled “Programmatic API”](#programmatic-api)

Build or bundle a plugin from Node.js by importing the CLI’s programmatic functions:
```ts
import { buildPlugin, bundlePlugin } from "@emdash-cms/plugin-cli";
await buildPlugin({ dir: "./my-plugin" });const result = await bundlePlugin({ dir: "./my-plugin" });
```

For discovery and credential helpers, import from `@emdash-cms/registry-client`.