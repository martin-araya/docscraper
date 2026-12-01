---
title: Querying the registry | EmDash
source_url: https://docs.emdashcms.com/plugins/registry-client
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:19.388643Z'
content_hash: 815314ba561788beae72fc8c65c23fd8db7839cd7615337ba51872e6bef589e8
breadcrumbs: []
parent: null
order: 78
license: null
---

# Querying the registry <a id="_top"></a>

This is an advanced topic for building your own software against the [plugin registry](/plugins/registry/). If you only want to install plugins on an EmDash site, you do not need any of this — enable the registry in your config and use the admin dashboard.
The registry’s discovery side is a public, read-only API. The `@emdash-cms/registry-client` package wraps it, so you can build a plugin directory, a search page, or a release feed outside of EmDash. The client runs anywhere `fetch` is available — Node, Workers, the browser, or an Astro site. Astro sites can use `@emdash-cms/registry-loader` to expose the same data through a live content collection.
## Install <a id="install"></a>
[Section titled “Install”](#install)

The `discovery` subpath carries no authentication or OAuth dependencies. Install the client and pin it to an exact version:
*Terminal window*

```sh
npm install @emdash-cms/registry-client@0.6.0
```

## List and resolve packages <a id="list-and-resolve-packages"></a>
[Section titled “List and resolve packages”](#list-and-resolve-packages)

The following Astro page lists every plugin in a registry:
*src/pages/plugins/index.astro*

```text
---import { DiscoveryClient } from "@emdash-cms/registry-client/discovery";
const discovery = new DiscoveryClient({  aggregatorUrl: "https://registry.emdashcms.com",});
const { packages } = await discovery.searchPackages({ q: "", limit: 50 });---
<ul>  {    packages.map((pkg) => (      <li>        <a href={`/plugins/${pkg.handle ? `@${pkg.handle}` : pkg.did}/${pkg.slug}`}>          {pkg.profile?.name ?? pkg.slug}        </a>        {pkg.latestVersion && <span>v{pkg.latestVersion}</span>}        <p>{pkg.profile?.description}</p>      </li>    ))  }</ul>
```

The current verified handle is present when the aggregator has resolved it. Keep the DID form as a fallback and redirect it to the current handle URL when a later response supplies one. A DID and package slug remain the stable package identity when a publisher changes handles.
An exact `q` value can be a handle, DID, or either identity followed by `/slug`. For example, `@example.com/my-gallery` selects one package and `example.com` returns packages from that publisher.
## Use the Astro live loader <a id="use-the-astro-live-loader"></a>
[Section titled “Use the Astro live loader”](#use-the-astro-live-loader)

Install `@emdash-cms/registry-loader`, then register the loader in `src/live.config.ts`:
*src/live.config.ts*

```ts
import { registryLoader } from "@emdash-cms/registry-loader";import { defineLiveCollection } from "astro:content";
export const collections = {  plugins: defineLiveCollection({ loader: registryLoader() }),};
```

Use `` getLiveCollection("plugins", { q, limit }) `` for bounded results and `` getLiveEntry("plugins", { publisher, slug }) `` for one package. Add `` includeLatestRelease: true `` to the collection filter when a listing needs release data such as icons; it costs one extra registry request per package that has a published release, and an entry whose release can’t be loaded within 3 seconds comes back without `latestRelease`. Pass the returned cache hint to `Astro.cache.set()` when the site has an Astro cache provider. Astro live collections do not return pagination metadata, so use `DiscoveryClient.searchPackages()` directly when the interface needs the next cursor.
A package detail page fetches a plugin by its DID and slug, then fetches the latest release:
*src/lib/plugin.ts*

```typescript
import { DiscoveryClient } from "@emdash-cms/registry-client/discovery";
const discovery = new DiscoveryClient({  aggregatorUrl: "https://registry.emdashcms.com",});
export async function getPlugin(did: string, slug: string) {  const pkg = await discovery.getPackage({ did, slug });  const latest = await discovery.getLatestRelease({    did: pkg.did,    package: pkg.slug,  });  return { pkg, latest };}
```

## Discovery methods <a id="discovery-methods"></a>
[Section titled “Discovery methods”](#discovery-methods)

The client exposes one method per aggregator query:
- **`` searchPackages({ q, capability?, limit?, cursor? }) ``** — free-text search, optionally filtered to packages declaring a given access category. Returns `` { packages, cursor? } ``.
- **`` resolvePackage({ handle, slug }) ``** — resolve a package from a handle and slug.
- **`` getPackage({ did, slug }) ``** — fetch a package by its DID and slug.
- **`` listReleases({ did, package, limit?, cursor? }) ``** — releases in descending semantic-version order, including yanked releases.
- **`` getLatestRelease({ did, package }) ``** — the highest non-yanked release selected by the aggregator.

`getPackage()` and `resolvePackage()` can return `historicalReleaseCount` and
`releaseHistoryComplete`. These fields describe the aggregator’s retained operational history,
not publisher-signed metadata. Treat a count of one as a first release only when
`releaseHistoryComplete` is `true`. Missing or incomplete evidence must not bypass a release-age
policy.
`getPackageStatus()` and `resolvePackageStatus()` wrap their corresponding package queries and
map the safe `ListingUnavailable` response to `` { status: "unavailable" } ``. A successful result has
`` { status: "passed", value } ``. Use these methods in a user interface that needs to distinguish an
indexed but unavailable listing from a missing package without rendering publisher-controlled
error content.
Use the withdrawal helper before showing or selecting a release:
*src/lib/plugin.ts*

```typescript
import {  DiscoveryClient,  type ValidatedReleaseView,} from "@emdash-cms/registry-client/discovery";import { evaluateRegistryReleaseWithdrawal } from "@emdash-cms/registry-client/withdrawal";
const discovery = new DiscoveryClient({  aggregatorUrl: "https://registry.emdashcms.com",});
export function canShowRelease(release: ValidatedReleaseView) {  const result = evaluateRegistryReleaseWithdrawal(release, discovery.labelerPolicy);  return release.release !== null && !result.withdrawn;}
```

`withdrawn` is `true` when the applicable labels remove the release from use. Invalid label data
fails closed: `withdrawn` and `malformed` are both `true`.
## Handling untrusted records <a id="handling-untrusted-records"></a>
[Section titled “Handling untrusted records”](#handling-untrusted-records)

The aggregator is an untrusted index that relays records it did not author, so the client validates each one at the boundary. Two rules follow from that:
- **The `profile` and `release` fields can be `null`.** When a relayed record fails validation, the client surfaces it as `null` rather than failing the whole call, so one malformed record does not blank a search page. Always null-check before reading `pkg.profile?.name` or `latest.release?.artifacts.package`.
- **Validate URL schemes yourself before rendering.** Validation checks structure, not URL safety — a `uri` field can carry a `javascript:` scheme. Apply your own `http`/`https` allow-list before putting any registry-supplied URL into an `href` or `src`.

A non-2xx response throws `ClientResponseError` (re-exported from the package), carrying `.error`, `.description`, `.status`, and `.headers`. The reference aggregator returns only exact-CID revisions approved by every required positive-label source. An `atproto-accept-labelers` header declares bare configured DIDs for request and cache identity. The aggregator validates the declaration, but its configured policy remains authoritative.
## Filtering by host compatibility <a id="filtering-by-host-compatibility"></a>
[Section titled “Filtering by host compatibility”](#filtering-by-host-compatibility)

A release can declare environment requirements (an EmDash or Astro version range) in its `requires` block. The `@emdash-cms/registry-client/env` subpath evaluates them, so a directory can flag releases that will not run on a given host:
*src/lib/compat.ts*

```typescript
import { checkEnvCompatibility, hostEnvFromVersions } from "@emdash-cms/registry-client/env";import type { ValidatedReleaseView } from "@emdash-cms/registry-client/discovery";
const host = hostEnvFromVersions("0.37.0", "7.0.0");
// Pass a getLatestRelease() result. The returned array is empty when the// release runs on this host.export function envMismatches(latest: ValidatedReleaseView) {  return checkEnvCompatibility(latest.release?.requires, host);}
```

## What to read next <a id="what-to-read-next"></a>
[Section titled “What to read next”](#what-to-read-next)

- [The plugin registry](/plugins/registry/) — enable and use the registry on an EmDash site
- [Bundling and publishing](/plugins/creating-plugins/publishing/) — publish a plugin to the registry