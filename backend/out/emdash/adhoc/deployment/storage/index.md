---
title: Choose media storage | EmDash
source_url: https://docs.emdashcms.com/deployment/storage
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:22.486275Z'
content_hash: 784ead153d643133415cf7899f2e9d90fcf7f68a6fbae26e2b63082cff56f66c
breadcrumbs: []
parent: null
order: 21
license: null
---

# Choose media storage <a id="_top"></a>

Choose one storage adapter for uploaded media. A database backup contains media metadata, not the stored files, so back up the storage backend separately.
## Overview <a id="overview"></a>
[Section titled “Overview”](#overview)

```mermaid
block-beta
columns 3
  h_0["<b>Storage</b>"]
  h_1["<b>Use it when</b>"]
  h_2["<b>Signed uploads</b>"]
  c_0_0["**R2 binding**"]
  c_0_1["The site runs on Cloudflare Workers"]
  c_0_2["No"]
  c_1_0["**S3**"]
  c_1_1["A Node.js site uses AWS S3, R2’s S3 API, MinIO, or compatible storage"]
  c_1_2["Yes"]
  c_2_0["**Local**"]
  c_2_1["A Node.js site has one writable persistent volume"]
  c_2_2["No"]
```

| Storage | Use it when | Signed uploads |
|---|---|---|
| **R2 binding** | The site runs on Cloudflare Workers | No |
| **S3** | A Node.js site uses AWS S3, R2’s S3 API, MinIO, or compatible storage | Yes |
| **Local** | A Node.js site has one writable persistent volume | No |


When the R2 or S3 adapter has a `publicUrl`, rendered media components and the site settings media URLs returned by `getSiteSettings()` and `getSiteSetting()` use it. The admin, the REST API, and URLs stored in content keep the `/_emdash/api/media/file/` route.
## Cloudflare R2 binding <a id="cloudflare-r2-binding"></a>
[Section titled “Cloudflare R2 binding”](#cloudflare-r2-binding)

Use the R2 binding adapter on Cloudflare Workers. The binding supplies access at runtime, so the site does not need R2 access keys.
*astro.config.mjs*

```js
import emdash from "emdash/astro";import { r2 } from "@emdash-cms/cloudflare";
export default defineConfig({  integrations: [    emdash({      storage: r2({ binding: "MEDIA" }),    }),  ],});
```

### Configuration <a id="configuration"></a>
[Section titled “Configuration”](#configuration)

```mermaid
block-beta
columns 3
  h_0["<b>Option</b>"]
  h_1["<b>Type</b>"]
  h_2["<b>Description</b>"]
  c_0_0["`binding`"]
  c_0_1["`string`"]
  c_0_2["R2 binding name from `wrangler.jsonc`"]
  c_1_0["`publicUrl`"]
  c_1_1["`string`"]
  c_1_2["Optional public URL for the bucket"]
```

| Option | Type | Description |
|---|---|---|
| `binding` | `string` | R2 binding name from `wrangler.jsonc` |
| `publicUrl` | `string` | Optional public URL for the bucket |


### Setup <a id="setup"></a>
[Section titled “Setup”](#setup)

Add the R2 binding to your Wrangler configuration:
- [wrangler.jsonc](#tab-panel-0-0)
- [wrangler.toml](#tab-panel-0-1)

```jsonc
{  "r2_buckets": [    {      "binding": "MEDIA",      "bucket_name": "emdash-media"    }  ]}
```

```toml
[[r2_buckets]]binding = "MEDIA"bucket_name = "emdash-media"
```

### Public access <a id="public-access"></a>
[Section titled “Public access”](#public-access)

To serve media from a public bucket, connect a [custom domain](https://developers.cloudflare.com/r2/buckets/public-buckets/#custom-domains) with the Cloudflare API, then set its origin as `publicUrl`. Cloudflare’s `r2.dev` development URL is rate-limited and is not intended for production traffic.
```js
storage: r2({  binding: "MEDIA",  publicUrl: "https://media.example.com",});
```

If the same bucket stores automatic JSON backups, a public bucket origin can expose objects under `backups/`. Use a private bucket and EmDash’s media route, or restrict the public origin to media objects. See [Backups](/guides/backups/#use-json-backups-for-inspection).
## S3-compatible storage <a id="s3-compatible-storage"></a>
[Section titled “S3-compatible storage”](#s3-compatible-storage)

The S3 adapter works on Node.js with Cloudflare R2’s S3 API, AWS S3, MinIO, and compatible services.
The following configuration resolves the endpoint, bucket, credentials, region, and optional public URL from `S3_*` variables when the Node.js process starts:
*astro.config.mjs*

```js
import emdash, { s3 } from "emdash/astro";
export default defineConfig({  integrations: [    emdash({      storage: s3(),    }),  ],});
```

### Configuration <a id="configuration-1"></a>
[Section titled “Configuration”](#configuration-1)

```mermaid
block-beta
columns 4
  h_0["<b>Option</b>"]
  h_1["<b>Type</b>"]
  h_2["<b>Required</b>"]
  h_3["<b>Description</b>"]
  c_0_0["`endpoint`"]
  c_0_1["`string`"]
  c_0_2["yes"]
  c_0_3["S3 endpoint URL"]
  c_1_0["`bucket`"]
  c_1_1["`string`"]
  c_1_2["yes"]
  c_1_3["Bucket name"]
  c_2_0["`accessKeyId`"]
  c_2_1["`string`"]
  c_2_2["no\*"]
  c_2_3["Access key"]
  c_3_0["`secretAccessKey`"]
  c_3_1["`string`"]
  c_3_2["no\*"]
  c_3_3["Secret key"]
  c_4_0["`region`"]
  c_4_1["`string`"]
  c_4_2["no"]
  c_4_3["Region (default: `'auto'`)"]
  c_5_0["`publicUrl`"]
  c_5_1["`string`"]
  c_5_2["no"]
  c_5_3["Optional CDN or public URL"]
```

| Option | Type | Required | Description |
|---|---|---|---|
| `endpoint` | `string` | yes | S3 endpoint URL |
| `bucket` | `string` | yes | Bucket name |
| `accessKeyId` | `string` | no\* | Access key |
| `secretAccessKey` | `string` | no\* | Secret key |
| `region` | `string` | no | Region (default: `"auto"`) |
| `publicUrl` | `string` | no | Optional CDN or public URL |


\* Both `accessKeyId` and `secretAccessKey` must be provided together, or both omitted.
### Resolving S3 config from environment variables <a id="resolving-s3-config-from-environment-variables"></a>
[Section titled “Resolving S3 config from environment variables”](#resolving-s3-config-from-environment-variables)

Any field omitted from `s3({...})` is read from the matching `S3_*` environment variable
when the process starts. This lets you build a container image once and inject credentials
at boot without a rebuild. Explicit values in `s3({...})` always take precedence over
environment variables.
```mermaid
block-beta
columns 3
  h_0["<b>Environment variable</b>"]
  h_1["<b>Field</b>"]
  h_2["<b>Notes</b>"]
  c_0_0["`S3_ENDPOINT`"]
  c_0_1["`endpoint`"]
  c_0_2["Must be a valid `http`/`https` URL"]
  c_1_0["`S3_BUCKET`"]
  c_1_1["`bucket`"]
  c_1_2["-"]
  c_2_0["`S3_ACCESS_KEY_ID`"]
  c_2_1["`accessKeyId`"]
  c_2_2["-"]
  c_3_0["`S3_SECRET_ACCESS_KEY`"]
  c_3_1["`secretAccessKey`"]
  c_3_2["-"]
  c_4_0["`S3_REGION`"]
  c_4_1["`region`"]
  c_4_2["Defaults to `'auto'`"]
  c_5_0["`S3_PUBLIC_URL`"]
  c_5_1["`publicUrl`"]
  c_5_2["Optional CDN prefix"]
```

| Environment variable | Field | Notes |
|---|---|---|
| `S3_ENDPOINT` | `endpoint` | Must be a valid `http`/`https` URL |
| `S3_BUCKET` | `bucket` |  |
| `S3_ACCESS_KEY_ID` | `accessKeyId` |  |
| `S3_SECRET_ACCESS_KEY` | `secretAccessKey` |  |
| `S3_REGION` | `region` | Defaults to `"auto"` |
| `S3_PUBLIC_URL` | `publicUrl` | Optional CDN prefix |


Environment variables are read from `process.env` when the process starts. This is a
Node-only feature.
Calling `s3()` with no arguments reads every field from the `S3_*` environment variables:
*astro.config.mjs — runtime environment variable example*

```js
import emdash, { s3 } from "emdash/astro";
export default defineConfig({  integrations: [    emdash({      // s3() with no args: all fields from S3_* environment variables      storage: s3(),
      // Or mix: override one field, rest from environment      // storage: s3({ publicUrl: "https://cdn.example.com" }),    }),  ],});
```

### R2 via S3 API <a id="r2-via-s3-api"></a>
[Section titled “R2 via S3 API”](#r2-via-s3-api)

Use the S3 adapter on Node.js when direct signed uploads to R2 are required. Create scoped R2 API credentials with the Cloudflare API or CLI, then set the following runtime variables:
*.env.example*

```text
S3_ENDPOINT=https://<account-id>.r2.cloudflarestorage.comS3_BUCKET=emdash-mediaS3_ACCESS_KEY_ID=<r2-access-key-id>S3_SECRET_ACCESS_KEY=<r2-secret-access-key>S3_REGION=autoS3_PUBLIC_URL=https://media.example.com
```

Keep the real values in the Node.js hosting platform’s secret manager. The public URL is optional and does not replace the S3 API endpoint used for uploads.
### MinIO <a id="minio"></a>
[Section titled “MinIO”](#minio)

Point the same runtime variables at MinIO. Set `S3_ENDPOINT` to the MinIO API origin, `S3_BUCKET` to the bucket name, and the two credential variables to a scoped MinIO access key. Set `S3_PUBLIC_URL` only when that origin serves the bucket’s objects publicly.
## Local filesystem <a id="local-filesystem"></a>
[Section titled “Local filesystem”](#local-filesystem)

Use local storage for development or a single Node.js server with a persistent disk. Files are stored in a directory on that disk.
*astro.config.mjs*

```js
import emdash, { local } from "emdash/astro";
export default defineConfig({  integrations: [    emdash({      storage: local({        directory: "./uploads",        baseUrl: "/_emdash/api/media/file",      }),    }),  ],});
```

### Configuration <a id="configuration-2"></a>
[Section titled “Configuration”](#configuration-2)

```mermaid
block-beta
columns 3
  h_0["<b>Option</b>"]
  h_1["<b>Type</b>"]
  h_2["<b>Description</b>"]
  c_0_0["`directory`"]
  c_0_1["`string`"]
  c_0_2["Directory path for file storage"]
  c_1_0["`baseUrl`"]
  c_1_1["`string`"]
  c_1_2["Base URL for serving files"]
```

| Option | Type | Description |
|---|---|---|
| `directory` | `string` | Directory path for file storage |
| `baseUrl` | `string` | Base URL for serving files |


The `baseUrl` should match EmDash’s media file endpoint (`/_emdash/api/media/file`) unless you configure a custom static file server.
## Use separate storage for separate environments <a id="use-separate-storage-for-separate-environments"></a>
[Section titled “Use separate storage for separate environments”](#use-separate-storage-for-separate-environments)

The following configuration uses a local directory during development and R2 in the Cloudflare production build:
*astro.config.mjs*

```js
import emdash, { local } from "emdash/astro";import { r2 } from "@emdash-cms/cloudflare";
const storage = import.meta.env.PROD  ? r2({ binding: "MEDIA" })  : local({      directory: "./uploads",      baseUrl: "/_emdash/api/media/file",    });
export default defineConfig({  integrations: [emdash({ storage })],});
```

## Signed uploads <a id="signed-uploads"></a>
[Section titled “Signed uploads”](#signed-uploads)

The S3 adapter supports signed upload URLs, allowing clients to upload directly to storage without passing through your server. This improves performance for large files.
Signed uploads are automatic when using the S3 adapter. The admin interface uses them when available.
Adapters that support signed uploads:
- **S3** (including R2 via S3 API)

Adapters that do not support signed uploads:
- **R2 binding** (use S3 adapter with R2 credentials instead)
- **Local**

A signed upload URL accepts uploads until it expires, so EmDash does not keep a confirmed file at the key the URL writes to. When a signed upload is confirmed, EmDash copies the file to a new key, makes the media item ready under that key, and deletes the original. The copy uses the adapter’s optional `copy()` method, which the S3 adapter implements as a copy inside the bucket. For an adapter without `copy()`, EmDash downloads the file and uploads it again.
## Storage interface <a id="storage-interface"></a>
[Section titled “Storage interface”](#storage-interface)

All storage adapters implement the same interface:
```typescript
interface Storage {  upload(options: {    key: string;    body: Buffer | Uint8Array | ReadableStream;    contentType: string;  }): Promise<UploadResult>;
  download(key: string, options?: DownloadOptions): Promise<DownloadResult>;  copy?(options: { sourceKey: string; key: string; contentType: string }): Promise<void>;  delete(key: string): Promise<void>;  exists(key: string): Promise<boolean>;  list(options?: ListOptions): Promise<ListResult>;  getSignedUploadUrl(options: SignedUploadOptions): Promise<SignedUploadUrl>;  getPublicUrl(key: string): string;}
```

This consistency allows switching storage backends without changing application code.
### Byte ranges <a id="byte-ranges"></a>
[Section titled “Byte ranges”](#byte-ranges)

The media route, `/_emdash/api/media/file/`, answers HTTP `Range` requests. Safari only plays video from servers that support them, and other browsers use them to seek. The route passes the requested range to `download()` as `options.range`, which is either `` { offset, length } `` or `` { suffix } `` for the last `suffix` bytes. `length` is omitted for an open-ended range such as `bytes=500-`.
An adapter that supports ranges returns the part of the requested range that lies within the file and sets `` range: { offset, length } `` on the result to describe it. `size` is always the size of the whole file. When an adapter can’t serve a range, including one that starts past the end of the file, it returns the whole file without `range`. The route then responds with the whole file, or with `` 416 Range Not Satisfiable `` if the range starts past the end.
The R2, S3, and local adapters support ranges. Range support is optional for a custom adapter: when it ignores `options`, range requests receive the whole file, or `416` if the range starts past the end.