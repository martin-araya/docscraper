---
title: REST API Reference | EmDash
source_url: https://docs.emdashcms.com/reference/rest-api
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:23.366148Z'
content_hash: b14cdb0298e475a58aeb08cfcd0c5d16db0ea32ea54489a597688b98a2981883
breadcrumbs: []
parent: null
order: 88
license: null
---

# REST API Reference <a id="_top"></a>

EmDash exposes its supported application programming interface (API) under `/_emdash/api/`. Use the generated OpenAPI 3.1 document for request parameters, bodies, response schemas, status codes, and client generation:
```text
GET /_emdash/api/openapi.json
```

The document is generated from the same Zod schemas used by the API. It also reflects the configured maximum media upload size.
## Public contract boundary <a id="public-contract-boundary"></a>
[Section titled “Public contract boundary”](#public-contract-boundary)

The OpenAPI document is the boundary of the supported REST API. EmDash also has routes for its admin interface and protocol workflows. A route that exists in the source tree but is absent from OpenAPI is not a supported REST operation for external clients.
This distinction applies to backup, byline administration, relation traversal, plugin management, setup, import, and authentication routes. Use the [backup guide](/guides/backups/) for backups and the [MCP byline tools](/reference/mcp-server/#byline-tools) for supported byline management. OAuth endpoints are protocol endpoints; discover them from the metadata described in the [MCP OAuth section](/reference/mcp-server/#oauth-discovery) instead of treating them as application REST endpoints.
## Authentication and authorization <a id="authentication-and-authorization"></a>
[Section titled “Authentication and authorization”](#authentication-and-authorization)

Most operations accept either an EmDash session cookie or a Bearer token. Send a personal access token or OAuth access token in the `Authorization` header:
```text
Authorization: Bearer $EMDASH_TOKEN
```

Bearer tokens are limited by their scopes and the associated user’s role. Session requests use the user’s role. See [user roles](/guides/authentication/#user-roles) and [token scopes](/reference/mcp-server/#scopes) for the authorization model.
`GET` and `` POST /_emdash/api/comments/{collection}/{contentId} `` are public. The `GET` operation returns approved comments; the `POST` operation submits a comment for moderation. The remaining comment-moderation operations require authentication.
### Cross-site request forgery protection <a id="cross-site-request-forgery-protection"></a>
[Section titled “Cross-site request forgery protection”](#cross-site-request-forgery-protection)

For a state-changing request authenticated by a session cookie, include this header:
```text
X-EmDash-Request: 1
```

Bearer-token requests do not require the header because they do not use ambient browser credentials. Browser requests to a public write operation must either send the header or have an `Origin` that matches the EmDash site’s public or request origin.
## Response envelopes <a id="response-envelopes"></a>
[Section titled “Response envelopes”](#response-envelopes)

A successful JSON response sets `success` to `true` and places the operation-specific result in `data`:
```json
{  "success": true,  "data": {    "items": []  }}
```

An error sets `success` to `false` and includes a stable machine-readable code and a message. Some errors also include structured `details`:
```json
{  "success": false,  "error": {    "code": "NOT_FOUND",    "message": "Content item not found"  }}
```

Use the status codes and error schemas on each OpenAPI operation. Common statuses are `400` for invalid input, `401` for missing or invalid credentials, `403` for insufficient scope or permission, `404` for a missing resource, `409` for a state conflict, `413` for an oversized upload, `422` for a save rejected by a plugin, and `500` for an internal failure.
## Endpoint inventory <a id="endpoint-inventory"></a>
[Section titled “Endpoint inventory”](#endpoint-inventory)

The operation ID is stable within the generated contract and is commonly used as the method name by OpenAPI client generators. The following inventory is checked against the generated OpenAPI document.
### Content <a id="content"></a>
[Section titled “Content”](#content)

```mermaid
block-beta
columns 4
  h_0["<b>Method</b>"]
  h_1["<b>Path</b>"]
  h_2["<b>Operation</b>"]
  h_3["<b>Summary</b>"]
  c_0_0["`GET`"]
  c_0_1["`/_emdash/api/content/(collection)`"]
  c_0_2["`listContent`"]
  c_0_3["List content items"]
  c_1_0["`POST`"]
  c_1_1["`/_emdash/api/content/(collection)`"]
  c_1_2["`createContent`"]
  c_1_3["Create a content item"]
  c_2_0["`GET`"]
  c_2_1["`/_emdash/api/content/(collection)/(id)`"]
  c_2_2["`getContent`"]
  c_2_3["Get a content item"]
  c_3_0["`PUT`"]
  c_3_1["`/_emdash/api/content/(collection)/(id)`"]
  c_3_2["`updateContent`"]
  c_3_3["Update a content item"]
  c_4_0["`DELETE`"]
  c_4_1["`/_emdash/api/content/(collection)/(id)`"]
  c_4_2["`deleteContent`"]
  c_4_3["Delete a content item (soft delete)"]
  c_5_0["`POST`"]
  c_5_1["`/_emdash/api/content/(collection)/(id)/publish`"]
  c_5_2["`publishContent`"]
  c_5_3["Publish a content item"]
  c_6_0["`POST`"]
  c_6_1["`/_emdash/api/content/(collection)/(id)/unpublish`"]
  c_6_2["`unpublishContent`"]
  c_6_3["Unpublish a content item"]
  c_7_0["`POST`"]
  c_7_1["`/_emdash/api/content/(collection)/(id)/schedule`"]
  c_7_2["`scheduleContent`"]
  c_7_3["Schedule content for future publishing"]
  c_8_0["`DELETE`"]
  c_8_1["`/_emdash/api/content/(collection)/(id)/schedule`"]
  c_8_2["`unscheduleContent`"]
  c_8_3["Cancel scheduled publishing"]
  c_9_0["`POST`"]
  c_9_1["`/_emdash/api/content/(collection)/(id)/duplicate`"]
  c_9_2["`duplicateContent`"]
  c_9_3["Duplicate a content item"]
  c_10_0["`POST`"]
  c_10_1["`/_emdash/api/content/(collection)/(id)/restore`"]
  c_10_2["`restoreContent`"]
  c_10_3["Restore a content item from trash"]
  c_11_0["`DELETE`"]
  c_11_1["`/_emdash/api/content/(collection)/(id)/permanent`"]
  c_11_2["`permanentDeleteContent`"]
  c_11_3["Permanently delete a content item"]
  c_12_0["`GET`"]
  c_12_1["`/_emdash/api/content/(collection)/(id)/compare`"]
  c_12_2["`compareContent`"]
  c_12_3["Compare live and draft revisions"]
  c_13_0["`POST`"]
  c_13_1["`/_emdash/api/content/(collection)/(id)/discard-draft`"]
  c_13_2["`discardDraft`"]
  c_13_3["Discard draft changes"]
  c_14_0["`GET`"]
  c_14_1["`/_emdash/api/content/(collection)/(id)/lock`"]
  c_14_2["`getEntryLock`"]
  c_14_3["Read the entry’s edit lock"]
  c_15_0["`POST`"]
  c_15_1["`/_emdash/api/content/(collection)/(id)/lock`"]
  c_15_2["`acquireEntryLock`"]
  c_15_3["Take or refresh the entry’s edit lock"]
  c_16_0["`DELETE`"]
  c_16_1["`/_emdash/api/content/(collection)/(id)/lock`"]
  c_16_2["`releaseEntryLock`"]
  c_16_3["Release the caller’s edit lock"]
  c_17_0["`GET`"]
  c_17_1["`/_emdash/api/content/(collection)/(id)/translations`"]
  c_17_2["`getContentTranslations`"]
  c_17_3["Get translations for a content item"]
  c_18_0["`GET`"]
  c_18_1["`/_emdash/api/content/(collection)/(id)/terms/(taxonomy)`"]
  c_18_2["`getContentTerms`"]
  c_18_3["Get taxonomy terms assigned to a content item"]
  c_19_0["`POST`"]
  c_19_1["`/_emdash/api/content/(collection)/(id)/terms/(taxonomy)`"]
  c_19_2["`setContentTerms`"]
  c_19_3["Set taxonomy terms on a content item"]
  c_20_0["`GET`"]
  c_20_1["`/_emdash/api/content/(collection)/authors`"]
  c_20_2["`listContentAuthors`"]
  c_20_3["List distinct authors of a collection’s content"]
  c_21_0["`GET`"]
  c_21_1["`/_emdash/api/content/(collection)/trash`"]
  c_21_2["`listTrashedContent`"]
  c_21_3["List trashed content items"]
```

| Method | Path | Operation | Summary |
|---|---|---|---|
| `GET` | `/_emdash/api/content/{collection}` | `listContent` | List content items |
| `POST` | `/_emdash/api/content/{collection}` | `createContent` | Create a content item |
| `GET` | `/_emdash/api/content/{collection}/{id}` | `getContent` | Get a content item |
| `PUT` | `/_emdash/api/content/{collection}/{id}` | `updateContent` | Update a content item |
| `DELETE` | `/_emdash/api/content/{collection}/{id}` | `deleteContent` | Delete a content item (soft delete) |
| `POST` | `/_emdash/api/content/{collection}/{id}/publish` | `publishContent` | Publish a content item |
| `POST` | `/_emdash/api/content/{collection}/{id}/unpublish` | `unpublishContent` | Unpublish a content item |
| `POST` | `/_emdash/api/content/{collection}/{id}/schedule` | `scheduleContent` | Schedule content for future publishing |
| `DELETE` | `/_emdash/api/content/{collection}/{id}/schedule` | `unscheduleContent` | Cancel scheduled publishing |
| `POST` | `/_emdash/api/content/{collection}/{id}/duplicate` | `duplicateContent` | Duplicate a content item |
| `POST` | `/_emdash/api/content/{collection}/{id}/restore` | `restoreContent` | Restore a content item from trash |
| `DELETE` | `/_emdash/api/content/{collection}/{id}/permanent` | `permanentDeleteContent` | Permanently delete a content item |
| `GET` | `/_emdash/api/content/{collection}/{id}/compare` | `compareContent` | Compare live and draft revisions |
| `POST` | `/_emdash/api/content/{collection}/{id}/discard-draft` | `discardDraft` | Discard draft changes |
| `GET` | `/_emdash/api/content/{collection}/{id}/lock` | `getEntryLock` | Read the entry’s edit lock |
| `POST` | `/_emdash/api/content/{collection}/{id}/lock` | `acquireEntryLock` | Take or refresh the entry’s edit lock |
| `DELETE` | `/_emdash/api/content/{collection}/{id}/lock` | `releaseEntryLock` | Release the caller’s edit lock |
| `GET` | `/_emdash/api/content/{collection}/{id}/translations` | `getContentTranslations` | Get translations for a content item |
| `GET` | `/_emdash/api/content/{collection}/{id}/terms/{taxonomy}` | `getContentTerms` | Get taxonomy terms assigned to a content item |
| `POST` | `/_emdash/api/content/{collection}/{id}/terms/{taxonomy}` | `setContentTerms` | Set taxonomy terms on a content item |
| `GET` | `/_emdash/api/content/{collection}/authors` | `listContentAuthors` | List distinct authors of a collection’s content |
| `GET` | `/_emdash/api/content/{collection}/trash` | `listTrashedContent` | List trashed content items |


### Media <a id="media"></a>
[Section titled “Media”](#media)

```mermaid
block-beta
columns 4
  h_0["<b>Method</b>"]
  h_1["<b>Path</b>"]
  h_2["<b>Operation</b>"]
  h_3["<b>Summary</b>"]
  c_0_0["`GET`"]
  c_0_1["`/_emdash/api/media`"]
  c_0_2["`listMedia`"]
  c_0_3["List media items"]
  c_1_0["`POST`"]
  c_1_1["`/_emdash/api/media`"]
  c_1_2["`uploadMedia`"]
  c_1_3["Upload a media item"]
  c_2_0["`GET`"]
  c_2_1["`/_emdash/api/media/folders`"]
  c_2_2["`listMediaFolders`"]
  c_2_3["List media folders"]
  c_3_0["`POST`"]
  c_3_1["`/_emdash/api/media/folders`"]
  c_3_2["`createMediaFolder`"]
  c_3_3["Create a media folder"]
  c_4_0["`GET`"]
  c_4_1["`/_emdash/api/media/folders/(id)`"]
  c_4_2["`getMediaFolder`"]
  c_4_3["Get a media folder"]
  c_5_0["`PUT`"]
  c_5_1["`/_emdash/api/media/folders/(id)`"]
  c_5_2["`updateMediaFolder`"]
  c_5_3["Update a media folder"]
  c_6_0["`DELETE`"]
  c_6_1["`/_emdash/api/media/folders/(id)`"]
  c_6_2["`deleteMediaFolder`"]
  c_6_3["Delete a media folder"]
  c_7_0["`GET`"]
  c_7_1["`/_emdash/api/media/(id)`"]
  c_7_2["`getMedia`"]
  c_7_3["Get a media item"]
  c_8_0["`PUT`"]
  c_8_1["`/_emdash/api/media/(id)`"]
  c_8_2["`updateMedia`"]
  c_8_3["Update media metadata"]
  c_9_0["`DELETE`"]
  c_9_1["`/_emdash/api/media/(id)`"]
  c_9_2["`deleteMedia`"]
  c_9_3["Delete a media item"]
  c_10_0["`GET`"]
  c_10_1["`/_emdash/api/media/(id)/usage`"]
  c_10_2["`getMediaUsage`"]
  c_10_3["Get media usage details"]
  c_11_0["`PUT`"]
  c_11_1["`/_emdash/api/media/(id)/replace`"]
  c_11_2["`replaceMediaImage`"]
  c_11_3["Replace a media image"]
  c_12_0["`POST`"]
  c_12_1["`/_emdash/api/admin/media-usage/repair`"]
  c_12_2["`repairMediaUsage`"]
  c_12_3["Repair media usage indexes"]
  c_13_0["`GET`"]
  c_13_1["`/_emdash/api/admin/media-usage/progress`"]
  c_13_2["`getMediaUsageProgress`"]
  c_13_3["Get media usage indexing progress"]
  c_14_0["`POST`"]
  c_14_1["`/_emdash/api/admin/media-usage/progress`"]
  c_14_2["`advanceMediaUsageProgress`"]
  c_14_3["Advance media usage indexing"]
  c_15_0["`GET`"]
  c_15_1["`/_emdash/api/admin/media-usage/work`"]
  c_15_2["`listMediaUsageWork`"]
  c_15_3["List durable media usage work"]
  c_16_0["`GET`"]
  c_16_1["`/_emdash/api/admin/media-usage/activation`"]
  c_16_2["`getMediaUsageActivation`"]
  c_16_3["Get media usage activation status"]
  c_17_0["`POST`"]
  c_17_1["`/_emdash/api/admin/media-usage/activation`"]
  c_17_2["`advanceMediaUsageActivation`"]
  c_17_3["Advance media usage activation"]
  c_18_0["`POST`"]
  c_18_1["`/_emdash/api/admin/media-usage/work/retry`"]
  c_18_2["`retryMediaUsageWork`"]
  c_18_3["Retry one durable media usage job"]
  c_19_0["`GET`"]
  c_19_1["`/_emdash/api/admin/media-usage/collection-deletions`"]
  c_19_2["`listMediaUsageCollectionDeletions`"]
  c_19_3["List durable collection deletions"]
  c_20_0["`POST`"]
  c_20_1["`/_emdash/api/admin/media-usage/collection-deletions/retry`"]
  c_20_2["`retryMediaUsageCollectionDeletion`"]
  c_20_3["Retry one collection deletion"]
  c_21_0["`POST`"]
  c_21_1["`/_emdash/api/media/upload-url`"]
  c_21_2["`getMediaUploadUrl`"]
  c_21_3["Get a media upload target"]
  c_22_0["`POST`"]
  c_22_1["`/_emdash/api/media/(id)/confirm`"]
  c_22_2["`confirmMediaUpload`"]
  c_22_3["Confirm a media upload"]
  c_23_0["`PUT`"]
  c_23_1["`/_emdash/api/media/(id)/upload`"]
  c_23_2["`uploadPendingMedia`"]
  c_23_3["Upload a pending media file through EmDash"]
```

```mermaid
block-beta
columns 4
  h_0["<b>Method</b>"]
  h_1["<b>Path</b>"]
  h_2["<b>Operation</b>"]
  h_3["<b>Summary</b>"]
  c_0_0["`GET`"]
  c_0_1["`/_emdash/api/media`"]
  c_0_2["`listMedia`"]
  c_0_3["List media items"]
  c_1_0["`POST`"]
  c_1_1["`/_emdash/api/media`"]
  c_1_2["`uploadMedia`"]
  c_1_3["Upload a media item"]
  c_2_0["`GET`"]
  c_2_1["`/_emdash/api/media/folders`"]
  c_2_2["`listMediaFolders`"]
  c_2_3["List media folders"]
  c_3_0["`POST`"]
  c_3_1["`/_emdash/api/media/folders`"]
  c_3_2["`createMediaFolder`"]
  c_3_3["Create a media folder"]
  c_4_0["`GET`"]
  c_4_1["`/_emdash/api/media/folders/(id)`"]
  c_4_2["`getMediaFolder`"]
  c_4_3["Get a media folder"]
  c_5_0["`PUT`"]
  c_5_1["`/_emdash/api/media/folders/(id)`"]
  c_5_2["`updateMediaFolder`"]
  c_5_3["Update a media folder"]
  c_6_0["`DELETE`"]
  c_6_1["`/_emdash/api/media/folders/(id)`"]
  c_6_2["`deleteMediaFolder`"]
  c_6_3["Delete a media folder"]
  c_7_0["`GET`"]
  c_7_1["`/_emdash/api/media/(id)`"]
  c_7_2["`getMedia`"]
  c_7_3["Get a media item"]
  c_8_0["`PUT`"]
  c_8_1["`/_emdash/api/media/(id)`"]
  c_8_2["`updateMedia`"]
  c_8_3["Update media metadata"]
  c_9_0["`DELETE`"]
  c_9_1["`/_emdash/api/media/(id)`"]
  c_9_2["`deleteMedia`"]
  c_9_3["Delete a media item"]
  c_10_0["`GET`"]
  c_10_1["`/_emdash/api/media/(id)/usage`"]
  c_10_2["`getMediaUsage`"]
  c_10_3["Get media usage details"]
  c_11_0["`PUT`"]
  c_11_1["`/_emdash/api/media/(id)/replace`"]
  c_11_2["`replaceMediaImage`"]
  c_11_3["Replace a media image"]
  c_12_0["`POST`"]
  c_12_1["`/_emdash/api/admin/media-usage/repair`"]
  c_12_2["`repairMediaUsage`"]
  c_12_3["Repair media usage indexes"]
  c_13_0["`GET`"]
  c_13_1["`/_emdash/api/admin/media-usage/progress`"]
  c_13_2["`getMediaUsageProgress`"]
  c_13_3["Get media usage indexing progress"]
  c_14_0["`POST`"]
  c_14_1["`/_emdash/api/admin/media-usage/progress`"]
  c_14_2["`advanceMediaUsageProgress`"]
  c_14_3["Advance media usage indexing"]
  c_15_0["`GET`"]
  c_15_1["`/_emdash/api/admin/media-usage/work`"]
  c_15_2["`listMediaUsageWork`"]
  c_15_3["List durable media usage work"]
  c_16_0["`GET`"]
  c_16_1["`/_emdash/api/admin/media-usage/activation`"]
  c_16_2["`getMediaUsageActivation`"]
  c_16_3["Get media usage activation status"]
  c_17_0["`POST`"]
  c_17_1["`/_emdash/api/admin/media-usage/activation`"]
  c_17_2["`advanceMediaUsageActivation`"]
  c_17_3["Advance media usage activation"]
  c_18_0["`POST`"]
  c_18_1["`/_emdash/api/admin/media-usage/work/retry`"]
  c_18_2["`retryMediaUsageWork`"]
  c_18_3["Retry one durable media usage job"]
  c_19_0["`GET`"]
  c_19_1["`/_emdash/api/admin/media-usage/collection-deletions`"]
  c_19_2["`listMediaUsageCollectionDeletions`"]
  c_19_3["List durable collection deletions"]
  c_20_0["`POST`"]
  c_20_1["`/_emdash/api/admin/media-usage/collection-deletions/retry`"]
  c_20_2["`retryMediaUsageCollectionDeletion`"]
  c_20_3["Retry one collection deletion"]
  c_21_0["`POST`"]
  c_21_1["`/_emdash/api/media/upload-url`"]
  c_21_2["`getMediaUploadUrl`"]
  c_21_3["Get a media upload target"]
  c_22_0["`POST`"]
  c_22_1["`/_emdash/api/media/(id)/confirm`"]
  c_22_2["`confirmMediaUpload`"]
  c_22_3["Confirm a media upload"]
  c_23_0["`PUT`"]
  c_23_1["`/_emdash/api/media/(id)/upload`"]
  c_23_2["`uploadPendingMedia`"]
  c_23_3["Upload a pending media file through EmDash"]
```

| Method | Path | Operation | Summary |
|---|---|---|---|
| `GET` | `/_emdash/api/media` | `listMedia` | List media items |
| `POST` | `/_emdash/api/media` | `uploadMedia` | Upload a media item |
| `GET` | `/_emdash/api/media/folders` | `listMediaFolders` | List media folders |
| `POST` | `/_emdash/api/media/folders` | `createMediaFolder` | Create a media folder |
| `GET` | `/_emdash/api/media/folders/{id}` | `getMediaFolder` | Get a media folder |
| `PUT` | `/_emdash/api/media/folders/{id}` | `updateMediaFolder` | Update a media folder |
| `DELETE` | `/_emdash/api/media/folders/{id}` | `deleteMediaFolder` | Delete a media folder |
| `GET` | `/_emdash/api/media/{id}` | `getMedia` | Get a media item |
| `PUT` | `/_emdash/api/media/{id}` | `updateMedia` | Update media metadata |
| `DELETE` | `/_emdash/api/media/{id}` | `deleteMedia` | Delete a media item |
| `GET` | `/_emdash/api/media/{id}/usage` | `getMediaUsage` | Get media usage details |
| `PUT` | `/_emdash/api/media/{id}/replace` | `replaceMediaImage` | Replace a media image |
| `POST` | `/_emdash/api/admin/media-usage/repair` | `repairMediaUsage` | Repair media usage indexes |
| `GET` | `/_emdash/api/admin/media-usage/progress` | `getMediaUsageProgress` | Get media usage indexing progress |
| `POST` | `/_emdash/api/admin/media-usage/progress` | `advanceMediaUsageProgress` | Advance media usage indexing |
| `GET` | `/_emdash/api/admin/media-usage/work` | `listMediaUsageWork` | List durable media usage work |
| `GET` | `/_emdash/api/admin/media-usage/activation` | `getMediaUsageActivation` | Get media usage activation status |
| `POST` | `/_emdash/api/admin/media-usage/activation` | `advanceMediaUsageActivation` | Advance media usage activation |
| `POST` | `/_emdash/api/admin/media-usage/work/retry` | `retryMediaUsageWork` | Retry one durable media usage job |
| `GET` | `/_emdash/api/admin/media-usage/collection-deletions` | `listMediaUsageCollectionDeletions` | List durable collection deletions |
| `POST` | `/_emdash/api/admin/media-usage/collection-deletions/retry` | `retryMediaUsageCollectionDeletion` | Retry one collection deletion |
| `POST` | `/_emdash/api/media/upload-url` | `getMediaUploadUrl` | Get a media upload target |
| `POST` | `/_emdash/api/media/{id}/confirm` | `confirmMediaUpload` | Confirm a media upload |
| `PUT` | `/_emdash/api/media/{id}/upload` | `uploadPendingMedia` | Upload a pending media file through EmDash |


### Schema <a id="schema"></a>
[Section titled “Schema”](#schema)

```mermaid
block-beta
columns 4
  h_0["<b>Method</b>"]
  h_1["<b>Path</b>"]
  h_2["<b>Operation</b>"]
  h_3["<b>Summary</b>"]
  c_0_0["`GET`"]
  c_0_1["`/_emdash/api/schema/block-types`"]
  c_0_2["`listBlockTypes`"]
  c_0_3["List block types"]
  c_1_0["`POST`"]
  c_1_1["`/_emdash/api/schema/block-types`"]
  c_1_2["`createBlockType`"]
  c_1_3["Create a block type"]
  c_2_0["`GET`"]
  c_2_1["`/_emdash/api/schema/block-types/(slug)`"]
  c_2_2["`getBlockType`"]
  c_2_3["Get a block type"]
  c_3_0["`PUT`"]
  c_3_1["`/_emdash/api/schema/block-types/(slug)`"]
  c_3_2["`updateBlockType`"]
  c_3_3["Update a block type"]
  c_4_0["`POST`"]
  c_4_1["`/_emdash/api/schema/block-types/(slug)/versions/(version)/activate`"]
  c_4_2["`activateBlockTypeVersion`"]
  c_4_3["Activate a block type version"]
  c_5_0["`GET`"]
  c_5_1["`/_emdash/api/schema/collections`"]
  c_5_2["`listCollections`"]
  c_5_3["List all collections"]
  c_6_0["`POST`"]
  c_6_1["`/_emdash/api/schema/collections`"]
  c_6_2["`createCollection`"]
  c_6_3["Create a collection"]
  c_7_0["`GET`"]
  c_7_1["`/_emdash/api/schema/collections/(slug)`"]
  c_7_2["`getCollection`"]
  c_7_3["Get a collection"]
  c_8_0["`PUT`"]
  c_8_1["`/_emdash/api/schema/collections/(slug)`"]
  c_8_2["`updateCollection`"]
  c_8_3["Update a collection"]
  c_9_0["`DELETE`"]
  c_9_1["`/_emdash/api/schema/collections/(slug)`"]
  c_9_2["`deleteCollection`"]
  c_9_3["Delete a collection"]
  c_10_0["`GET`"]
  c_10_1["`/_emdash/api/schema/collections/(slug)/fields`"]
  c_10_2["`listFields`"]
  c_10_3["List fields for a collection"]
  c_11_0["`POST`"]
  c_11_1["`/_emdash/api/schema/collections/(slug)/fields`"]
  c_11_2["`createField`"]
  c_11_3["Create a field"]
  c_12_0["`GET`"]
  c_12_1["`/_emdash/api/schema/collections/(slug)/fields/(fieldSlug)`"]
  c_12_2["`getField`"]
  c_12_3["Get a field"]
  c_13_0["`PUT`"]
  c_13_1["`/_emdash/api/schema/collections/(slug)/fields/(fieldSlug)`"]
  c_13_2["`updateField`"]
  c_13_3["Update a field"]
  c_14_0["`DELETE`"]
  c_14_1["`/_emdash/api/schema/collections/(slug)/fields/(fieldSlug)`"]
  c_14_2["`deleteField`"]
  c_14_3["Delete a field"]
  c_15_0["`POST`"]
  c_15_1["`/_emdash/api/schema/collections/reorder`"]
  c_15_2["`reorderCollections`"]
  c_15_3["Reorder collections in the admin sidebar"]
  c_16_0["`POST`"]
  c_16_1["`/_emdash/api/schema/collections/(slug)/fields/reorder`"]
  c_16_2["`reorderFields`"]
  c_16_3["Reorder fields in a collection"]
  c_17_0["`GET`"]
  c_17_1["`/_emdash/api/schema/orphans`"]
  c_17_2["`listOrphanedTables`"]
  c_17_3["List orphaned content tables"]
  c_18_0["`POST`"]
  c_18_1["`/_emdash/api/schema/orphans/(slug)`"]
  c_18_2["`registerOrphanedTable`"]
  c_18_3["Register an orphaned table as a collection"]
```

| Method | Path | Operation | Summary |
|---|---|---|---|
| `GET` | `/_emdash/api/schema/block-types` | `listBlockTypes` | List block types |
| `POST` | `/_emdash/api/schema/block-types` | `createBlockType` | Create a block type |
| `GET` | `/_emdash/api/schema/block-types/{slug}` | `getBlockType` | Get a block type |
| `PUT` | `/_emdash/api/schema/block-types/{slug}` | `updateBlockType` | Update a block type |
| `POST` | `/_emdash/api/schema/block-types/{slug}/versions/{version}/activate` | `activateBlockTypeVersion` | Activate a block type version |
| `GET` | `/_emdash/api/schema/collections` | `listCollections` | List all collections |
| `POST` | `/_emdash/api/schema/collections` | `createCollection` | Create a collection |
| `GET` | `/_emdash/api/schema/collections/{slug}` | `getCollection` | Get a collection |
| `PUT` | `/_emdash/api/schema/collections/{slug}` | `updateCollection` | Update a collection |
| `DELETE` | `/_emdash/api/schema/collections/{slug}` | `deleteCollection` | Delete a collection |
| `GET` | `/_emdash/api/schema/collections/{slug}/fields` | `listFields` | List fields for a collection |
| `POST` | `/_emdash/api/schema/collections/{slug}/fields` | `createField` | Create a field |
| `GET` | `/_emdash/api/schema/collections/{slug}/fields/{fieldSlug}` | `getField` | Get a field |
| `PUT` | `/_emdash/api/schema/collections/{slug}/fields/{fieldSlug}` | `updateField` | Update a field |
| `DELETE` | `/_emdash/api/schema/collections/{slug}/fields/{fieldSlug}` | `deleteField` | Delete a field |
| `POST` | `/_emdash/api/schema/collections/reorder` | `reorderCollections` | Reorder collections in the admin sidebar |
| `POST` | `/_emdash/api/schema/collections/{slug}/fields/reorder` | `reorderFields` | Reorder fields in a collection |
| `GET` | `/_emdash/api/schema/orphans` | `listOrphanedTables` | List orphaned content tables |
| `POST` | `/_emdash/api/schema/orphans/{slug}` | `registerOrphanedTable` | Register an orphaned table as a collection |


### Editorial comments <a id="editorial-comments"></a>
[Section titled “Editorial comments”](#editorial-comments)

Private review threads on an entry. Every operation needs the `content:read_drafts` and `editorial:comment` permissions. See [Comment on an entry](/guides/working-with-content/#comment-on-an-entry) for mentions and comment emails.
```mermaid
block-beta
columns 4
  h_0["<b>Method</b>"]
  h_1["<b>Path</b>"]
  h_2["<b>Operation</b>"]
  h_3["<b>Summary</b>"]
  c_0_0["`GET`"]
  c_0_1["`/_emdash/api/content/(collection)/(id)/threads`"]
  c_0_2["`listEditorialThreads`"]
  c_0_3["List the entry’s editorial threads"]
  c_1_0["`POST`"]
  c_1_1["`/_emdash/api/content/(collection)/(id)/threads`"]
  c_1_2["`createEditorialThread`"]
  c_1_3["Start an editorial thread"]
  c_2_0["`PATCH`"]
  c_2_1["`/_emdash/api/content/(collection)/(id)/threads/anchors`"]
  c_2_2["`updateEditorialAnchors`"]
  c_2_3["Store recomputed thread anchors"]
  c_3_0["`GET`"]
  c_3_1["`/_emdash/api/content/(collection)/(id)/threads/mentionable`"]
  c_3_2["`listEditorialMentionable`"]
  c_3_3["Find users to mention"]
  c_4_0["`PATCH`"]
  c_4_1["`/_emdash/api/content/(collection)/(id)/threads/(threadId)`"]
  c_4_2["`updateEditorialThread`"]
  c_4_3["Resolve or reopen a thread"]
  c_5_0["`DELETE`"]
  c_5_1["`/_emdash/api/content/(collection)/(id)/threads/(threadId)`"]
  c_5_2["`deleteEditorialThread`"]
  c_5_3["Delete a thread"]
  c_6_0["`POST`"]
  c_6_1["`/_emdash/api/content/(collection)/(id)/threads/(threadId)/comments`"]
  c_6_2["`createEditorialComment`"]
  c_6_3["Reply to a thread"]
  c_7_0["`PATCH`"]
  c_7_1["`/_emdash/api/content/(collection)/(id)/threads/(threadId)/comments/(commentId)`"]
  c_7_2["`updateEditorialComment`"]
  c_7_3["Edit a comment"]
  c_8_0["`DELETE`"]
  c_8_1["`/_emdash/api/content/(collection)/(id)/threads/(threadId)/comments/(commentId)`"]
  c_8_2["`deleteEditorialComment`"]
  c_8_3["Delete a comment"]
```

| Method | Path | Operation | Summary |
|---|---|---|---|
| `GET` | `/_emdash/api/content/{collection}/{id}/threads` | `listEditorialThreads` | List the entry’s editorial threads |
| `POST` | `/_emdash/api/content/{collection}/{id}/threads` | `createEditorialThread` | Start an editorial thread |
| `PATCH` | `/_emdash/api/content/{collection}/{id}/threads/anchors` | `updateEditorialAnchors` | Store recomputed thread anchors |
| `GET` | `/_emdash/api/content/{collection}/{id}/threads/mentionable` | `listEditorialMentionable` | Find users to mention |
| `PATCH` | `/_emdash/api/content/{collection}/{id}/threads/{threadId}` | `updateEditorialThread` | Resolve or reopen a thread |
| `DELETE` | `/_emdash/api/content/{collection}/{id}/threads/{threadId}` | `deleteEditorialThread` | Delete a thread |
| `POST` | `/_emdash/api/content/{collection}/{id}/threads/{threadId}/comments` | `createEditorialComment` | Reply to a thread |
| `PATCH` | `/_emdash/api/content/{collection}/{id}/threads/{threadId}/comments/{commentId}` | `updateEditorialComment` | Edit a comment |
| `DELETE` | `/_emdash/api/content/{collection}/{id}/threads/{threadId}/comments/{commentId}` | `deleteEditorialComment` | Delete a comment |


### Comments <a id="comments"></a>
[Section titled “Comments”](#comments)

```mermaid
block-beta
columns 4
  h_0["<b>Method</b>"]
  h_1["<b>Path</b>"]
  h_2["<b>Operation</b>"]
  h_3["<b>Summary</b>"]
  c_0_0["`GET`"]
  c_0_1["`/_emdash/api/comments/(collection)/(contentId)`"]
  c_0_2["`listPublicComments`"]
  c_0_3["List approved comments for content"]
  c_1_0["`POST`"]
  c_1_1["`/_emdash/api/comments/(collection)/(contentId)`"]
  c_1_2["`createComment`"]
  c_1_3["Submit a new comment"]
  c_2_0["`GET`"]
  c_2_1["`/_emdash/api/admin/comments`"]
  c_2_2["`listAdminComments`"]
  c_2_3["List comments for moderation"]
  c_3_0["`GET`"]
  c_3_1["`/_emdash/api/admin/comments/counts`"]
  c_3_2["`getCommentCounts`"]
  c_3_3["Get comment status counts"]
  c_4_0["`POST`"]
  c_4_1["`/_emdash/api/admin/comments/bulk`"]
  c_4_2["`bulkCommentAction`"]
  c_4_3["Bulk approve, spam, trash, or delete comments"]
  c_5_0["`GET`"]
  c_5_1["`/_emdash/api/admin/comments/(id)`"]
  c_5_2["`getComment`"]
  c_5_3["Get a single comment"]
  c_6_0["`DELETE`"]
  c_6_1["`/_emdash/api/admin/comments/(id)`"]
  c_6_2["`deleteComment`"]
  c_6_3["Permanently delete a comment"]
  c_7_0["`PUT`"]
  c_7_1["`/_emdash/api/admin/comments/(id)/status`"]
  c_7_2["`updateCommentStatus`"]
  c_7_3["Change comment status"]
```

| Method | Path | Operation | Summary |
|---|---|---|---|
| `GET` | `/_emdash/api/comments/{collection}/{contentId}` | `listPublicComments` | List approved comments for content |
| `POST` | `/_emdash/api/comments/{collection}/{contentId}` | `createComment` | Submit a new comment |
| `GET` | `/_emdash/api/admin/comments` | `listAdminComments` | List comments for moderation |
| `GET` | `/_emdash/api/admin/comments/counts` | `getCommentCounts` | Get comment status counts |
| `POST` | `/_emdash/api/admin/comments/bulk` | `bulkCommentAction` | Bulk approve, spam, trash, or delete comments |
| `GET` | `/_emdash/api/admin/comments/{id}` | `getComment` | Get a single comment |
| `DELETE` | `/_emdash/api/admin/comments/{id}` | `deleteComment` | Permanently delete a comment |
| `PUT` | `/_emdash/api/admin/comments/{id}/status` | `updateCommentStatus` | Change comment status |


### Taxonomies <a id="taxonomies"></a>
[Section titled “Taxonomies”](#taxonomies)

```mermaid
block-beta
columns 4
  h_0["<b>Method</b>"]
  h_1["<b>Path</b>"]
  h_2["<b>Operation</b>"]
  h_3["<b>Summary</b>"]
  c_0_0["`GET`"]
  c_0_1["`/_emdash/api/taxonomies`"]
  c_0_2["`listTaxonomies`"]
  c_0_3["List all taxonomy definitions"]
  c_1_0["`GET`"]
  c_1_1["`/_emdash/api/taxonomies/(name)`"]
  c_1_2["`getTaxonomy`"]
  c_1_3["Get a taxonomy definition"]
  c_2_0["`PUT`"]
  c_2_1["`/_emdash/api/taxonomies/(name)`"]
  c_2_2["`updateTaxonomy`"]
  c_2_3["Update a taxonomy definition"]
  c_3_0["`DELETE`"]
  c_3_1["`/_emdash/api/taxonomies/(name)`"]
  c_3_2["`deleteTaxonomy`"]
  c_3_3["Delete a taxonomy, its terms, and their content assignments"]
  c_4_0["`GET`"]
  c_4_1["`/_emdash/api/taxonomies/(name)/translations`"]
  c_4_2["`listTaxonomyTranslations`"]
  c_4_3["List every locale variant of a taxonomy definition"]
  c_5_0["`POST`"]
  c_5_1["`/_emdash/api/taxonomies/(name)/reorder`"]
  c_5_2["`reorderTerms`"]
  c_5_3["Set the manual order of one sibling group of terms"]
  c_6_0["`GET`"]
  c_6_1["`/_emdash/api/taxonomies/(name)/terms`"]
  c_6_2["`listTerms`"]
  c_6_3["List terms for a taxonomy"]
  c_7_0["`POST`"]
  c_7_1["`/_emdash/api/taxonomies/(name)/terms`"]
  c_7_2["`createTerm`"]
  c_7_3["Create a term"]
  c_8_0["`GET`"]
  c_8_1["`/_emdash/api/taxonomies/(name)/terms/(slug)`"]
  c_8_2["`getTerm`"]
  c_8_3["Get a term by slug"]
  c_9_0["`PUT`"]
  c_9_1["`/_emdash/api/taxonomies/(name)/terms/(slug)`"]
  c_9_2["`updateTerm`"]
  c_9_3["Update a term"]
  c_10_0["`DELETE`"]
  c_10_1["`/_emdash/api/taxonomies/(name)/terms/(slug)`"]
  c_10_2["`deleteTerm`"]
  c_10_3["Delete a term"]
```

| Method | Path | Operation | Summary |
|---|---|---|---|
| `GET` | `/_emdash/api/taxonomies` | `listTaxonomies` | List all taxonomy definitions |
| `GET` | `/_emdash/api/taxonomies/{name}` | `getTaxonomy` | Get a taxonomy definition |
| `PUT` | `/_emdash/api/taxonomies/{name}` | `updateTaxonomy` | Update a taxonomy definition |
| `DELETE` | `/_emdash/api/taxonomies/{name}` | `deleteTaxonomy` | Delete a taxonomy, its terms, and their content assignments |
| `GET` | `/_emdash/api/taxonomies/{name}/translations` | `listTaxonomyTranslations` | List every locale variant of a taxonomy definition |
| `POST` | `/_emdash/api/taxonomies/{name}/reorder` | `reorderTerms` | Set the manual order of one sibling group of terms |
| `GET` | `/_emdash/api/taxonomies/{name}/terms` | `listTerms` | List terms for a taxonomy |
| `POST` | `/_emdash/api/taxonomies/{name}/terms` | `createTerm` | Create a term |
| `GET` | `/_emdash/api/taxonomies/{name}/terms/{slug}` | `getTerm` | Get a term by slug |
| `PUT` | `/_emdash/api/taxonomies/{name}/terms/{slug}` | `updateTerm` | Update a term |
| `DELETE` | `/_emdash/api/taxonomies/{name}/terms/{slug}` | `deleteTerm` | Delete a term |


### Menus <a id="menus"></a>
[Section titled “Menus”](#menus)

```mermaid
block-beta
columns 4
  h_0["<b>Method</b>"]
  h_1["<b>Path</b>"]
  h_2["<b>Operation</b>"]
  h_3["<b>Summary</b>"]
  c_0_0["`GET`"]
  c_0_1["`/_emdash/api/menus`"]
  c_0_2["`listMenus`"]
  c_0_3["List all menus with item counts"]
  c_1_0["`POST`"]
  c_1_1["`/_emdash/api/menus`"]
  c_1_2["`createMenu`"]
  c_1_3["Create a menu"]
  c_2_0["`GET`"]
  c_2_1["`/_emdash/api/menus/(name)`"]
  c_2_2["`getMenu`"]
  c_2_3["Get a menu with its items"]
  c_3_0["`PUT`"]
  c_3_1["`/_emdash/api/menus/(name)`"]
  c_3_2["`updateMenu`"]
  c_3_3["Update a menu"]
  c_4_0["`DELETE`"]
  c_4_1["`/_emdash/api/menus/(name)`"]
  c_4_2["`deleteMenu`"]
  c_4_3["Delete a menu and its items"]
  c_5_0["`POST`"]
  c_5_1["`/_emdash/api/menus/(name)/items`"]
  c_5_2["`createMenuItem`"]
  c_5_3["Add an item to a menu"]
  c_6_0["`PUT`"]
  c_6_1["`/_emdash/api/menus/(name)/items/(id)`"]
  c_6_2["`updateMenuItem`"]
  c_6_3["Update a menu item"]
  c_7_0["`DELETE`"]
  c_7_1["`/_emdash/api/menus/(name)/items/(id)`"]
  c_7_2["`deleteMenuItem`"]
  c_7_3["Delete a menu item and its nested items"]
  c_8_0["`POST`"]
  c_8_1["`/_emdash/api/menus/(name)/reorder`"]
  c_8_2["`reorderMenuItems`"]
  c_8_3["Batch reorder menu items"]
```

| Method | Path | Operation | Summary |
|---|---|---|---|
| `GET` | `/_emdash/api/menus` | `listMenus` | List all menus with item counts |
| `POST` | `/_emdash/api/menus` | `createMenu` | Create a menu |
| `GET` | `/_emdash/api/menus/{name}` | `getMenu` | Get a menu with its items |
| `PUT` | `/_emdash/api/menus/{name}` | `updateMenu` | Update a menu |
| `DELETE` | `/_emdash/api/menus/{name}` | `deleteMenu` | Delete a menu and its items |
| `POST` | `/_emdash/api/menus/{name}/items` | `createMenuItem` | Add an item to a menu |
| `PUT` | `/_emdash/api/menus/{name}/items/{id}` | `updateMenuItem` | Update a menu item |
| `DELETE` | `/_emdash/api/menus/{name}/items/{id}` | `deleteMenuItem` | Delete a menu item and its nested items |
| `POST` | `/_emdash/api/menus/{name}/reorder` | `reorderMenuItems` | Batch reorder menu items |


### Sections <a id="sections"></a>
[Section titled “Sections”](#sections)

```mermaid
block-beta
columns 4
  h_0["<b>Method</b>"]
  h_1["<b>Path</b>"]
  h_2["<b>Operation</b>"]
  h_3["<b>Summary</b>"]
  c_0_0["`GET`"]
  c_0_1["`/_emdash/api/sections`"]
  c_0_2["`listSections`"]
  c_0_3["List sections"]
  c_1_0["`POST`"]
  c_1_1["`/_emdash/api/sections`"]
  c_1_2["`createSection`"]
  c_1_3["Create a section"]
  c_2_0["`GET`"]
  c_2_1["`/_emdash/api/sections/(slug)`"]
  c_2_2["`getSection`"]
  c_2_3["Get a section by slug"]
  c_3_0["`PUT`"]
  c_3_1["`/_emdash/api/sections/(slug)`"]
  c_3_2["`updateSection`"]
  c_3_3["Update a section"]
  c_4_0["`DELETE`"]
  c_4_1["`/_emdash/api/sections/(slug)`"]
  c_4_2["`deleteSection`"]
  c_4_3["Delete a section"]
```

| Method | Path | Operation | Summary |
|---|---|---|---|
| `GET` | `/_emdash/api/sections` | `listSections` | List sections |
| `POST` | `/_emdash/api/sections` | `createSection` | Create a section |
| `GET` | `/_emdash/api/sections/{slug}` | `getSection` | Get a section by slug |
| `PUT` | `/_emdash/api/sections/{slug}` | `updateSection` | Update a section |
| `DELETE` | `/_emdash/api/sections/{slug}` | `deleteSection` | Delete a section |


### Widgets <a id="widgets"></a>
[Section titled “Widgets”](#widgets)

```mermaid
block-beta
columns 4
  h_0["<b>Method</b>"]
  h_1["<b>Path</b>"]
  h_2["<b>Operation</b>"]
  h_3["<b>Summary</b>"]
  c_0_0["`GET`"]
  c_0_1["`/_emdash/api/widget-areas`"]
  c_0_2["`listWidgetAreas`"]
  c_0_3["List all widget areas"]
  c_1_0["`POST`"]
  c_1_1["`/_emdash/api/widget-areas`"]
  c_1_2["`createWidgetArea`"]
  c_1_3["Create a widget area"]
  c_2_0["`GET`"]
  c_2_1["`/_emdash/api/widget-areas/(name)`"]
  c_2_2["`getWidgetArea`"]
  c_2_3["Get a widget area with widgets"]
  c_3_0["`DELETE`"]
  c_3_1["`/_emdash/api/widget-areas/(name)`"]
  c_3_2["`deleteWidgetArea`"]
  c_3_3["Delete a widget area and its widgets"]
  c_4_0["`POST`"]
  c_4_1["`/_emdash/api/widget-areas/(name)/widgets`"]
  c_4_2["`createWidget`"]
  c_4_3["Add a widget to an area"]
  c_5_0["`PUT`"]
  c_5_1["`/_emdash/api/widget-areas/(name)/widgets/(id)`"]
  c_5_2["`updateWidget`"]
  c_5_3["Update a widget"]
  c_6_0["`DELETE`"]
  c_6_1["`/_emdash/api/widget-areas/(name)/widgets/(id)`"]
  c_6_2["`deleteWidget`"]
  c_6_3["Delete a widget"]
  c_7_0["`POST`"]
  c_7_1["`/_emdash/api/widget-areas/(name)/reorder`"]
  c_7_2["`reorderWidgets`"]
  c_7_3["Reorder widgets in an area"]
```

| Method | Path | Operation | Summary |
|---|---|---|---|
| `GET` | `/_emdash/api/widget-areas` | `listWidgetAreas` | List all widget areas |
| `POST` | `/_emdash/api/widget-areas` | `createWidgetArea` | Create a widget area |
| `GET` | `/_emdash/api/widget-areas/{name}` | `getWidgetArea` | Get a widget area with widgets |
| `DELETE` | `/_emdash/api/widget-areas/{name}` | `deleteWidgetArea` | Delete a widget area and its widgets |
| `POST` | `/_emdash/api/widget-areas/{name}/widgets` | `createWidget` | Add a widget to an area |
| `PUT` | `/_emdash/api/widget-areas/{name}/widgets/{id}` | `updateWidget` | Update a widget |
| `DELETE` | `/_emdash/api/widget-areas/{name}/widgets/{id}` | `deleteWidget` | Delete a widget |
| `POST` | `/_emdash/api/widget-areas/{name}/reorder` | `reorderWidgets` | Reorder widgets in an area |


### Settings <a id="settings"></a>
[Section titled “Settings”](#settings)

```mermaid
block-beta
columns 4
  h_0["<b>Method</b>"]
  h_1["<b>Path</b>"]
  h_2["<b>Operation</b>"]
  h_3["<b>Summary</b>"]
  c_0_0["`GET`"]
  c_0_1["`/_emdash/api/settings`"]
  c_0_2["`getSettings`"]
  c_0_3["Get site settings"]
  c_1_0["`PUT`"]
  c_1_1["`/_emdash/api/settings`"]
  c_1_2["`updateSettings`"]
  c_1_3["Update site settings"]
```

| Method | Path | Operation | Summary |
|---|---|---|---|
| `GET` | `/_emdash/api/settings` | `getSettings` | Get site settings |
| `PUT` | `/_emdash/api/settings` | `updateSettings` | Update site settings |


### Search <a id="search"></a>
[Section titled “Search”](#search)

Built-in full-text search is available on SQLite, D1, and libSQL databases when FTS5 is available. On PostgreSQL, including PostgreSQL accessed through Hyperdrive, all five search endpoints below return `503` with error code `SEARCH_UNAVAILABLE`, including enable or disable, rebuild, and stats. Requests must still pass validation and any required authorization checks.
On a SQLite-family database whose build lacks FTS5, search, suggestions, and enabling search return the same error. Rebuilding an already enabled index reports the same error; rebuilding a collection whose search setup never succeeded returns `` 400 SEARCH_NOT_ENABLED ``. See the [Node.js deployment prerequisites](/deployment/nodejs/#prerequisites) for a capability check and recovery steps. A successful response with an empty `items` list means there are no matches or no enabled collections, not that search is unavailable.
```mermaid
block-beta
columns 4
  h_0["<b>Method</b>"]
  h_1["<b>Path</b>"]
  h_2["<b>Operation</b>"]
  h_3["<b>Summary</b>"]
  c_0_0["`GET`"]
  c_0_1["`/_emdash/api/search`"]
  c_0_2["`search`"]
  c_0_3["Full-text search across collections"]
  c_1_0["`GET`"]
  c_1_1["`/_emdash/api/search/suggest`"]
  c_1_2["`searchSuggest`"]
  c_1_3["Autocomplete search suggestions"]
  c_2_0["`POST`"]
  c_2_1["`/_emdash/api/search/rebuild`"]
  c_2_2["`rebuildSearchIndex`"]
  c_2_3["Rebuild the search index for a collection"]
  c_3_0["`POST`"]
  c_3_1["`/_emdash/api/search/enable`"]
  c_3_2["`enableSearch`"]
  c_3_3["Enable or disable search for a collection"]
  c_4_0["`GET`"]
  c_4_1["`/_emdash/api/search/stats`"]
  c_4_2["`getSearchStats`"]
  c_4_3["Get search index statistics"]
```

| Method | Path | Operation | Summary |
|---|---|---|---|
| `GET` | `/_emdash/api/search` | `search` | Full-text search across collections |
| `GET` | `/_emdash/api/search/suggest` | `searchSuggest` | Autocomplete search suggestions |
| `POST` | `/_emdash/api/search/rebuild` | `rebuildSearchIndex` | Rebuild the search index for a collection |
| `POST` | `/_emdash/api/search/enable` | `enableSearch` | Enable or disable search for a collection |
| `GET` | `/_emdash/api/search/stats` | `getSearchStats` | Get search index statistics |


### Redirects <a id="redirects"></a>
[Section titled “Redirects”](#redirects)

```mermaid
block-beta
columns 4
  h_0["<b>Method</b>"]
  h_1["<b>Path</b>"]
  h_2["<b>Operation</b>"]
  h_3["<b>Summary</b>"]
  c_0_0["`GET`"]
  c_0_1["`/_emdash/api/redirects`"]
  c_0_2["`listRedirects`"]
  c_0_3["List redirects"]
  c_1_0["`POST`"]
  c_1_1["`/_emdash/api/redirects`"]
  c_1_2["`createRedirect`"]
  c_1_3["Create a redirect rule"]
  c_2_0["`GET`"]
  c_2_1["`/_emdash/api/redirects/(id)`"]
  c_2_2["`getRedirect`"]
  c_2_3["Get a redirect"]
  c_3_0["`PUT`"]
  c_3_1["`/_emdash/api/redirects/(id)`"]
  c_3_2["`updateRedirect`"]
  c_3_3["Update a redirect"]
  c_4_0["`DELETE`"]
  c_4_1["`/_emdash/api/redirects/(id)`"]
  c_4_2["`deleteRedirect`"]
  c_4_3["Delete a redirect"]
  c_5_0["`GET`"]
  c_5_1["`/_emdash/api/redirects/404s`"]
  c_5_2["`listNotFoundEntries`"]
  c_5_3["List 404 log entries"]
  c_6_0["`POST`"]
  c_6_1["`/_emdash/api/redirects/404s`"]
  c_6_2["`pruneNotFoundLog`"]
  c_6_3["Prune old 404 log entries"]
  c_7_0["`DELETE`"]
  c_7_1["`/_emdash/api/redirects/404s`"]
  c_7_2["`clearNotFoundLog`"]
  c_7_3["Clear all 404 log entries"]
  c_8_0["`GET`"]
  c_8_1["`/_emdash/api/redirects/404s/summary`"]
  c_8_2["`getNotFoundSummary`"]
  c_8_3["Get 404 summary grouped by path"]
```

| Method | Path | Operation | Summary |
|---|---|---|---|
| `GET` | `/_emdash/api/redirects` | `listRedirects` | List redirects |
| `POST` | `/_emdash/api/redirects` | `createRedirect` | Create a redirect rule |
| `GET` | `/_emdash/api/redirects/{id}` | `getRedirect` | Get a redirect |
| `PUT` | `/_emdash/api/redirects/{id}` | `updateRedirect` | Update a redirect |
| `DELETE` | `/_emdash/api/redirects/{id}` | `deleteRedirect` | Delete a redirect |
| `GET` | `/_emdash/api/redirects/404s` | `listNotFoundEntries` | List 404 log entries |
| `POST` | `/_emdash/api/redirects/404s` | `pruneNotFoundLog` | Prune old 404 log entries |
| `DELETE` | `/_emdash/api/redirects/404s` | `clearNotFoundLog` | Clear all 404 log entries |
| `GET` | `/_emdash/api/redirects/404s/summary` | `getNotFoundSummary` | Get 404 summary grouped by path |


### Users <a id="users"></a>
[Section titled “Users”](#users)

```mermaid
block-beta
columns 4
  h_0["<b>Method</b>"]
  h_1["<b>Path</b>"]
  h_2["<b>Operation</b>"]
  h_3["<b>Summary</b>"]
  c_0_0["`GET`"]
  c_0_1["`/_emdash/api/admin/users`"]
  c_0_2["`listUsers`"]
  c_0_3["List users"]
  c_1_0["`GET`"]
  c_1_1["`/_emdash/api/admin/users/(id)`"]
  c_1_2["`getUser`"]
  c_1_3["Get user details"]
  c_2_0["`PUT`"]
  c_2_1["`/_emdash/api/admin/users/(id)`"]
  c_2_2["`updateUser`"]
  c_2_3["Update a user"]
  c_3_0["`POST`"]
  c_3_1["`/_emdash/api/admin/users/(id)/disable`"]
  c_3_2["`disableUser`"]
  c_3_3["Disable a user account"]
  c_4_0["`POST`"]
  c_4_1["`/_emdash/api/admin/users/(id)/enable`"]
  c_4_2["`enableUser`"]
  c_4_3["Enable a user account"]
  c_5_0["`GET`"]
  c_5_1["`/_emdash/api/admin/allowed-domains`"]
  c_5_2["`listAllowedDomains`"]
  c_5_3["List allowed email domains"]
  c_6_0["`POST`"]
  c_6_1["`/_emdash/api/admin/allowed-domains`"]
  c_6_2["`createAllowedDomain`"]
  c_6_3["Add an allowed email domain"]
  c_7_0["`PUT`"]
  c_7_1["`/_emdash/api/admin/allowed-domains/(domain)`"]
  c_7_2["`updateAllowedDomain`"]
  c_7_3["Update an allowed domain"]
  c_8_0["`DELETE`"]
  c_8_1["`/_emdash/api/admin/allowed-domains/(domain)`"]
  c_8_2["`deleteAllowedDomain`"]
  c_8_3["Remove an allowed domain"]
```

| Method | Path | Operation | Summary |
|---|---|---|---|
| `GET` | `/_emdash/api/admin/users` | `listUsers` | List users |
| `GET` | `/_emdash/api/admin/users/{id}` | `getUser` | Get user details |
| `PUT` | `/_emdash/api/admin/users/{id}` | `updateUser` | Update a user |
| `POST` | `/_emdash/api/admin/users/{id}/disable` | `disableUser` | Disable a user account |
| `POST` | `/_emdash/api/admin/users/{id}/enable` | `enableUser` | Enable a user account |
| `GET` | `/_emdash/api/admin/allowed-domains` | `listAllowedDomains` | List allowed email domains |
| `POST` | `/_emdash/api/admin/allowed-domains` | `createAllowedDomain` | Add an allowed email domain |
| `PUT` | `/_emdash/api/admin/allowed-domains/{domain}` | `updateAllowedDomain` | Update an allowed domain |
| `DELETE` | `/_emdash/api/admin/allowed-domains/{domain}` | `deleteAllowedDomain` | Remove an allowed domain |


### Transfer <a id="transfer"></a>
[Section titled “Transfer”](#transfer)

```mermaid
block-beta
columns 4
  h_0["<b>Method</b>"]
  h_1["<b>Path</b>"]
  h_2["<b>Operation</b>"]
  h_3["<b>Summary</b>"]
  c_0_0["`GET`"]
  c_0_1["`/_emdash/api/admin/transfer/capabilities`"]
  c_0_2["`getTransferCapabilities`"]
  c_0_3["Get site transfer capabilities"]
  c_1_0["`GET`"]
  c_1_1["`/_emdash/api/admin/transfer/imports`"]
  c_1_2["`listTransferImports`"]
  c_1_3["List site imports"]
  c_2_0["`POST`"]
  c_2_1["`/_emdash/api/admin/transfer/imports`"]
  c_2_2["`createTransferImport`"]
  c_2_3["Create a site import"]
  c_3_0["`GET`"]
  c_3_1["`/_emdash/api/admin/transfer/imports/(id)`"]
  c_3_2["`getTransferImport`"]
  c_3_3["Get a site import"]
  c_4_0["`GET`"]
  c_4_1["`/_emdash/api/admin/transfer/imports/(id)/missing`"]
  c_4_2["`listTransferImportMissingFiles`"]
  c_4_3["List package files still to upload"]
  c_5_0["`PUT`"]
  c_5_1["`/_emdash/api/admin/transfer/imports/(id)/files/(path)`"]
  c_5_2["`uploadTransferImportFile`"]
  c_5_3["Upload one package file"]
  c_6_0["`POST`"]
  c_6_1["`/_emdash/api/admin/transfer/imports/(id)/analyze`"]
  c_6_2["`analyzeTransferImport`"]
  c_6_3["Advance import analysis"]
  c_7_0["`GET`"]
  c_7_1["`/_emdash/api/admin/transfer/imports/(id)/plan`"]
  c_7_2["`getTransferImportPlan`"]
  c_7_3["Get an import plan"]
  c_8_0["`POST`"]
  c_8_1["`/_emdash/api/admin/transfer/imports/(id)/cancel`"]
  c_8_2["`cancelTransferImport`"]
  c_8_3["Cancel a site import"]
  c_9_0["`POST`"]
  c_9_1["`/_emdash/api/admin/transfer/imports/(id)/abandon`"]
  c_9_2["`abandonTransferImport`"]
  c_9_3["Abandon a failed or cancelled import"]
  c_10_0["`POST`"]
  c_10_1["`/_emdash/api/admin/transfer/imports/(id)/execute`"]
  c_10_2["`executeTransferImport`"]
  c_10_3["Start a planned import"]
  c_11_0["`POST`"]
  c_11_1["`/_emdash/api/admin/transfer/imports/(id)/advance`"]
  c_11_2["`advanceTransferImport`"]
  c_11_3["Advance an executing import"]
  c_12_0["`GET`"]
  c_12_1["`/_emdash/api/admin/transfer/imports/(id)/receipt`"]
  c_12_2["`getTransferImportReceipt`"]
  c_12_3["Get an import receipt"]
  c_13_0["`GET`"]
  c_13_1["`/_emdash/api/admin/transfer/exports`"]
  c_13_2["`listTransferExports`"]
  c_13_3["List site exports"]
  c_14_0["`POST`"]
  c_14_1["`/_emdash/api/admin/transfer/exports`"]
  c_14_2["`createTransferExport`"]
  c_14_3["Start a site export"]
  c_15_0["`GET`"]
  c_15_1["`/_emdash/api/admin/transfer/exports/(id)`"]
  c_15_2["`getTransferExport`"]
  c_15_3["Get a site export"]
  c_16_0["`POST`"]
  c_16_1["`/_emdash/api/admin/transfer/exports/(id)/advance`"]
  c_16_2["`advanceTransferExport`"]
  c_16_3["Advance a site export"]
  c_17_0["`GET`"]
  c_17_1["`/_emdash/api/admin/transfer/exports/(id)/manifest`"]
  c_17_2["`getTransferExportManifest`"]
  c_17_3["Download an export manifest"]
  c_18_0["`GET`"]
  c_18_1["`/_emdash/api/admin/transfer/exports/(id)/files/(path)`"]
  c_18_2["`downloadTransferExportFile`"]
  c_18_3["Download one export file"]
  c_19_0["`GET`"]
  c_19_1["`/_emdash/api/admin/transfer/exports/(id)/archive`"]
  c_19_2["`downloadTransferExportArchive`"]
  c_19_3["Download an export archive"]
  c_20_0["`GET`"]
  c_20_1["`/_emdash/api/admin/transfer/approvals`"]
  c_20_2["`listTransferApprovals`"]
  c_20_3["List transfer approvals"]
  c_21_0["`POST`"]
  c_21_1["`/_emdash/api/admin/transfer/approvals/(id)/approve`"]
  c_21_2["`approveTransferApproval`"]
  c_21_3["Approve a transfer request"]
  c_22_0["`POST`"]
  c_22_1["`/_emdash/api/admin/transfer/approvals/(id)/deny`"]
  c_22_2["`denyTransferApproval`"]
  c_22_3["Deny a transfer request"]
```

| Method | Path | Operation | Summary |
|---|---|---|---|
| `GET` | `/_emdash/api/admin/transfer/capabilities` | `getTransferCapabilities` | Get site transfer capabilities |
| `GET` | `/_emdash/api/admin/transfer/imports` | `listTransferImports` | List site imports |
| `POST` | `/_emdash/api/admin/transfer/imports` | `createTransferImport` | Create a site import |
| `GET` | `/_emdash/api/admin/transfer/imports/{id}` | `getTransferImport` | Get a site import |
| `GET` | `/_emdash/api/admin/transfer/imports/{id}/missing` | `listTransferImportMissingFiles` | List package files still to upload |
| `PUT` | `/_emdash/api/admin/transfer/imports/{id}/files/{path}` | `uploadTransferImportFile` | Upload one package file |
| `POST` | `/_emdash/api/admin/transfer/imports/{id}/analyze` | `analyzeTransferImport` | Advance import analysis |
| `GET` | `/_emdash/api/admin/transfer/imports/{id}/plan` | `getTransferImportPlan` | Get an import plan |
| `POST` | `/_emdash/api/admin/transfer/imports/{id}/cancel` | `cancelTransferImport` | Cancel a site import |
| `POST` | `/_emdash/api/admin/transfer/imports/{id}/abandon` | `abandonTransferImport` | Abandon a failed or cancelled import |
| `POST` | `/_emdash/api/admin/transfer/imports/{id}/execute` | `executeTransferImport` | Start a planned import |
| `POST` | `/_emdash/api/admin/transfer/imports/{id}/advance` | `advanceTransferImport` | Advance an executing import |
| `GET` | `/_emdash/api/admin/transfer/imports/{id}/receipt` | `getTransferImportReceipt` | Get an import receipt |
| `GET` | `/_emdash/api/admin/transfer/exports` | `listTransferExports` | List site exports |
| `POST` | `/_emdash/api/admin/transfer/exports` | `createTransferExport` | Start a site export |
| `GET` | `/_emdash/api/admin/transfer/exports/{id}` | `getTransferExport` | Get a site export |
| `POST` | `/_emdash/api/admin/transfer/exports/{id}/advance` | `advanceTransferExport` | Advance a site export |
| `GET` | `/_emdash/api/admin/transfer/exports/{id}/manifest` | `getTransferExportManifest` | Download an export manifest |
| `GET` | `/_emdash/api/admin/transfer/exports/{id}/files/{path}` | `downloadTransferExportFile` | Download one export file |
| `GET` | `/_emdash/api/admin/transfer/exports/{id}/archive` | `downloadTransferExportArchive` | Download an export archive |
| `GET` | `/_emdash/api/admin/transfer/approvals` | `listTransferApprovals` | List transfer approvals |
| `POST` | `/_emdash/api/admin/transfer/approvals/{id}/approve` | `approveTransferApproval` | Approve a transfer request |
| `POST` | `/_emdash/api/admin/transfer/approvals/{id}/deny` | `denyTransferApproval` | Deny a transfer request |


## Content lifecycle and bylines <a id="content-lifecycle-and-bylines"></a>
[Section titled “Content lifecycle and bylines”](#content-lifecycle-and-bylines)

The [content lifecycle reference](/reference/content-lifecycle/) defines the state, revision,
permission, conflict, and hook behavior shared by REST, MCP, the CLI, and the admin panel.
Content reads return an opaque `_rev` token when one is available. Send `_rev` with `` PUT /content/{collection}/{id} `` to prevent overwriting a change made since the read. A stale token produces a conflict; read the item again before retrying. The CLI makes this check mandatory for `` content update ``, while the REST field remains optional for clients that deliberately choose an unconditional write.
### Read and update an entry <a id="read-and-update-an-entry"></a>
[Section titled “Read and update an entry”](#read-and-update-an-entry)

Read the entry before changing it:
```text
GET /_emdash/api/content/articles/01JARTICLE0000000000000000Authorization: Bearer $EMDASH_TOKEN
```

The response contains its fields, publication state, and revision token:
```json
{  "success": true,  "data": {    "item": {      "id": "01JARTICLE0000000000000000",      "type": "articles",      "slug": "launch-notes",      "status": "published",      "data": { "title": "Launch notes" }    },    "_rev": "opaque-revision-token"  }}
```

Send only the fields that need to change, together with the token from that read:
```text
PUT /_emdash/api/content/articles/01JARTICLE0000000000000000Authorization: Bearer $EMDASH_TOKENContent-Type: application/json
{  "data": { "title": "Updated launch notes" },  "_rev": "opaque-revision-token"}
```

Changing a published entry creates a draft while the previous version stays live. Call the compare operation to review both versions, then publish the draft or discard it. Unpublishing keeps the content and its publication date, cancels any pending schedule, and removes the entry from the live site.
Creation and update bodies accept byline credits, and content responses include the primary byline and ordered credits. The content list can filter by stored byline IDs and optionally include an author’s inferred byline. Creating and managing the byline records themselves is available through the [MCP byline tools](/reference/mcp-server/#byline-tools), not the public REST contract.
The lifecycle operations distinguish a soft delete from permanent deletion. Restore returns trashed content as a draft with no schedule; permanent deletion removes a trashed item and cannot be undone. Publish, unpublish, schedule, unschedule, compare, discard-draft, and duplicate are separate operations so clients can request one state transition at a time.
### Change bylines, references or terms based on a read <a id="change-bylines-references-or-terms-based-on-a-read"></a>
[Section titled “Change bylines, references or terms based on a read”](#change-bylines-references-or-terms-based-on-a-read)

Bylines, reference selections and taxonomy terms are lists that other writers can change while your client edits them, and `_rev` alone can’t keep a list change safe when other saves move the token. To change one of these lists without dropping someone else’s change, send the list you read as `expected`:
```text
PUT /_emdash/api/content/articles/01JARTICLE0000000000000000Authorization: Bearer $EMDASH_TOKENContent-Type: application/json
{  "bylines": [{ "bylineId": "01JBYLINEADA0000000000000" }, { "bylineId": "01JBYLINEGRACE00000000000" }],  "expected": { "bylines": [{ "bylineId": "01JBYLINEADA0000000000000", "roleLabel": null }] }}
```

`expected` takes `bylines`, in order with their role labels, and `references`, keyed by field slug, with every entry the field selects. `` POST /content/{collection}/{id}/terms/{taxonomy} `` takes `expected` as a list of term IDs. When a stored list differs from `expected`, nothing is written and the request fails with `` 409 LIST_CONFLICT ``. Read the entry again, apply your change to the list it holds now, and retry.
In a collection with revisions, a save with `expected` can’t change draft values, such as `data` or `references`, together with live values, such as `bylines`. That request fails with `` 400 VALIDATION_ERROR ``. Send the two changes as separate saves.
On Cloudflare D1, the check and the write run as separate statements. Two changes to the same byline or reference list that reach the server at almost the same moment can both pass the check, and the later write then replaces the earlier one. Where that matters, read the entry after the save to confirm that your change is there. A terms change with `expected` writes only its own change, so both changes stay.
### Entry edit lock <a id="entry-edit-lock"></a>
[Section titled “Entry edit lock”](#entry-edit-lock)

Collections can take a seven-minute edit lock when an editor opens an entry. Use the three operations on `/content/{collection}/{id}/lock` to read, acquire or refresh, and release the lease.
A read or acquire response shows whether locking is enabled, whether the caller holds the lease, and who currently holds it:
```json
{  "success": true,  "data": {    "enabled": true,    "heldByCaller": false,    "holder": {      "userId": "01JUSER000000000000000000",      "userName": "Ada",      "acquiredAt": "2026-05-01T09:12:04.117Z",      "expiresAt": "2026-05-01T09:19:04.117Z"    },    "room": false  }}
```

When a collection has edit locking disabled, `enabled` is `false` and no lease is taken. Acquiring the same lock again and saving the entry both extend a lease held by the caller.
The acquire body can include an opaque `token` that identifies one editing session and `` takeover: true `` when the user chooses to replace another editor’s lease. Pass the same token as a query parameter when releasing the lock. A second tab from the same account then cannot release the first tab’s lease accidentally.
When another user holds the lease, protected content writes return `` 409 ENTRY_LOCKED ``. The error details identify the holder and expiry. To override the lock, send `` "overrideLock": true `` in the JSON body for a write that has a body, or `?overrideLock=true` for a `DELETE` operation that has no body.
While people [co-edit the entry](/guides/working-with-content/#edit-with-other-people), `room` is `true`. The response then reports a holder that stands for the room, with an empty `userId` and a `null` `userName`, and `heldByCaller` is `false`. An acquire request deletes every lock on the entry and grants none. Content writes aren’t refused with `ENTRY_LOCKED`, and their changes appear in the open editors.
## Reference selections <a id="reference-selections"></a>
[Section titled “Reference selections”](#reference-selections)

A [`reference` field](/reference/field-types/#reference) links an entry to entries in another collection through a relation. Its value is not part of `data`, and it is keyed by translation group, so every translation of an entry shares one selection.
Creation and update bodies carry selections under `references`, keyed by field slug, each an array of at most 1000 entry IDs in display order. EmDash writes the selection in the same transaction as the entry. The following update replaces the entry’s author:
```text
PUT /_emdash/api/content/articles/01JARTICLE0000000000000000Authorization: Bearer $EMDASH_TOKENContent-Type: application/json
{  "data": { "title": "Updated launch notes" },  "references": { "author": ["01JAUTHOR00000000000000000"] },  "_rev": "opaque-revision-token"}
```

A field bound to the child end of its relation selects the entries pointing at the one being written, which carry no order of their own. Relation limits are enforced on both ends, so a selection that would give a linked entry more parents than the relation allows is rejected alongside one that links too many entries itself.
On a collection that keeps revisions, a selection changed on a published entry is staged in the draft with the entry’s other pending edits. It becomes live when the entry is published and is discarded with the draft. Publishing re-checks the whole selection against the relation’s limits.
A single-entry read returns `references` keyed by field slug. Each field holds the first page of its linked entries, 50 of them, with a `nextCursor` when the field holds more, and reports each entry’s ID, slug, collection, display title, resolved locale, and translation group. A caller who may read drafts sees a staged selection where the draft carries one. The content list operation does not include references.
Relation definitions and link traversal are admin routes, absent from OpenAPI and outside the public contract. Write and read selections through the content operations above, and render them on a site with [`getEmDashEntry()`](/reference/api/#getemdashentry) and [`getEmDashReferences()`](/reference/api/#getemdashreferences).
## Translations <a id="translations"></a>
[Section titled “Translations”](#translations)

The public REST contract exposes content translations and taxonomy-definition translations. Content creation accepts `translationOf`, and taxonomy creation uses the same field to add a locale variant. The content-term operations return locale-aware assignments.
Content operations accept an ID or a slug in `{id}`. When a slug exists in more than one locale and the request has no `locale` query parameter, `GET` returns the default locale’s entry, falling back to the lowest locale code only when the default locale has none. Operations that change content, such as update, delete, permanent delete, restore, publish, unpublish, schedule, discard-draft, duplicate, lock, and term assignment, return `AMBIGUOUS_LOCALE` (400) instead; pass `?locale=` or use the entry’s ID. Restore and permanent delete look among trashed entries first. Duplicate and term assignment take no locale, so use the entry’s ID when its slug is shared.
`` GET /taxonomies/{name} `` returns the site’s default-locale definition when `locale` is omitted, falling back to the lowest locale code only when the default locale has no definition. An update behaves differently: when `locale` is omitted, it changes the definition with the lowest locale code. Pass `locale` so a translated-taxonomy update reaches the intended definition. If that locale has no definition, the update returns `NOT_FOUND` instead of falling back to another locale. The translations operation returns every definition in the shared group and supplies the IDs accepted by `translationOf`.
`label` and `labelSingular` belong to one locale’s definition. `hierarchical` and `collections` belong to the taxonomy: every locale returns the same values, and an update that sends either changes it for every locale. Creating a definition for a name that already exists in another locale adds it to that taxonomy, whether or not the request sends `translationOf`. The new definition takes the taxonomy’s `hierarchical` and `collections`, and a create that sends different values returns `VALIDATION_ERROR`.
Deleting a taxonomy removes every locale of its definition, all its terms, and all assignments of those terms to content. It does not delete the content entries themselves.
The term-reorder operation changes one sibling group. The `ids` array may contain only part of that group; listed terms exchange their existing positions and omitted terms stay where they are. For example, reordering `` [A, B, C] `` with `` ids: ["C", "A"] `` produces `` [C, B, A] ``. Reordering does not change parent relationships, and one term order applies across every locale in its translation group.
Menu, taxonomy-term, and byline translation routes are not in the public REST contract. Their supported translation listings are available through `menu_translations`, `taxonomy_term_translations`, and `byline_translations` on the [MCP server](/reference/mcp-server/#tool-inventory).
## Media endpoints <a id="media-endpoints"></a>
[Section titled “Media endpoints”](#media-endpoints)

Media operations cover listing, upload, metadata updates, image replacement, folders, usage information, and usage-index maintenance. The [media library guide](/guides/media-library/) explains the user-facing workflow and the meaning of usage coverage.
### List and inspect media <a id="list-and-inspect-media"></a>
[Section titled “List and inspect media”](#list-and-inspect-media)

`` GET /media `` supports cursor or numbered-page pagination, MIME-type and search filters, folders, and optional usage summaries. Omit `folderId` to include every folder, or pass `folderId=unfiled` to return only the Main library. Set `includeUsage=1` on a list or single-item read to include usage information; any other value is invalid.
Pass `q` for a case-insensitive literal substring search across filenames, storage keys, and media IDs. A result can match a key or ID even when its filename does not contain the term. `%`, `_`, and backslash are literal characters, not wildcards. The term is trimmed and must contain between 1 and 200 characters.
For a `q` containing `/`, search removes the query string and fragment, then uses the last path segment. Relative and full media file URLs are accepted. A path ending in `/` leaves no term and applies no search filter; omit `q` when no search is needed. Other filters still apply.
The following request searches for the storage key in a copied media URL. `--data-urlencode` keeps the pasted URL’s query string and fragment inside `q`:
*Terminal window*

```bash
curl --get \  --header "Authorization: Bearer $EMDASH_TOKEN" \  --data-urlencode 'q=https://example.com/_emdash/api/media/file/01M66PYKARAMWV7H63E8S28HYA.01M66PYM1K0Y37FSW9F9XXMP3F.jpg?download=1#preview' \  https://example.com/_emdash/api/media
```

`usage.count` counts distinct active content rows or locales whose current indexed source references the media item, plus each site setting that selects it (`logo`, `favicon`, `seo.defaultOgImage`). Repeated references in one entry count once, and trashed entries do not count. The number is visible only to callers who may read drafts; other authorized media readers receive `` count: null `` because the count could reveal draft content.
`` GET /media/{id}/usage `` returns the referencing content entries in pages. Every page also includes `siteSettings`, the site settings that select the media item, for example `` [{ "setting": "favicon" }] ``. Site settings are read from the stored settings on each request and do not depend on usage indexing.
Every usage result includes a coverage status:
```mermaid
block-beta
columns 2
  h_0["<b>Status</b>"]
  h_1["<b>Meaning</b>"]
  c_0_0["`complete`"]
  c_0_1["Every registered collection has current usage coverage."]
  c_1_0["`never`"]
  c_1_1["No registered collection has completed an initial usage repair."]
  c_2_0["`running`"]
  c_2_1["A repair is in progress."]
  c_3_0["`partial`"]
  c_3_1["Only part of the registered collection set has current coverage."]
  c_4_0["`failed`"]
  c_4_1["Coverage failed across the registered collection set."]
  c_5_0["`stale`"]
  c_5_1["The index is older than the content it describes."]
  c_6_0["`unknown`"]
  c_6_1["The stored state is not recognized by this EmDash version."]
```

| Status | Meaning |
|---|---|
| `complete` | Every registered collection has current usage coverage. |
| `never` | No registered collection has completed an initial usage repair. |
| `running` | A repair is in progress. |
| `partial` | Only part of the registered collection set has current coverage. |
| `failed` | Coverage failed across the registered collection set. |
| `stale` | The index is older than the content it describes. |
| `unknown` | The stored state is not recognized by this EmDash version. |


Only `complete` supports treating a zero count as complete within the indexed field types. Counts are advisory during concurrent writes; they do not lock the media item or guarantee that deletion is safe. Usage indexing covers image and file fields, repeater image fields, Portable Text image, gallery, and video blocks, and media declared by retained block versions in EmDash collections. The site logo, favicon, and default social image settings are also reported. Usage does not include custom Portable Text blocks, application code, rendered HTML, other settings, menus, widgets, plugin data, external sites, or provider-only assets.
### Direct multipart upload <a id="direct-multipart-upload"></a>
[Section titled “Direct multipart upload”](#direct-multipart-upload)

Send a file through EmDash by posting it as the `file` field of a multipart request:
*Terminal window*

```bash
curl --request POST \  --header "Authorization: Bearer $EMDASH_TOKEN" \  --form "file=@./cover.jpg;type=image/jpeg" \  https://example.com/_emdash/api/media
```

`curl` adds the multipart boundary. Do not set the `Content-Type` header manually. The OpenAPI `MediaDirectUploadBody` schema lists the optional metadata fields and the response schemas distinguish a new upload from a deduplicated existing item.
The multipart body can also include `alt` text and a `caption` for the new media item, image `width` and `height`, a `fieldId` whose MIME-type allowlist should be applied, and a downscaled `thumbnail` used to create a low-quality image placeholder. The admin and visual-editing toolbar create a small browser thumbnail for every image. An omitted or empty `alt` or `caption` field is stored as `null`. A new file returns `` 201 Created `` and is ready immediately. Identical bytes return the existing media item with `` 200 OK `` and `` deduplicated: true ``; the `alt` and `caption` sent with the upload are not applied to it.
For an image or file field inside a block, send `fieldId` as `<outerFieldId>:<blockKey>:<fieldSlug>`, where `outerFieldId` is the database ID of the collection’s blocks field. Also send `blockType` (the block type slug) and `blockVersion` (the block’s retained version number). Use a string for `blockVersion` in multipart requests and a number in upload-target JSON requests. EmDash applies the nested field’s `allowedMimeTypes` only when the block type is allowed or retired on the outer field and the version contains that image or file field. Missing or unresolvable context falls back to the default upload allowlist.
For an image sub-field in a repeater, use `<repeaterFieldId>.<subFieldSlug>` as `fieldId`. For a repeater inside a block, use `<outerFieldId>:<blockKey>:<repeaterSlug>.<subFieldSlug>` and include the same `blockType` and `blockVersion` context. These forms apply to both multipart uploads and upload-target requests. The allowlist comes from the stored sub-field definition, not from the request.
### Upload target flow <a id="upload-target-flow"></a>
[Section titled “Upload target flow”](#upload-target-flow)

Use the upload-target flow when the client can upload directly to S3-compatible storage. The media item remains pending and does not appear in the standard library until the confirmation succeeds.
1. Request an upload target

The response supplies `uploadUrl`, `method`, `headers`, `mediaId`, `storageKey`, and an expiry. When `contentHash` matches an existing file with the same MIME type and size, the response instead sets `` existing: true ``; use that media item and do not upload or confirm another copy.

```text
POST /_emdash/api/media/upload-urlAuthorization: Bearer $EMDASH_TOKENContent-Type: application/json
{  "filename": "cover.jpg",  "contentType": "image/jpeg",  "size": 102400}
```
2. Upload the bytes
Use the returned method and headers. Resolve a root-relative URL against the EmDash site and include the Bearer token. Send only the returned upload headers to an absolute URL on another origin.
3. Confirm the upload

Confirmation verifies the stored object and changes the item from `pending` to `ready`. Supplied size and dimensions must match the uploaded file. The file is kept under a different storage key than the upload target’s, so use the `storageKey` and `url` of the item in the confirmation response.
When [`imagePlaceholders`](/reference/configuration/#imageplaceholders) is enabled (the default), the optional `thumbnail` is used for low-quality image placeholder (LQIP) generation. Its `contentType` must be `image/jpeg` or `image/png`, and `data` must contain at most 32,768 base64 characters. A thumbnail with an unsupported content type or over-length data rejects the entire confirmation with `` 400 Bad Request ``, leaving the media item pending. The decoded thumbnail must be no larger than 4,096 pixels; a thumbnail that fits within a 64-pixel bounding box is recommended. If supplied thumbnail bytes are malformed or otherwise unusable, EmDash omits the placeholder and does not decode the full original as a fallback. A supplied thumbnail is used even when the original file exceeds the 8 MiB download cap. The supplied `width` and `height` take precedence; otherwise dimensions come from the original image’s header, not from the thumbnail. If the original exceeds the download cap, send `width` and `height` to record its dimensions. With `` imagePlaceholders: false ``, thumbnail bytes are not read.

```text
POST /_emdash/api/media/01JMEDIA000000000000000000/confirmAuthorization: Bearer $EMDASH_TOKENContent-Type: application/json
{  "size": 102400,  "width": 1920,  "height": 1080,  "thumbnail": {    "contentType": "image/jpeg",    "data": "<base64-encoded-thumbnail>"  }}
```

Local storage and native R2 return a same-origin EmDash upload target. S3-compatible storage may return a signed external URL. Pending items stay out of the standard media list until confirmation succeeds.
### Upload errors <a id="upload-errors"></a>
[Section titled “Upload errors”](#upload-errors)

The following errors require a different recovery action:
```mermaid
block-beta
columns 3
  h_0["<b>Status</b>"]
  h_1["<b>Code</b>"]
  h_2["<b>Action</b>"]
  c_0_0["`400`"]
  c_0_1["`NO_FILE`"]
  c_0_2["Add the `file` field to a multipart request, or send the missing upload body."]
  c_1_0["`400`"]
  c_1_1["`INVALID_TYPE`"]
  c_1_2["Use an allowed MIME type that matches the pending media item."]
  c_2_0["`400`"]
  c_2_1["`VALIDATION_ERROR`"]
  c_2_2["Correct the missing or invalid metadata, including values above the configured size limit."]
  c_3_0["`400`"]
  c_3_1["`FILE_NOT_FOUND`"]
  c_3_2["Upload the object to the returned target before confirming it."]
  c_4_0["`400`"]
  c_4_1["`UPLOAD_SIZE_MISMATCH`"]
  c_4_2["Restart the flow with the correct size; the declared, uploaded, and confirmed sizes must agree."]
  c_5_0["`400` or `409`"]
  c_5_1["`INVALID_STATE`"]
  c_5_2["Read the media item before retrying. It may no longer be pending, or another request may have changed it during confi..."]
  c_6_0["`404`"]
  c_6_1["`NOT_FOUND`"]
  c_6_2["Use an existing pending media ID."]
  c_7_0["`413`"]
  c_7_1["`PAYLOAD_TOO_LARGE`"]
  c_7_2["Reduce the file size or increase `maxUploadSize` before starting another upload."]
```

| Status | Code | Action |
|---|---|---|
| `400` | `NO_FILE` | Add the `file` field to a multipart request, or send the missing upload body. |
| `400` | `INVALID_TYPE` | Use an allowed MIME type that matches the pending media item. |
| `400` | `VALIDATION_ERROR` | Correct the missing or invalid metadata, including values above the configured size limit. |
| `400` | `FILE_NOT_FOUND` | Upload the object to the returned target before confirming it. |
| `400` | `UPLOAD_SIZE_MISMATCH` | Restart the flow with the correct size; the declared, uploaded, and confirmed sizes must agree. |
| `400` or `409` | `INVALID_STATE` | Read the media item before retrying. It may no longer be pending, or another request may have changed it during confirmation. |
| `404` | `NOT_FOUND` | Use an existing pending media ID. |
| `413` | `PAYLOAD_TOO_LARGE` | Reduce the file size or increase [`maxUploadSize`](/reference/configuration/#maxuploadsize) before starting another upload. |


### Media folders <a id="media-folders"></a>
[Section titled “Media folders”](#media-folders)

Folder names are trimmed, limited to 200 characters, and compared after Unicode normalization and lowercasing. Names such as `Photos`, `photos`, and `ＰＨＯＴＯＳ` therefore conflict. Deleting a folder returns its media to the Main library; it does not delete media, change media IDs or URLs, or change usage records.
### Repair media usage <a id="repair-media-usage"></a>
[Section titled “Repair media usage”](#repair-media-usage)

Media usage activation, progress, work queues, deletion cleanup, and repair are operator operations under `/_emdash/api/admin/media-usage/`. Session users need `schema:manage`; Bearer tokens also need the `admin` scope.
If tracking is off, pause direct database writers before activation. EmDash temporarily blocks content and schema writes sent through its APIs while setup runs, but it cannot stop another process that writes directly to the database.
1. Stop direct database writers and wait for their in-progress writes to finish.
2. Read the activation state. `expanded` means tracking is off, `activating` means EmDash is preparing collections, and `active` means new media-reference changes are tracked.
3. Send one activation request with `` { "writersDrained": true } ``.
4. Send progress requests one at a time, waiting for each returned `nextRequestInMs`, until activation is `active`.
5. Resume direct database writes.
6. Continue progress requests until historical indexing is `ready` and `nextRequestInMs` is `null`.

If a write request times out or returns `409` or `500`, read the activation and progress state before retrying. Completed batches remain recorded. When `lastErrorCode` is set, keep direct writers stopped, resolve the reported problem, and send one confirmed retry. Activation cannot be cancelled or reset after it starts, so test this procedure against a staging copy and keep a current database backup.
The work-list operations expose failed or delayed entry indexing without returning content, media references, lease tokens, raw database errors, or an exact backlog count. Retrying one item is idempotent. `` 409 WORK_LEASE_ACTIVE `` means a worker is still processing the item; the response includes `details.leaseExpiresAt`, so wait until that time and read the item again before retrying. `` 409 WORK_CHANGED `` means another request changed the work item; read its current state rather than overwriting the newer work.
The repair operation accepts either `` { "scope": "collection", "collection": "articles" } `` or `` { "scope": "all" } ``. An all-collection repair runs synchronously and sequentially, so it can take a long time on a large site. A `200` response can still report `partial`, `failed`, or `stale`; inspect `data.status`, the per-collection status, and the source counts before treating the repair as complete.
## Site transfer <a id="site-transfer"></a>
[Section titled “Site transfer”](#site-transfer)

The transfer operations under `/_emdash/api/admin/transfer/` export a site as a site package and import one into an empty site. The [site transfer guide](/guides/site-transfer/) describes the export, upload, analysis, execution, and receipt workflow.
Session users need the `transfer:export` or `transfer:import` permission, which only administrators hold. Bearer tokens need `admin` or the `transfer:export`, `transfer:analyze`, or `transfer:execute` scope named by each operation. The approval operations accept signed-in sessions only. They decide requests made by the MCP `site_export_start` and `site_import_start` tools; the REST export and execute operations do not take an approval.
While an import is executing, and after it fails or is cancelled until it is abandoned, most other write operations return `` 503 TRANSFER_IMPORT_IN_PROGRESS ``. The guide lists the [operations that stay available](/guides/site-transfer/#writes-are-blocked-during-an-import).
## Pagination <a id="pagination"></a>
[Section titled “Pagination”](#pagination)

List operations describe their pagination parameters in OpenAPI. Most cursor-paginated operations accept an opaque `cursor` and a `limit` from 1 to 100, defaulting to 50. Return the previous response’s `nextCursor` unchanged; do not inspect or construct it. Some specialized lists use different limits, so generated clients should follow each operation’s schema.
`` GET /media ``, `` GET /content/{collection} ``, and `` GET /content/{collection}/trash `` also accept a 1-based `page` instead of `cursor`. A numbered page has no `nextCursor` and reports how many items match: `totalCount` for media, `total` for content. Sending both `page` and `cursor` returns a `400` validation error.
## Search index recovery <a id="search-index-recovery"></a>
[Section titled “Search index recovery”](#search-index-recovery)

Search and autocomplete check for missing or empty indexes on first use in each runtime. They repair those indexes automatically when live content exists. These checks do not compare full row counts, so a non-empty index that contains only some of a collection’s content requires an explicit rebuild.
To repair a partial index, rebuild the search-enabled collection with `` POST /_emdash/api/search/rebuild ``. This operation requires the Admin-only `search:manage` permission; an Editor session receives `403`. Bearer tokens also need the `admin` scope. For session-cookie authentication, include `` X-EmDash-Request: 1 ``.
The following request rebuilds the `articles` index using an Admin’s Bearer token with the `admin` scope. Replace the site URL and collection slug with your own values:
*Terminal window*

```sh
curl --fail-with-body 'https://example.com/_emdash/api/search/rebuild' \  --header "Authorization: Bearer $EMDASH_TOKEN" \  --header 'X-EmDash-Request: 1' \  --header 'Content-Type: application/json' \  --data '{"collection":"articles"}'
```

A successful response includes `data.collection` and `data.indexed`, the number of indexed rows. After rebuilding, repeat the search that was missing results to verify recovery.
## Search tokenizers <a id="search-tokenizers"></a>
[Section titled “Search tokenizers”](#search-tokenizers)

The search-enable operation stores a tokenizer for each collection. Changing it on an enabled collection rebuilds that collection’s index.
```mermaid
block-beta
columns 2
  h_0["<b>Value</b>"]
  h_1["<b>Use</b>"]
  c_0_0["`` porter unicode61 ``"]
  c_0_1["The default for English content that benefits from Porter stemming."]
  c_1_0["`unicode61`"]
  c_1_1["Languages that use word separators but should not use English stemming."]
  c_2_0["`trigram`"]
  c_2_1["Text without spaces, including Japanese, Chinese, Thai, Khmer, Lao, and Burmese, or collections that need substring m..."]
```

| Value | Use |
|---|---|
| `` porter unicode61 `` | The default for English content that benefits from Porter stemming. |
| `unicode61` | Languages that use word separators but should not use English stemming. |
| `trigram` | Text without spaces, including Japanese, Chinese, Thai, Khmer, Lao, and Burmese, or collections that need substring matching. Queries shorter than three Unicode characters return no matches. |


Disabling search preserves the stored tokenizer for the next enable operation. The rebuild operation uses the collection’s stored tokenizer and field weights.
## Comments and redirects <a id="comments-and-redirects"></a>
[Section titled “Comments and redirects”](#comments-and-redirects)

Public comment submissions enter the moderation queue. Admin comment operations list all statuses, return counts, update one status, perform bulk moderation, and permanently delete a comment. A `429` response means the submission rate limit was reached.
Redirect operations manage redirect rules and the recorded 404 log separately. Pruning removes entries selected by the request body, while `` DELETE /redirects/404s `` clears the entire log. Neither operation deletes redirect rules.