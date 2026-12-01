---
title: Bundling and publishing | EmDash
source_url: https://docs.emdashcms.com/plugins/creating-plugins/publishing
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:21.110140Z'
content_hash: 2e0f5750ad94f9afbcfc6bc96394504f52daa2645d389c772d356f353db67837
breadcrumbs: []
parent: null
order: 69
license: null
---

# Bundling and publishing <a id="_top"></a>

Publish a working sandboxed plugin so other sites can install it. Publishing is sandboxed-only — native plugins distribute through npm.
Publish directly from the CLI, or use the [automated release service](/plugins/creating-plugins/delegated-releases/) to build and publish from GitHub Actions. Both paths write the release to your [Atmosphere account](#your-atmosphere-account). You only need a separate artifact host when you explicitly choose the direct CLI’s `--url` path.
## Prerequisites <a id="prerequisites"></a>
[Section titled “Prerequisites”](#prerequisites)

- A valid [`emdash-plugin.jsonc`](/plugins/creating-plugins/manifest/) with `slug`, `publisher`, `license`, an author (`author` or `authors`), and a security contact (`security` or `securityContacts`). Run `` emdash-plugin validate `` to confirm.
- A `version` (in `package.json`, or the manifest for registry-only plugins).
- An [Atmosphere account](#your-atmosphere-account) to publish under.

## Choose a publishing method <a id="choose-a-publishing-method"></a>
[Section titled “Choose a publishing method”](#choose-a-publishing-method)

Both methods create publisher-owned package and release records. Choose where the release build should run and which credential should authorize it.
```mermaid
block-beta
columns 3
  h_0["<b>Method</b>"]
  h_1["<b>Use it when</b>"]
  h_2["<b>Account access</b>"]
  c_0_0["`` emdash-plugin publish ``"]
  c_0_1["You build and publish from your computer or another trusted environment."]
  c_0_2["The local CLI session writes the package profile, release, and blobs."]
  c_1_0["Automated releases"]
  c_1_1["GitHub Actions should build releases from version tags or manual workflow runs."]
  c_1_2["The local CLI prepares the profile; the release service retains create-only release and blob authority."]
```

| Method | Use it when | Account access |
|---|---|---|
| `` emdash-plugin publish `` | You build and publish from your computer or another trusted environment. | The local CLI session writes the package profile, release, and blobs. |
| [Automated releases](/plugins/creating-plugins/delegated-releases/) | GitHub Actions should build releases from version tags or manual workflow runs. | The local CLI prepares the profile; the release service retains create-only release and blob authority. |


## Your Atmosphere account <a id="your-atmosphere-account"></a>
[Section titled “Your Atmosphere account”](#your-atmosphere-account)

You publish under an **[Atmosphere account](https://atmosphereaccount.com)**: a portable, user-owned identity used across [Bluesky](https://bsky.app) and other apps in the [AT Protocol](https://atproto.com/) network. One account is your single login across the network, with the same `@handle` everywhere, and your identity and data are not tied to any one app. EmDash uses this account as your publisher identity: every release you publish is a record in your own account, signed in as you.
EmDash uses the same Atmosphere accounts as its [Atmosphere login](/guides/atmosphere-auth/) for sites.
### Use an existing account <a id="use-an-existing-account"></a>
[Section titled “Use an existing account”](#use-an-existing-account)

If you already have a Bluesky account or any other Atmosphere account, sign in with its handle:
*Terminal window*

```sh
emdash-plugin login alice.bsky.social
```

This opens your account provider’s sign-in page in the browser. EmDash never sees your password. `` emdash-plugin whoami `` lists your stored sessions; `` emdash-plugin switch <did> `` changes the active one.
### Sign up for an account <a id="sign-up-for-an-account"></a>
[Section titled “Sign up for an account”](#sign-up-for-an-account)

If you do not have an Atmosphere account yet, create one through any provider, then run `` emdash-plugin login <your-handle> ``. Your options:
- **An app, such as [Bluesky](https://bsky.app).** Signing up for Bluesky creates an Atmosphere account hosted by Bluesky. This is the quickest route.
- **An independent provider.** Community-run or privacy-focused account hosts. Browse options at [atmosphereaccount.com](https://atmosphereaccount.com).
- **Self-hosted.** Run your own provider for full control over your identity and data.

Whichever you choose, the `@handle` from that account is what you pass to `` emdash-plugin login ``, and the account’s DID is what you pin as the [`publisher`](/plugins/creating-plugins/manifest/#publisher-pinning) in your manifest.
## Publish from your plugin directory <a id="publish-from-your-plugin-directory"></a>
[Section titled “Publish from your plugin directory”](#publish-from-your-plugin-directory)

Log in once, then publish from the directory containing `emdash-plugin.jsonc`:
*Terminal window*

```sh
emdash-plugin login alice.example.comemdash-plugin publish
```

`publish` runs the same build and validation checks as `bundle`, creates the gzip archive, uploads it to your personal data server (PDS), uploads any declared listing images, and writes the release record.
When a canonical HTTPS repository is available, the command adds it to the package profile with optional provenance. Profiles without repository metadata also permit releases without provenance. If `` profile setup `` configured the package to require provenance, publish through the generated GitHub Actions workflow instead.
## Bundle <a id="bundle"></a>
[Section titled “Bundle”](#bundle)

`bundle` runs [`build`](/plugins/creating-plugins/cli/#build), validates, collects assets, and creates a tarball. Inside the tarball, `plugin.mjs` is packed as `backend.js` (the filename the registry expects).
The command accepts the following flags:
*Terminal window*

```sh
emdash-plugin bundle [--dir <path>] [--out-dir|-o <path>] [--validate-only]
```

```mermaid
block-beta
columns 3
  h_0["<b>Flag</b>"]
  h_1["<b>Default</b>"]
  h_2["<b>Description</b>"]
  c_0_0["`--dir`"]
  c_0_1["Current directory"]
  c_0_2["Plugin source directory."]
  c_1_0["`--out-dir`, `-o`"]
  c_1_1["`dist`"]
  c_1_2["Output directory for the tarball."]
  c_2_0["`--validate-only`"]
  c_2_1["`false`"]
  c_2_2["Skip the tarball, but still produce `dist/` artifacts."]
```

| Flag | Default | Description |
|---|---|---|
| `--dir` | Current directory | Plugin source directory. |
| `--out-dir`, `-o` | `dist` | Output directory for the tarball. |
| `--validate-only` | `false` | Skip the tarball, but still produce `dist/` artifacts. |


### Tarball contents <a id="tarball-contents"></a>
[Section titled “Tarball contents”](#tarball-contents)

```mermaid
block-beta
columns 3
  h_0["<b>File</b>"]
  h_1["<b>Required</b>"]
  h_2["<b>Description</b>"]
  c_0_0["`manifest.json`"]
  c_0_1["Yes"]
  c_0_2["Generated manifest: id, version, capabilities, hosts, and the hooks and routes read from your source. You do not main..."]
  c_1_0["`backend.js`"]
  c_1_1["Yes"]
  c_1_2["The built, self-contained runtime file (`dist/plugin.mjs`)."]
  c_2_0["`README.md`"]
  c_2_1["No"]
  c_2_2["Plugin documentation."]
  c_3_0["`icon.png`"]
  c_3_1["No"]
  c_3_2["Conventional bundle icon. Must be a readable PNG; 256×256 is recommended."]
  c_4_0["`screenshots/`"]
  c_4_1["No"]
  c_4_2["Up to eight `.png`, `.jpg`, or `.jpeg` files; 1920×1080 or smaller is recommended."]
```

| File | Required | Description |
|---|---|---|
| `manifest.json` | Yes | Generated manifest: id, version, capabilities, hosts, and the hooks and routes read from your source. You do not maintain this by hand. |
| `backend.js` | Yes | The built, self-contained runtime file (`dist/plugin.mjs`). |
| `README.md` | No | Plugin documentation. |
| `icon.png` | No | Conventional bundle icon. Must be a readable PNG; 256×256 is recommended. |
| `screenshots/` | No | Up to eight `.png`, `.jpg`, or `.jpeg` files; 1920×1080 or smaller is recommended. |


### Validation <a id="validation"></a>
[Section titled “Validation”](#validation)

`bundle` (and `--validate-only`) check:
- **Size caps (RFC 0001, decompressed):** total ≤ 256 KB, per-file ≤ 128 KB, ≤ 20 files. The gzipped tarball is a fraction of that.
- **No Node built-ins in `backend.js`** — sandbox code can’t import `fs`, `path`, `child_process`, etc. Use Web APIs, or move that logic to a native plugin.
- **Capability sanity** — names must be in the recognised set.
- **Trust-contract coherence** — the `network:request` / `allowedHosts` cross-rules from [Capabilities and hosts](/plugins/creating-plugins/manifest/#capabilities-and-hosts).
- **Conventional bundle assets** — an unreadable `icon.png` or screenshot is skipped. The CLI warns when the icon is not 256×256 or a screenshot exceeds 1920×1080, but dimensions alone do not fail the bundle. Every included file still counts toward the file and decompressed-size caps.

To inspect the tarball before publishing, list its contents:
*Terminal window*

```sh
emdash-plugin bundletar tzf dist/my-plugin-1.1.0.tar.gz
```

## Publish <a id="publish"></a>
[Section titled “Publish”](#publish)

Publish the current source and host its artifacts on your PDS:
*Terminal window*

```sh
emdash-plugin publish
```

The following manifest block adds listing images. Paths are relative to `emdash-plugin.jsonc`; PNG, JPEG, and WebP are supported.
*emdash-plugin.jsonc*

```jsonc
{  "release": {    "artifacts": {      "icon": { "file": "./icon.png" },      "banner": { "file": "./banner.webp" },      "screenshots": [        { "file": "./images/editor.png" },        { "file": "./images/settings.jpg", "lang": "en" }      ]    }  }}
```

Publishing uploads each declared image to the publisher’s PDS and writes its blob reference into the release record. Each image is limited to 1 MiB and 8,192 pixels in either dimension; a release can declare up to eight screenshots. `bundle` also packs the conventional `icon.png` and the PNG and JPEG files in `screenshots/` into the tarball, whether or not the manifest declares them, and each packed file counts toward the [size caps](#validation) of 128 KB per file and 256 KB in total. Store declared screenshots in another folder, such as `images/`. See [Release fields](/plugins/creating-plugins/manifest/#release-fields) for the complete shape.
What `publish` does:
1. Builds the plugin, validates the decompressed limits, and creates the gzip archive.
2. Resumes your Atmosphere account session and checks [publisher pinning](/plugins/creating-plugins/manifest/#publisher-pinning).
3. Confirms that the OAuth grant includes package and image blob scopes.
4. Uploads the package and declared images to your PDS, then verifies each returned blob CID against the uploaded bytes.
5. Creates the package profile on first publish and writes the immutable release record.

The CLI identifies the published package as `@<publisher-handle>/<slug>`, prints the public page that becomes available after approval, and gives an `` emdash-plugin info … --version <version> --watch `` command. That command reads the labeler’s current checks directly; unapproved package metadata remains absent from aggregator responses and the public plugin site.
If an existing login predates blob publishing, `publish` reports `MISSING_BLOB_SCOPE`. Run `` emdash-plugin logout ``, then log in again to approve the new scopes.
### Use an external package URL <a id="use-an-external-package-url"></a>
[Section titled “Use an external package URL”](#use-an-external-package-url)

Pass `--url` when the package bundle is already available over HTTPS or the account provider does not accept gzip blobs:
*Terminal window*

```sh
emdash-plugin publish --url https://downloads.example.com/gallery-1.0.0.tar.gz
```

The CLI downloads the URL, validates the served bundle, and computes its checksum. It does not upload the package blob on this path. Listing images still use PDS blobs.
To compare the hosted bytes with a local tarball, add `--local`:
*Terminal window*

```sh
emdash-plugin publish \\  --url https://downloads.example.com/gallery-1.0.0.tar.gz \\  --local dist/gallery-1.0.0.tar.gz
```

### Versions are immutable by default <a id="versions-are-immutable-by-default"></a>
[Section titled “Versions are immutable by default”](#versions-are-immutable-by-default)

`` emdash-plugin publish `` refuses to replace an existing release at the same slug and version. Bump `version` before publishing again. The build reads `version` from `package.json` (see [Keep one version value](/plugins/creating-plugins/manifest/#keep-one-version-value)). Bump **major** for a broadened [trust contract](/plugins/creating-plugins/manifest/#trust-contract), **minor** for new hooks or routes, and **patch** for fixes.
### Publisher mismatch <a id="publisher-mismatch"></a>
[Section titled “Publisher mismatch”](#publisher-mismatch)

If `publish` fails with `MANIFEST_PUBLISHER_MISMATCH`, the active session is a different Atmosphere account than the manifest’s pinned `publisher`. Switch to the pinned account with `` emdash-plugin switch <did> ``, or update `publisher` in the manifest if you are genuinely transferring the plugin to a new account. See [Use an existing account](#use-an-existing-account) for managing sessions.
## What to read next <a id="what-to-read-next"></a>
[Section titled “What to read next”](#what-to-read-next)

- [The `emdash-plugin` CLI](/plugins/creating-plugins/cli/) — every command
- [Automated plugin releases](/plugins/creating-plugins/delegated-releases/) — publish from an approved GitHub Actions workflow
- [The manifest](/plugins/creating-plugins/manifest/) — fields, trust contract, publisher pinning
- [Capabilities and security](/plugins/creating-plugins/capabilities/)