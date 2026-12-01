---
title: The plugin manifest | EmDash
source_url: https://docs.emdashcms.com/plugins/creating-plugins/manifest
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:18.924536Z'
content_hash: c559f7efac67869a006e02c15be07fc9d28fceea988739e7b77ebaee2b61dba3
breadcrumbs: []
parent: null
order: 67
license: null
---

# The plugin manifest <a id="_top"></a>

Every sandboxed plugin has an `emdash-plugin.jsonc` file in its root directory. It sits next to `package.json` when the plugin is also an npm package. The manifest identifies the plugin, declares the access and storage it needs, and supplies information for its registry listing and releases. The plugin CLI reads it when validating, building, bundling, publishing, and preparing automated releases.
The file uses JSON with Comments (JSONC), so comments and trailing commas are valid. Keep the `$schema` property created by `` emdash-plugin init ``; editors use the generated schema for completion, while `` emdash-plugin validate `` performs the complete check.
The following example includes each group of fields:
*emdash-plugin.jsonc*

```jsonc
{  "$schema": "./node_modules/@emdash-cms/plugin-cli/schemas/emdash-plugin.schema.json",
  "slug": "gallery",  "publisher": "did:plc:abc123def456",
  "license": "MIT",  "author": { "name": "Jane Doe", "url": "https://example.com" },  "security": { "email": "security@example.com" },  "name": "Gallery",  "description": "Image galleries for EmDash content.",  "keywords": ["gallery", "images"],  "sections": {    "installation": { "file": "./docs/installation.md" },    "faq": { "file": "./docs/faq.md" },  },
  "capabilities": ["content:read"],  "allowedHosts": [],  "storage": {    "galleries": { "indexes": ["contentId"] },  },
  "admin": {    "pages": [{ "path": "/gallery", "label": "Gallery", "icon": "image" }],  },
  "repo": "https://github.com/example/plugin-gallery",  "release": {    "requires": { "env:emdash": ">=0.37.0" },    "artifacts": {      "icon": { "file": "./images/icon.png" },      "screenshots": [{ "file": "./images/editor.png", "lang": "en" }],    },  },}
```

## Identity and version <a id="identity-and-version"></a>
[Section titled “Identity and version”](#identity-and-version)

```mermaid
block-beta
columns 3
  h_0["<b>Field</b>"]
  h_1["<b>Required</b>"]
  h_2["<b>Rules</b>"]
  c_0_0["`slug`"]
  c_0_1["Yes"]
  c_0_2["Starts with a lowercase letter, then uses lowercase letters, digits, `-`, or `_`; maximum 64 characters."]
  c_1_0["`publisher`"]
  c_1_1["Yes"]
  c_1_2["Atmosphere account DID or handle. A DID is recommended because handles can change owners."]
  c_2_0["`version`"]
  c_2_1["Sometimes"]
  c_2_2["Semver 2.0 without build metadata. Omit it when `package.json` supplies the version."]
```

| Field | Required | Rules |
|---|---|---|
| `slug` | Yes | Starts with a lowercase letter, then uses lowercase letters, digits, `-`, or `_`; maximum 64 characters. |
| `publisher` | Yes | Atmosphere account DID or handle. A DID is recommended because handles can change owners. |
| `version` | Sometimes | Semver 2.0 without build metadata. Omit it when `package.json` supplies the version. |


The publisher and slug identify the package in the registry. The slug is also used in plugin route URLs, so it is not the npm package name: use `gallery` for a package such as `@example/plugin-gallery`.
### Keep one version value <a id="keep-one-version-value"></a>
[Section titled “Keep one version value”](#keep-one-version-value)

The build reconciles `version` with `package.json#version`:
- If both files set the version, the values must match.
- If one file sets the version, the build uses it.
- If neither file sets the version, the build fails.

For an npm package, keep the version in `package.json` and omit it from the manifest. A registry-only plugin without `package.json` must set `version` in the manifest.
## Package profile <a id="package-profile"></a>
[Section titled “Package profile”](#package-profile)

The package profile supplies the stable information shown across releases.
```mermaid
block-beta
columns 3
  h_0["<b>Field</b>"]
  h_1["<b>Required</b>"]
  h_2["<b>Rules</b>"]
  c_0_0["`license`"]
  c_0_1["Yes"]
  c_0_2["Non-empty SPDX expression, up to 256 characters."]
  c_1_0["`author` or `authors`"]
  c_1_1["Yes"]
  c_1_2["Use one form. `author` has a `name` of up to 64 graphemes and an optional `url` or `email`; `authors` accepts 1–32 en..."]
  c_2_0["`security` or `securityContacts`"]
  c_2_1["Yes"]
  c_2_2["Use one form. Each contact must contain an `email`, a `url`, or both; the list accepts 1–8 entries."]
  c_3_0["`name`"]
  c_3_1["No"]
  c_3_2["Display name, up to 100 graphemes. The slug is used when this is absent."]
  c_4_0["`description`"]
  c_4_1["No"]
  c_4_2["Short description, up to 140 graphemes."]
  c_5_0["`keywords`"]
  c_5_1["No"]
  c_5_2["Up to five non-empty strings, each no longer than 64 graphemes."]
  c_6_0["`sections`"]
  c_6_1["No"]
  c_6_2["Long-form CommonMark sections for `description`, `installation`, `faq`, `changelog`, and `security`."]
```

| Field | Required | Rules |
|---|---|---|
| `license` | Yes | Non-empty SPDX expression, up to 256 characters. |
| `author` or `authors` | Yes | Use one form. `author` has a `name` of up to 64 graphemes and an optional `url` or `email`; `authors` accepts 1–32 entries. |
| `security` or `securityContacts` | Yes | Use one form. Each contact must contain an `email`, a `url`, or both; the list accepts 1–8 entries. |
| `name` | No | Display name, up to 100 graphemes. The slug is used when this is absent. |
| `description` | No | Short description, up to 140 graphemes. |
| `keywords` | No | Up to five non-empty strings, each no longer than 64 graphemes. |
| `sections` | No | Long-form CommonMark sections for `description`, `installation`, `faq`, `changelog`, and `security`. |


Each section can be an inline string or a file reference relative to the manifest:
*emdash-plugin.jsonc*

```jsonc
"sections": {  "description": "A longer description written in CommonMark.",  "installation": { "file": "./docs/installation.md" },  "security": { "file": "./SECURITY.md" },}
```

Each resolved section is limited to 20,000 bytes and 2,000 graphemes. A file reference must remain inside the manifest directory; absolute paths and `..` paths that escape it are rejected.
`publish` creates the package profile on the first release. Later releases do not replace its profile fields. Edit a published profile with `` emdash-plugin update-package ``: the command previews the changes by default and writes them only with `--yes`.
## Trust contract <a id="trust-contract"></a>
[Section titled “Trust contract”](#trust-contract)

The trust contract consists of `capabilities`, `allowedHosts`, and `storage`. These fields tell an operator what the plugin can access and which plugin-owned collections it creates.
The following declaration permits content reads, permits requests to one API and its subdomains, and creates one storage collection:
*emdash-plugin.jsonc*

```jsonc
"capabilities": ["content:read", "network:request"],"allowedHosts": ["api.example.com", "*.cdn.example.com"],"storage": {  "events": {    "indexes": ["savedAt", ["collection", "savedAt"]],    "uniqueIndexes": ["eventId"],  },}
```

### Capabilities and hosts <a id="capabilities-and-hosts"></a>
[Section titled “Capabilities and hosts”](#capabilities-and-hosts)

All three fields default to empty. The scaffold writes the empty values explicitly so a reviewer can see that the plugin asks for no additional access or collections.
`network:request` requires at least one bare hostname in `allowedHosts`. `network:request:unrestricted` requires an empty list because it deliberately permits any public host. [Capabilities and security](/plugins/creating-plugins/capabilities/) is the canonical reference for every capability, its implications, host patterns, and runtime enforcement.
### Storage <a id="storage"></a>
[Section titled “Storage”](#storage)

Each key in `storage` names one plugin-owned collection. Its `indexes` and `uniqueIndexes` determine which fields the plugin can filter or order by. [Storage](/plugins/creating-plugins/storage/) explains collection names, index design, queries, and pagination.
Changing any part of the trust contract requires a new plugin version because installed sites consented to the earlier declaration. Use a major version for a broadened contract.
## Admin pages and widgets <a id="admin-pages-and-widgets"></a>
[Section titled “Admin pages and widgets”](#admin-pages-and-widgets)

Sandboxed plugins render admin pages and dashboard widgets with [Block Kit](/plugins/creating-plugins/block-kit/). The manifest declares where they appear:
*emdash-plugin.jsonc*

```jsonc
"admin": {  "pages": [{ "path": "/settings", "label": "Settings", "icon": "settings" }],  "widgets": [{ "id": "recent-events", "title": "Recent events", "size": "half" }],}
```

Page paths begin with `/` and contain letters, digits, `/`, `_`, or `-`. Widget IDs use the same lowercase identifier characters as plugin slugs. Widget sizes are `full`, `half`, or `third`.
A page may also set `group` to join a collapsible sidebar folder. Matching is case-sensitive and surrounding whitespace is ignored. A group that matches the group of a collection shown in the sidebar puts the page in that folder; pages sharing any other group, from any plugin, form a folder with that label in the Plugins section.
A plugin that declares a page or widget must define a route named `admin` in `src/plugin.ts`. The bundle check fails if that route is missing because EmDash would have nothing to call for the Block Kit response.
## Release fields <a id="release-fields"></a>
[Section titled “Release fields”](#release-fields)

`release` describes a particular version. The top-level `repo` URL is written into release records and is also used by automated-release setup to bind the package profile to its GitHub repository.
```mermaid
block-beta
columns 2
  h_0["<b>Field</b>"]
  h_1["<b>Purpose</b>"]
  c_0_0["`repo`"]
  c_0_1["HTTPS URL of the source repository. Automated release setup requires a canonical public GitHub repository URL."]
  c_1_0["`release.requires`"]
  c_1_1["Host requirements keyed by `env:` or a package DID, with semver ranges as values."]
  c_2_0["`release.artifacts.icon`"]
  c_2_1["Image shown as the release icon."]
  c_3_0["`release.artifacts.banner`"]
  c_3_1["Banner image for the release listing."]
  c_4_0["`release.artifacts.screenshots`"]
  c_4_1["Ordered screenshot gallery with up to eight entries."]
```

| Field | Purpose |
|---|---|
| `repo` | HTTPS URL of the source repository. Automated release setup requires a canonical public GitHub repository URL. |
| `release.requires` | Host requirements keyed by `env:<name>` or a package DID, with semver ranges as values. |
| `release.artifacts.icon` | Image shown as the release icon. |
| `release.artifacts.banner` | Banner image for the release listing. |
| `release.artifacts.screenshots` | Ordered screenshot gallery with up to eight entries. |


Use `env:emdash` and `env:astro` to set the EmDash and Astro version ranges that can install the release:
*emdash-plugin.jsonc*

```jsonc
"release": {  "requires": {    "env:emdash": ">=0.37.0",    "env:astro": ">=5.0.0 <7.0.0",  },}
```

EmDash checks these requirements before installation. An invalid range fails manifest validation; an incompatible release is not installed.
Artifact file paths are relative to the manifest and must remain inside its directory. PNG, JPEG, and WebP are supported. Each file is limited to 1 MiB and 8,192 pixels in either dimension. An optional `lang` property identifies a localized image with a BCP 47 language tag. Publishing uploads these files separately from the plugin bundle and records their measured type, dimensions, checksum, and personal data server (PDS) blob reference.
## Publisher pinning <a id="publisher-pinning"></a>
[Section titled “Publisher pinning”](#publisher-pinning)

`publisher` prevents an accidental publish from the wrong Atmosphere account. Prefer the account’s DID:
*emdash-plugin.jsonc*

```jsonc
"publisher": "did:plc:abc123def456", // jane.example.com
```

Before publishing or preparing automated releases, the CLI compares the manifest publisher with the active session. A handle is resolved to its current DID for the comparison. A mismatch fails with `MANIFEST_PUBLISHER_MISMATCH`; there is no override flag.
If the wrong session is active, run `` emdash-plugin whoami ``, then switch to the pinned account:
*Terminal window*

```sh
emdash-plugin switch did:plc:abc123def456
```

Change the manifest publisher only when transferring the package to another account.
## Validate the manifest <a id="validate-the-manifest"></a>
[Section titled “Validate the manifest”](#validate-the-manifest)

Validate the manifest before building or publishing:
*Terminal window*

```sh
emdash-plugin validate
```

Pass a file or directory to validate a different manifest:
*Terminal window*

```sh
emdash-plugin validate ./packages/plugin-gallery
```

Validation is offline. It reports duplicate properties, unknown fields, invalid values, mutually exclusive forms, and cross-field errors such as `network:request` without a non-empty `allowedHosts` list.
Continue with [the plugin CLI](/plugins/creating-plugins/cli/) for build commands or [Bundling and publishing](/plugins/creating-plugins/publishing/) for the release flow.