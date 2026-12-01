---
title: Hook Reference | EmDash
source_url: https://docs.emdashcms.com/reference/hooks
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:20.802065Z'
content_hash: dfc664f6dce55c6e77cfacea76bf819e750dabe1a681f9f12aeee4410b82d93c
breadcrumbs: []
parent: null
order: 86
license: null
---

# Hook Reference <a id="_top"></a>

Hooks allow plugins to intercept and modify EmDash behavior at specific points in the content, media, email, comment, and page lifecycle.
## Hook overview <a id="hook-overview"></a>
[Section titled “Hook overview”](#hook-overview)

The following table lists every hook, what triggers it, what it can modify, and whether it is exclusive:
```mermaid
block-beta
columns 4
  h_0["<b>Hook</b>"]
  h_1["<b>Trigger</b>"]
  h_2["<b>Can Modify</b>"]
  h_3["<b>Exclusive</b>"]
  c_0_0["`content:beforeSave`"]
  c_0_1["Before content is saved"]
  c_0_2["Content data"]
  c_0_3["No"]
  c_1_0["`content:afterSave`"]
  c_1_1["After content is saved"]
  c_1_2["Nothing"]
  c_1_3["No"]
  c_2_0["`content:beforeDelete`"]
  c_2_1["Before content is deleted"]
  c_2_2["Can cancel"]
  c_2_3["No"]
  c_3_0["`content:afterDelete`"]
  c_3_1["After content is deleted"]
  c_3_2["Nothing"]
  c_3_3["No"]
  c_4_0["`content:beforePublish`"]
  c_4_1["Before content is published"]
  c_4_2["Can cancel"]
  c_4_3["No"]
  c_5_0["`content:beforeSchedule`"]
  c_5_1["Before content is scheduled"]
  c_5_2["Can cancel"]
  c_5_3["No"]
  c_6_0["`content:beforeUnpublish`"]
  c_6_1["Before content is unpublished"]
  c_6_2["Can cancel"]
  c_6_3["No"]
  c_7_0["`content:afterPublish`"]
  c_7_1["After content is published"]
  c_7_2["Nothing"]
  c_7_3["No"]
  c_8_0["`content:afterUnpublish`"]
  c_8_1["After content is unpublished"]
  c_8_2["Nothing"]
  c_8_3["No"]
  c_9_0["`content:afterRestore`"]
  c_9_1["After content is restored"]
  c_9_2["Nothing"]
  c_9_3["No"]
  c_10_0["`content:afterSchedule`"]
  c_10_1["After content is scheduled"]
  c_10_2["Nothing"]
  c_10_3["No"]
  c_11_0["`content:afterUnschedule`"]
  c_11_1["After content is unscheduled"]
  c_11_2["Nothing"]
  c_11_3["No"]
  c_12_0["`media:beforeUpload`"]
  c_12_1["Before file is uploaded"]
  c_12_2["File metadata"]
  c_12_3["No"]
  c_13_0["`media:afterUpload`"]
  c_13_1["After file is uploaded"]
  c_13_2["Nothing"]
  c_13_3["No"]
  c_14_0["`cron`"]
  c_14_1["Scheduled task fires"]
  c_14_2["Nothing"]
  c_14_3["No"]
  c_15_0["`email:beforeSend`"]
  c_15_1["Before email delivery"]
  c_15_2["Message, can cancel"]
  c_15_3["No"]
  c_16_0["`email:deliver`"]
  c_16_1["Deliver email via transport"]
  c_16_2["Nothing"]
  c_16_3["Yes"]
  c_17_0["`email:afterSend`"]
  c_17_1["After successful email delivery"]
  c_17_2["Nothing"]
  c_17_3["No"]
  c_18_0["`comment:beforeCreate`"]
  c_18_1["Before comment is stored"]
  c_18_2["Comment, can cancel"]
  c_18_3["No"]
  c_19_0["`comment:moderate`"]
  c_19_1["Decide comment approval status"]
  c_19_2["Status"]
  c_19_3["Yes"]
  c_20_0["`comment:afterCreate`"]
  c_20_1["After comment is stored"]
  c_20_2["Nothing"]
  c_20_3["No"]
  c_21_0["`comment:afterModerate`"]
  c_21_1["After admin changes comment status"]
  c_21_2["Nothing"]
  c_21_3["No"]
  c_22_0["`byline:afterSave`"]
  c_22_1["After a byline is created or updated"]
  c_22_2["Nothing"]
  c_22_3["No"]
  c_23_0["`byline:afterDelete`"]
  c_23_1["After a byline is deleted"]
  c_23_2["Nothing"]
  c_23_3["No"]
  c_24_0["`page:metadata`"]
  c_24_1["Rendering public page head"]
  c_24_2["Contribute tags"]
  c_24_3["No"]
  c_25_0["`page:fragments`"]
  c_25_1["Rendering public page body"]
  c_25_2["Inject scripts"]
  c_25_3["No"]
  c_26_0["`plugin:install`"]
  c_26_1["When plugin is first installed"]
  c_26_2["Nothing"]
  c_26_3["No"]
  c_27_0["`plugin:activate`"]
  c_27_1["When plugin is enabled"]
  c_27_2["Nothing"]
  c_27_3["No"]
  c_28_0["`plugin:deactivate`"]
  c_28_1["When plugin is disabled"]
  c_28_2["Nothing"]
  c_28_3["No"]
  c_29_0["`plugin:uninstall`"]
  c_29_1["When plugin is removed"]
  c_29_2["Nothing"]
  c_29_3["No"]
```

```mermaid
block-beta
columns 4
  h_0["<b>Hook</b>"]
  h_1["<b>Trigger</b>"]
  h_2["<b>Can Modify</b>"]
  h_3["<b>Exclusive</b>"]
  c_0_0["`content:beforeSave`"]
  c_0_1["Before content is saved"]
  c_0_2["Content data"]
  c_0_3["No"]
  c_1_0["`content:afterSave`"]
  c_1_1["After content is saved"]
  c_1_2["Nothing"]
  c_1_3["No"]
  c_2_0["`content:beforeDelete`"]
  c_2_1["Before content is deleted"]
  c_2_2["Can cancel"]
  c_2_3["No"]
  c_3_0["`content:afterDelete`"]
  c_3_1["After content is deleted"]
  c_3_2["Nothing"]
  c_3_3["No"]
  c_4_0["`content:beforePublish`"]
  c_4_1["Before content is published"]
  c_4_2["Can cancel"]
  c_4_3["No"]
  c_5_0["`content:beforeSchedule`"]
  c_5_1["Before content is scheduled"]
  c_5_2["Can cancel"]
  c_5_3["No"]
  c_6_0["`content:beforeUnpublish`"]
  c_6_1["Before content is unpublished"]
  c_6_2["Can cancel"]
  c_6_3["No"]
  c_7_0["`content:afterPublish`"]
  c_7_1["After content is published"]
  c_7_2["Nothing"]
  c_7_3["No"]
  c_8_0["`content:afterUnpublish`"]
  c_8_1["After content is unpublished"]
  c_8_2["Nothing"]
  c_8_3["No"]
  c_9_0["`content:afterRestore`"]
  c_9_1["After content is restored"]
  c_9_2["Nothing"]
  c_9_3["No"]
  c_10_0["`content:afterSchedule`"]
  c_10_1["After content is scheduled"]
  c_10_2["Nothing"]
  c_10_3["No"]
  c_11_0["`content:afterUnschedule`"]
  c_11_1["After content is unscheduled"]
  c_11_2["Nothing"]
  c_11_3["No"]
  c_12_0["`media:beforeUpload`"]
  c_12_1["Before file is uploaded"]
  c_12_2["File metadata"]
  c_12_3["No"]
  c_13_0["`media:afterUpload`"]
  c_13_1["After file is uploaded"]
  c_13_2["Nothing"]
  c_13_3["No"]
  c_14_0["`cron`"]
  c_14_1["Scheduled task fires"]
  c_14_2["Nothing"]
  c_14_3["No"]
  c_15_0["`email:beforeSend`"]
  c_15_1["Before email delivery"]
  c_15_2["Message, can cancel"]
  c_15_3["No"]
  c_16_0["`email:deliver`"]
  c_16_1["Deliver email via transport"]
  c_16_2["Nothing"]
  c_16_3["Yes"]
  c_17_0["`email:afterSend`"]
  c_17_1["After successful email delivery"]
  c_17_2["Nothing"]
  c_17_3["No"]
  c_18_0["`comment:beforeCreate`"]
  c_18_1["Before comment is stored"]
  c_18_2["Comment, can cancel"]
  c_18_3["No"]
  c_19_0["`comment:moderate`"]
  c_19_1["Decide comment approval status"]
  c_19_2["Status"]
  c_19_3["Yes"]
  c_20_0["`comment:afterCreate`"]
  c_20_1["After comment is stored"]
  c_20_2["Nothing"]
  c_20_3["No"]
  c_21_0["`comment:afterModerate`"]
  c_21_1["After admin changes comment status"]
  c_21_2["Nothing"]
  c_21_3["No"]
  c_22_0["`byline:afterSave`"]
  c_22_1["After a byline is created or updated"]
  c_22_2["Nothing"]
  c_22_3["No"]
  c_23_0["`byline:afterDelete`"]
  c_23_1["After a byline is deleted"]
  c_23_2["Nothing"]
  c_23_3["No"]
  c_24_0["`page:metadata`"]
  c_24_1["Rendering public page head"]
  c_24_2["Contribute tags"]
  c_24_3["No"]
  c_25_0["`page:fragments`"]
  c_25_1["Rendering public page body"]
  c_25_2["Inject scripts"]
  c_25_3["No"]
  c_26_0["`plugin:install`"]
  c_26_1["When plugin is first installed"]
  c_26_2["Nothing"]
  c_26_3["No"]
  c_27_0["`plugin:activate`"]
  c_27_1["When plugin is enabled"]
  c_27_2["Nothing"]
  c_27_3["No"]
  c_28_0["`plugin:deactivate`"]
  c_28_1["When plugin is disabled"]
  c_28_2["Nothing"]
  c_28_3["No"]
  c_29_0["`plugin:uninstall`"]
  c_29_1["When plugin is removed"]
  c_29_2["Nothing"]
  c_29_3["No"]
```

| Hook | Trigger | Can Modify | Exclusive |
|---|---|---|---|
| `content:beforeSave` | Before content is saved | Content data | No |
| `content:afterSave` | After content is saved | Nothing | No |
| `content:beforeDelete` | Before content is deleted | Can cancel | No |
| `content:afterDelete` | After content is deleted | Nothing | No |
| `content:beforePublish` | Before content is published | Can cancel | No |
| `content:beforeSchedule` | Before content is scheduled | Can cancel | No |
| `content:beforeUnpublish` | Before content is unpublished | Can cancel | No |
| `content:afterPublish` | After content is published | Nothing | No |
| `content:afterUnpublish` | After content is unpublished | Nothing | No |
| `content:afterRestore` | After content is restored | Nothing | No |
| `content:afterSchedule` | After content is scheduled | Nothing | No |
| `content:afterUnschedule` | After content is unscheduled | Nothing | No |
| `media:beforeUpload` | Before file is uploaded | File metadata | No |
| `media:afterUpload` | After file is uploaded | Nothing | No |
| `cron` | Scheduled task fires | Nothing | No |
| `email:beforeSend` | Before email delivery | Message, can cancel | No |
| `email:deliver` | Deliver email via transport | Nothing | Yes |
| `email:afterSend` | After successful email delivery | Nothing | No |
| `comment:beforeCreate` | Before comment is stored | Comment, can cancel | No |
| `comment:moderate` | Decide comment approval status | Status | Yes |
| `comment:afterCreate` | After comment is stored | Nothing | No |
| `comment:afterModerate` | After admin changes comment status | Nothing | No |
| `byline:afterSave` | After a byline is created or updated | Nothing | No |
| `byline:afterDelete` | After a byline is deleted | Nothing | No |
| `page:metadata` | Rendering public page head | Contribute tags | No |
| `page:fragments` | Rendering public page body | Inject scripts | No |
| `plugin:install` | When plugin is first installed | Nothing | No |
| `plugin:activate` | When plugin is enabled | Nothing | No |
| `plugin:deactivate` | When plugin is disabled | Nothing | No |
| `plugin:uninstall` | When plugin is removed | Nothing | No |


## Content hooks <a id="content-hooks"></a>
[Section titled “Content hooks”](#content-hooks)

### `content:beforeSave` <a id="contentbeforesave"></a>
[Section titled “content:beforeSave”](#contentbeforesave)

**Capability:** `content:write`
Runs before content is saved to the database. Use it to validate, transform, or enrich content. A sandboxed hook rejects a save by returning a version 1 hook result with a `SAVE_REJECTED` error and a plain-text `reason` of 1–500 characters. The API responds with `SAVE_REJECTED`, and the admin identifies the plugin and shows the reason as text. Empty, overlong, malformed, and unknown error results fail the save with a generic `CONTENT_HOOK_ERROR` response.
From the host process, throw `ContentSaveRejectedError` (exported from `emdash`) to reject a save. Any other exception from either execution mode fails the save with a generic response that does not expose the exception message.
The following example trims the title whenever a save includes one:
```ts
import { definePlugin } from "emdash";
export default definePlugin({  id: "my-plugin",  version: "1.0.0",  capabilities: ["content:write"],  hooks: {    "content:beforeSave": async (event, ctx) => {      const { content } = event;
      if (typeof content.title === "string") {        content.title = content.title.trim();      }
      return content;    },  },});
```

#### Event <a id="event"></a>
[Section titled “Event”](#event)

```ts
interface ActorInfo {  readonly id: string;  readonly role: number;}
interface ContentHookEvent {  content: Record<string, unknown>; // Content data  collection: string; // Collection slug  isNew: boolean; // True for creates, false for updates  id?: string; // ID of the existing item on updates; absent on creates  actor?: ActorInfo; // Authenticated user that initiated the save  locale?: string; // Locale of the entry being saved  translationOf?: string; // Source entry ID when a create adds a translation  editedBy?: readonly string[]; // IDs of the users whose edits the save holds, latest first}
```

On an update, `content` holds only the submitted field values. Load the stored item with `` ctx.content.get(event.collection, event.id) `` when the hook needs to compare against it. Authenticated REST, visual editing, and MCP saves include `actor`. Internal writes without an authenticated user omit it.
`editedBy` lists the IDs of the users whose edits the save holds, latest first. A save with an `actor` lists only that user, and a save without one omits `editedBy`. A hook that checks the actor’s role before it accepts content must check the role of every user in `editedBy`, because the saved content can hold edits from each of them. Look up a user’s role with `ctx.users.get()`, which needs the `users:read` capability.
`locale` is the locale the entry is saved in: on a create, the requested locale resolved against the configured locales, or the default locale when the request names none; on an update, the stored entry’s locale. `translationOf` is set only when a create comes from the translation flow, and holds the ID of the entry being translated. Use the two together to tell a new entry from a new translation of an existing one, for example to allow one entry per locale in a collection:
```ts
"content:beforeSave": async (event, ctx) => {  if (event.collection !== "home" || !event.isNew || event.translationOf) return;  const existing = await ctx.content.list("home", {    limit: 1,    where: { locale: event.locale },  });  if (existing.items.length > 0) {    throw new ContentSaveRejectedError("Home already exists in this locale. Add a translation instead.");  }},
```

#### Return value <a id="return-value"></a>
[Section titled “Return value”](#return-value)

- Return modified content object to apply changes. EmDash validates it against the collection’s fields, so use only field slugs as keys. A key the collection has no field for fails the save as an unknown field.
- Return a sandbox hook error envelope to reject the save with a bounded plain-text reason
- Return `void` to pass through unchanged

A sandboxed hook returns this complete envelope to reject a save:
```ts
return {  __emdashSandboxHookResult: true,  version: 1,  error: {    code: "SAVE_REJECTED",    reason: "Add a summary before saving.",  },};
```

The host trims `reason` and accepts between 1 and 500 characters.
### `content:afterSave` <a id="contentaftersave"></a>
[Section titled “content:afterSave”](#contentaftersave)

**Capability:** `content:read`
Runs after content is saved. Use for side effects like notifications, cache invalidation, or external syncing.
```ts
hooks: {  "content:afterSave": async (event, ctx) => {    const { content, collection, isNew } = event;
    if (collection === "posts" && content.status === "published") {      // Notify external service      await ctx.http?.fetch("https://api.example.com/notify", {        method: "POST",        body: JSON.stringify({ postId: content.id }),      });    }  },}
```

#### Event <a id="event-1"></a>
[Section titled “Event”](#event-1)

`content:afterSave` receives `content`, `collection`, `isNew`, the optional authenticated `actor`, and the same `locale`, `translationOf`, and `editedBy` as `content:beforeSave`. `content` is the complete saved entry, with its database ID in `content.id` and collection fields under `content.data`. The separate optional `id` used by `content:beforeSave` updates is absent after the save.
#### Return value <a id="return-value-1"></a>
[Section titled “Return value”](#return-value-1)

No return value expected.
### `content:beforeDelete` <a id="contentbeforedelete"></a>
[Section titled “content:beforeDelete”](#contentbeforedelete)

**Capability:** `content:read`
Runs before content is deleted. Use to validate deletion or prevent it.
```ts
hooks: {  "content:beforeDelete": async (event, ctx) => {    const { id, collection } = event;
    // Prevent deletion of protected content    const item = await ctx.content?.get(collection, id);    if (item?.data.protected) {      return false; // Cancel deletion    }
    // Allow deletion    return true;  },}
```

#### Event <a id="event-2"></a>
[Section titled “Event”](#event-2)

```ts
interface ContentDeleteEvent {  id: string; // Entry ID  collection: string; // Collection slug  permanent?: false; // Present for native plugins; omitted in the sandbox runtime}
```

`content:beforeDelete` only runs when an entry moves to trash. Native plugins receive `` permanent: false ``; the sandbox runtime sends only `id` and `collection`. Do not use this field to branch inside a sandboxed hook. Permanent deletion bypasses `content:beforeDelete`, so the hook cannot prevent an administrator from permanently deleting an entry that is already in the trash.
#### Return value <a id="return-value-2"></a>
[Section titled “Return value”](#return-value-2)

- Return `false` to cancel deletion
- Return `true` or `void` to allow

### `content:afterDelete` <a id="contentafterdelete"></a>
[Section titled “content:afterDelete”](#contentafterdelete)

**Capability:** `content:read`
Runs after content is deleted. Use for cleanup tasks.
```ts
hooks: {  "content:afterDelete": async (event, ctx) => {    const { id, collection, permanent } = event;
    if (permanent) {      await ctx.storage.relatedItems.delete(`${collection}:${id}`);    }  },}
```

The event contains `id`, `collection`, and `permanent`. `permanent` is `false` when the entry moves to trash and `true` when it is permanently deleted. Check it before removing data that a restored trashed entry would still need. This hook has no return value.
### `content:beforePublish` <a id="contentbeforepublish"></a>
[Section titled “content:beforePublish”](#contentbeforepublish)

**Capability:** `hooks.content-policy:register`
Runs before content is published. Return `void` to allow publication or `` { cancel: true, reason } `` to reject it. EmDash accepts 1–500 plain-text characters in `reason` and returns `PUBLISH_REJECTED` for an explicit cancellation.
The event contains the current `content`, `collection`, and `origin`. Authenticated API, MCP, and visual-editor actions also contain `actor` with its matching `source`. The `visual-editor` origin requires the signed, short-lived action token from an authenticated toolbar render. Scheduled entries run this hook again when they become due. A scheduler rejection unschedules the entry and lists the affected entry and reason on the dashboard. A successful schedule, publish, or delete clears the record; an administrator can dismiss a stale record.
### `content:beforeSchedule` <a id="contentbeforeschedule"></a>
[Section titled “content:beforeSchedule”](#contentbeforeschedule)

**Capability:** `hooks.content-policy:register`
Runs before an entry receives a publication time. It uses the same decision envelope and origin fields as `content:beforePublish`, adds `scheduledAt` to the event, and returns `SCHEDULE_REJECTED` for an explicit cancellation.
There is no `content:beforeUnschedule` hook. An administrator can always cancel a future publication.
### `content:beforeUnpublish` <a id="contentbeforeunpublish"></a>
[Section titled “content:beforeUnpublish”](#contentbeforeunpublish)

**Capability:** `hooks.content-policy:register`
Runs before live content is removed. It uses the same decision envelope and origin fields as `content:beforePublish` and returns `UNPUBLISH_REJECTED` for an explicit cancellation.
`hooks.content-policy:register` does not imply `content:read`, `content:write`, or publication actions. Invalid decisions and unexpected abort-policy errors fail closed without exposing exception messages.
### `content:afterPublish` <a id="contentafterpublish"></a>
[Section titled “content:afterPublish”](#contentafterpublish)

Runs after an entry is published successfully, including an entry that EmDash publishes automatically at its scheduled time. Use it for work that depends on the published entry, such as notifying another service or refreshing an external search index.
```ts
hooks: {  "content:afterPublish": async (event, ctx) => {    ctx.log.info(`Published ${event.collection}/${event.content.id}`);  },}
```

The hook requires the `content:read` capability. EmDash runs it after the publish response, so its return value cannot change the entry or undo the publication. An error is logged; with `` errorPolicy: "abort" ``, later publish hooks do not run.
### `content:afterUnpublish` <a id="contentafterunpublish"></a>
[Section titled “content:afterUnpublish”](#contentafterunpublish)

Runs after an entry is unpublished successfully. Use it to remove or update copies of content held by external systems. Unpublishing also cancels any pending schedule, without running `content:afterUnschedule`.
```ts
hooks: {  "content:afterUnpublish": async (event, ctx) => {    ctx.log.info(`Unpublished ${event.collection}/${event.content.id}`);  },}
```

This hook has the same `content:read` capability requirement, deferred execution, event shape, and no-return-value contract as `content:afterPublish`.
### `content:afterRestore` <a id="contentafterrestore"></a>
[Section titled “content:afterRestore”](#contentafterrestore)

Runs after trashed content is restored. Requires `content:read` capability. The restored entry is a draft with no schedule, whatever its status was when it was trashed. Dropping the schedule does not also run `content:afterUnschedule`.
```ts
hooks: {  "content:afterRestore": async (event, ctx) => {    ctx.log.info(`Restored ${event.collection}/${event.content.id}`);  },}
```

### `content:afterSchedule` <a id="contentafterschedule"></a>
[Section titled “content:afterSchedule”](#contentafterschedule)

Runs after content is scheduled for future publishing. Requires `content:read` capability.
```ts
hooks: {  "content:afterSchedule": async (event, ctx) => {    ctx.log.info(`Scheduled ${event.collection}/${event.content.id}`);  },}
```

### `content:afterUnschedule` <a id="contentafterunschedule"></a>
[Section titled “content:afterUnschedule”](#contentafterunschedule)

Runs after scheduled content is unscheduled. Requires `content:read` capability.
```ts
hooks: {  "content:afterUnschedule": async (event, ctx) => {    ctx.log.info(`Unscheduled ${event.collection}/${event.content.id}`);  },}
```

#### Event <a id="event-3"></a>
[Section titled “Event”](#event-3)

```ts
interface ContentStateChangeEvent {  content: Record<string, unknown>;  collection: string;}
```

This event shape is shared by `content:afterPublish`, `content:afterUnpublish`, `content:afterRestore`, `content:afterSchedule`, and `content:afterUnschedule`. `content` is the complete entry after the state change, including its `id`, `slug`, and status; collection fields are under `content.data`.
#### Return value <a id="return-value-3"></a>
[Section titled “Return value”](#return-value-3)

No return value expected.
## Media hooks <a id="media-hooks"></a>
[Section titled “Media hooks”](#media-hooks)

### `media:beforeUpload` <a id="mediabeforeupload"></a>
[Section titled “media:beforeUpload”](#mediabeforeupload)

**Capability:** `media:write`
Runs before a file is uploaded. Use to validate, rename, or reject files.
```ts
hooks: {  "media:beforeUpload": async (event, ctx) => {    const { file } = event;
    // Reject files over 10MB    if (file.size > 10 * 1024 * 1024) {      throw new Error("File too large");    }
    // Rename file    return {      name: `${Date.now()}-${file.name}`,      type: file.type,      size: file.size,    };  },}
```

#### Event <a id="event-4"></a>
[Section titled “Event”](#event-4)

```ts
interface MediaUploadEvent {  file: {    name: string; // Original filename    type: string; // MIME type    size: number; // Size in bytes  };}
```

#### Return value <a id="return-value-4"></a>
[Section titled “Return value”](#return-value-4)

- Return modified file metadata to apply changes
- Return `void` to pass through unchanged
- Throw to reject the upload

### `media:afterUpload` <a id="mediaafterupload"></a>
[Section titled “media:afterUpload”](#mediaafterupload)

**Capability:** `media:read`
Runs after a file is uploaded. Use for processing, thumbnails, or metadata extraction.
```ts
hooks: {  "media:afterUpload": async (event, ctx) => {    const { media } = event;
    if (media.mimeType.startsWith("image/")) {      // Store image metadata      await ctx.kv.set(`media:${media.id}:analyzed`, {        processedAt: new Date().toISOString(),      });    }  },}
```

#### Event <a id="event-5"></a>
[Section titled “Event”](#event-5)

```ts
interface MediaAfterUploadEvent {  media: {    id: string;    filename: string;    mimeType: string;    size: number | null;    url: string;    createdAt: string;  };}
```

#### Return value <a id="return-value-5"></a>
[Section titled “Return value”](#return-value-5)

No return value expected.
## Lifecycle hooks <a id="lifecycle-hooks"></a>
[Section titled “Lifecycle hooks”](#lifecycle-hooks)

Lifecycle hooks require no registration capability.
### `plugin:install` <a id="plugininstall"></a>
[Section titled “plugin:install”](#plugininstall)

Runs during initial plugin setup. A config-declared sandboxed plugin can rerun install if the sandbox becomes unavailable before activation completes. Make setup idempotent so a retry preserves existing values; see the [plugin installation guidance](/plugins/creating-plugins/hooks/#plugininstall).
This example initializes only missing settings:
```ts
hooks: {  "plugin:install": async (event, ctx) => {    if ((await ctx.settings.get<boolean>("enabled")) === null) {      await ctx.settings.set("enabled", true);    }    if ((await ctx.settings.get<number>("threshold")) === null) {      await ctx.settings.set("threshold", 100);    }
    ctx.log.info("Plugin installed successfully");  },}
```

### `plugin:activate` <a id="pluginactivate"></a>
[Section titled “plugin:activate”](#pluginactivate)

Runs when a plugin is enabled (after install or re-enable).
```ts
hooks: {  "plugin:activate": async (event, ctx) => {    ctx.log.info("Plugin activated");  },}
```

### `plugin:deactivate` <a id="plugindeactivate"></a>
[Section titled “plugin:deactivate”](#plugindeactivate)

Runs when a plugin is disabled.
```ts
hooks: {  "plugin:deactivate": async (event, ctx) => {    ctx.log.info("Plugin deactivated");  },}
```

`plugin:install`, `plugin:activate`, and `plugin:deactivate` receive an empty event object. They have no return value.
### `plugin:uninstall` <a id="pluginuninstall"></a>
[Section titled “plugin:uninstall”](#pluginuninstall)

Runs when a plugin is removed. Use for cleanup.
```ts
hooks: {  "plugin:uninstall": async (event, ctx) => {    const { deleteData } = event;
    if (deleteData) {      // Clean up all plugin data      const items = await ctx.settings.list();      for (const { key } of items) {        await ctx.kv.delete(key);      }    }
    ctx.log.info("Plugin uninstalled");  },}
```

#### Event <a id="event-6"></a>
[Section titled “Event”](#event-6)

```ts
interface UninstallEvent {  deleteData: boolean; // User chose to delete data}
```

The uninstall hook has no return value.
## Cron hook <a id="cron-hook"></a>
[Section titled “Cron hook”](#cron-hook)

### `cron` <a id="cron"></a>
[Section titled “cron”](#cron)

**Capability:** None required
Fired when a scheduled task executes. Schedule tasks with `ctx.cron.schedule()`. Cron expressions are evaluated in UTC on every host.
```ts
hooks: {  "cron": async (event, ctx) => {    if (event.name === "daily-sync") {      const data = await ctx.http?.fetch("https://api.example.com/data");      ctx.log.info("Sync complete");    }  },}
```

#### Event <a id="event-7"></a>
[Section titled “Event”](#event-7)

```ts
interface CronEvent {  name: string;  data?: Record<string, unknown>;  scheduledAt: string;}
```

The cron hook has no return value.
## Email hooks <a id="email-hooks"></a>
[Section titled “Email hooks”](#email-hooks)

For messages sent by plugins, email hooks run in order: `email:beforeSend`, then `email:deliver`, then `email:afterSend`. System authentication messages go directly to `email:deliver`; they do not run through `email:beforeSend` or `email:afterSend`.
### `email:beforeSend` <a id="emailbeforesend"></a>
[Section titled “email:beforeSend”](#emailbeforesend)

**Capability:** `hooks.email-events:register`
Middleware hook that runs before delivery. Transform messages or cancel delivery.
```ts
hooks: {  "email:beforeSend": async (event, ctx) => {    // Add footer to all emails    return {      ...event.message,      text: event.message.text + "\n\n—Sent from My Site",    };
    // Or return false to cancel delivery  },}
```

#### Event <a id="event-8"></a>
[Section titled “Event”](#event-8)

```ts
interface EmailBeforeSendEvent {  message: {    to: string;    cc?: string[];    replyTo?: string;    subject: string;    text: string;    html?: string;  };  source: string;}
```

#### Return value <a id="return-value-6"></a>
[Section titled “Return value”](#return-value-6)

- Return modified message to transform
- Return `false` to cancel delivery

### `email:deliver` <a id="emaildeliver"></a>
[Section titled “email:deliver”](#emaildeliver)

**Capability:** `hooks.email-transport:register` | **Exclusive:** Yes
The transport provider. Only one plugin can deliver emails. Responsible for actually sending the message via an email service.
```ts
hooks: {  "email:deliver": {    exclusive: true,    handler: async (event, ctx) => {      await sendViaSES(event.message);    },  },}
```

#### Event and return value <a id="event-and-return-value"></a>
[Section titled “Event and return value”](#event-and-return-value)

```ts
interface EmailDeliverEvent {  message: {    to: string;    cc?: string[];    replyTo?: string;    subject: string;    text: string;    html?: string;  };  source: string;}
```

The hook has no return value. `source` is `"system"` for EmDash authentication messages and the plugin ID for messages sent by a plugin.
Plugins can set `cc` (additional recipients) and `replyTo` on a message. Providers should deliver both when they are present; a provider that drops `cc` silently leaves those recipients without the message.
### `email:afterSend` <a id="emailaftersend"></a>
[Section titled “email:afterSend”](#emailaftersend)

**Capability:** `hooks.email-events:register`
Fire-and-forget hook after successful delivery. Errors are logged but do not propagate.
```ts
hooks: {  "email:afterSend": async (event, ctx) => {    await ctx.kv.set(`email:log:${Date.now()}`, {      to: event.message.to,      subject: event.message.subject,    });  },}
```

#### Event and return value <a id="event-and-return-value-1"></a>
[Section titled “Event and return value”](#event-and-return-value-1)

`email:afterSend` receives the same `message` and `source` fields as `email:deliver`. It has no return value.
## Comment hooks <a id="comment-hooks"></a>
[Section titled “Comment hooks”](#comment-hooks)

Comment hooks run in order: `comment:beforeCreate`, then `comment:moderate`, then `comment:afterCreate`. The `comment:afterModerate` hook runs separately when an administrator or an authorized plugin changes a comment’s status.
After a comment is stored, hooks receive this record shape:
```ts
interface StoredComment {  id: string;  collection: string;  contentId: string;  parentId: string | null;  authorName: string;  authorEmail: string;  authorUserId: string | null;  body: string;  status: string;  moderationMetadata: Record<string, unknown> | null;  createdAt: string;  updatedAt: string;}
```

### `comment:beforeCreate` <a id="commentbeforecreate"></a>
[Section titled “comment:beforeCreate”](#commentbeforecreate)

**Capability:** `users:read`
Middleware hook before a comment is stored. Enrich, validate, or reject comments.
```ts
hooks: {  "comment:beforeCreate": async (event, ctx) => {    // Reject comments with links    if (event.comment.body.includes("http")) {      return false;    }  },}
```

#### Event <a id="event-9"></a>
[Section titled “Event”](#event-9)

```ts
interface CommentBeforeCreateEvent {  comment: {    collection: string;    contentId: string;    parentId: string | null;    authorName: string;    authorEmail: string;    authorUserId: string | null;    body: string;    ipHash: string | null;    userAgent: string | null;  };  metadata: Record<string, unknown>;}
```

`ipHash` is a salted hash of the commenter’s client IP. For a comment submitted through the public comment endpoint without a trusted client IP, it is the string `"unknown"`, which every such visitor shares. It is `null` for comments created with no IP information, such as imported comments. For an IPv6 client it identifies the client’s /64 network rather than the single address. Comments stored before an upgrade to a release with this rule keep per-address hashes for IPv6 clients, so a plugin that matches comments on `ipHash` will not link those comments to the same visitor’s newer ones.
#### Return value <a id="return-value-7"></a>
[Section titled “Return value”](#return-value-7)

- Return modified event to transform. EmDash uses the returned `authorName`, `authorEmail`, `body`, and `metadata`. The other `comment` fields are read-only, and changes to them are ignored
- Return `false` to reject
- Return `void` to pass through

### `comment:moderate` <a id="commentmoderate"></a>
[Section titled “comment:moderate”](#commentmoderate)

**Capability:** `users:read` | **Exclusive:** Yes
Decide whether a comment is approved, pending, or spam. Only one moderation provider is active.
```ts
hooks: {  "comment:moderate": {    exclusive: true,    handler: async (event, ctx) => {      const score = await checkSpam(event.comment);      return {        status: score > 0.8 ? "spam" : score > 0.5 ? "pending" : "approved",        reason: `Spam score: ${score}`,      };    },  },}
```

#### Event <a id="event-10"></a>
[Section titled “Event”](#event-10)

```ts
interface CommentModerateEvent {  comment: { /* same as beforeCreate */ };  metadata: Record<string, unknown>;  collectionSettings: {    commentsEnabled: boolean;    commentsModeration: "all" | "first_time" | "none";    commentsClosedAfterDays: number;    commentsAutoApproveUsers: boolean;  };  priorApprovedCount: number;}
```

`priorApprovedCount` is the number of approved comments on the site whose author email matches `comment.authorEmail` exactly. For a visitor who is not signed in, that address is whatever the visitor typed and is not verified. The built-in moderator approves a comment in `first_time` mode when this count is above zero.
#### Return value <a id="return-value-8"></a>
[Section titled “Return value”](#return-value-8)

```ts
{ status: "approved" | "pending" | "spam"; reason?: string }
```

#### Active moderator <a id="active-moderator"></a>
[Section titled “Active moderator”](#active-moderator)

EmDash includes a built-in moderator that applies the collection’s comment settings. When exactly one plugin provides `comment:moderate`, EmDash selects that plugin instead of the built-in moderator and stores the choice. When several plugins provide it and no choice is stored, EmDash selects none of them and new comments wait for review. A stored choice, including one of the built-in moderator, stays in effect while the selected moderator is enabled.
### `comment:afterCreate` <a id="commentaftercreate"></a>
[Section titled “comment:afterCreate”](#commentaftercreate)

**Capability:** `users:read`
Fire-and-forget hook after a comment is stored. Use for notifications. Sending email also requires the `email:send` capability and a configured `email:deliver` provider; without both, `ctx.email` is undefined.
```ts
hooks: {  "comment:afterCreate": async (event, ctx) => {    const recipient = event.contentAuthor?.email;    if (event.comment.status === "approved" && recipient && ctx.email) {      await ctx.email.send({        to: recipient,        subject: `New comment on "${event.content.title}"`,        text: `${event.comment.authorName} commented: ${event.comment.body}`,      });    }  },}
```

#### Event and return value <a id="event-and-return-value-2"></a>
[Section titled “Event and return value”](#event-and-return-value-2)

```ts
interface CommentAfterCreateEvent {  comment: StoredComment;  metadata: Record<string, unknown>;  content: { id: string; collection: string; slug: string; title?: string };  contentAuthor?: { id: string; name: string | null; email: string };}
```

The hook has no return value.
### `comment:afterModerate` <a id="commentaftermoderate"></a>
[Section titled “comment:afterModerate”](#commentaftermoderate)

**Capability:** `users:read`
Runs after an administrator or a plugin changes a comment’s status. A successful transition runs the hook once. Hook errors are logged and do not undo the status change.
#### Event <a id="event-11"></a>
[Section titled “Event”](#event-11)

```ts
interface CommentAfterModerateEvent {  comment: StoredComment;  previousStatus: string;  newStatus: string;  moderator: { id: string; name: string | null };  origin?:    | { source: "admin"; userId: string }    | { source: "plugin"; pluginId: string };}
```

The hook has no return value.
## Byline hooks <a id="byline-hooks"></a>
[Section titled “Byline hooks”](#byline-hooks)

Byline hooks run after the admin API or an MCP tool changes a byline profile. They do not run for seeds or imports. Use them to keep an external copy of author data, such as a search index, current. Hook errors are logged and do not undo the change.
Relinking a byline to a different user can change the credits inferred for that user’s entries. No per-entry hook runs for that change.
### `byline:afterSave` <a id="bylineaftersave"></a>
[Section titled “byline:afterSave”](#bylineaftersave)

**Capability:** `bylines:read`
Runs after a byline or a byline translation is created or updated.
```ts
hooks: {  "byline:afterSave": async (event, ctx) => {    await ctx.storage.authors.put(event.byline.id, {      name: event.byline.displayName,      slug: event.byline.slug,    });  },}
```

#### Event <a id="event-12"></a>
[Section titled “Event”](#event-12)

```ts
interface BylineAfterSaveEvent {  byline: BylineInfo;  /** `true` when the byline was just created. */  isNew: boolean;}
```

`BylineInfo` has the same public fields that `ctx.bylines.get()` returns. It omits the linked user account, guest flag, and custom field values.
The hook has no return value.
### `byline:afterDelete` <a id="bylineafterdelete"></a>
[Section titled “byline:afterDelete”](#bylineafterdelete)

**Capability:** `bylines:read`
Runs after a byline is deleted. The event carries the byline as it was before deletion.
#### Event <a id="event-13"></a>
[Section titled “Event”](#event-13)

```ts
interface BylineAfterDeleteEvent {  byline: BylineInfo;}
```

The hook has no return value.
## Page hooks <a id="page-hooks"></a>
[Section titled “Page hooks”](#page-hooks)

Page hooks run when rendering public pages. They allow plugins to inject metadata and scripts.
Both page hooks receive the current public page context:
```ts
interface PublicPageContext {  url: string;  path: string;  locale: string | null;  kind: "content" | "custom";  pageType: string;  title: string | null;  pageTitle?: string | null;  description: string | null;  canonical: string | null;  image: string | null;  content?: { collection: string; id: string; slug: string | null };  seo?: {    ogTitle?: string | null;    ogDescription?: string | null;    ogImage?: string | null;    robots?: string | null;  };  articleMeta?: {    publishedTime?: string | null;    modifiedTime?: string | null;    author?: string | null;  };  siteName?: string;  breadcrumbs?: Array<{ name: string; url: string }>;  siteUrl?: string;}
interface PageMetadataEvent { page: PublicPageContext }interface PageFragmentEvent { page: PublicPageContext }
```

### `page:metadata` <a id="pagemetadata"></a>
[Section titled “page:metadata”](#pagemetadata)

**Capability:** None required
Contribute meta tags, Open Graph properties, JSON-LD structured data, or link tags to the page head.
```ts
hooks: {  "page:metadata": async (event, ctx) => {    return [      { kind: "meta", name: "generator", content: "EmDash" },      { kind: "property", property: "og:site_name", content: event.page.siteName ?? "My Site" },      { kind: "jsonld", graph: { "@type": "WebSite", name: event.page.siteName } },    ];  },}
```

#### Contribution types <a id="contribution-types"></a>
[Section titled “Contribution types”](#contribution-types)

```ts
type PageMetadataContribution =  | { kind: "meta"; name: string; content: string; key?: string }  | { kind: "property"; property: string; content: string; key?: string }  | {      kind: "link";      rel: "canonical" | "alternate" | "author" | "license" | "nlweb" | "site.standard.document";      href: string;      hreflang?: string;      key?: string;    }  | {      kind: "jsonld";      id?: string;      graph: Record<string, unknown> | Array<Record<string, unknown>>;    };
```

The `key` field deduplicates contributions — only the last contribution with a given key is used.
Return one contribution, an array of contributions, or `null` when the plugin has nothing to add.
### `page:fragments` <a id="pagefragments"></a>
[Section titled “page:fragments”](#pagefragments)

**Capability:** `hooks.page-fragments:register`
Inject scripts or HTML into pages. Only available to native plugins.
```ts
hooks: {  "page:fragments": async (event, ctx) => {    return [      {        kind: "external-script",        placement: "body:end",        src: "https://analytics.example.com/script.js",        async: true,      },      {        kind: "inline-script",        placement: "head",        code: `window.siteId = "abc123";`,      },    ];  },}
```

#### Contribution types <a id="contribution-types-1"></a>
[Section titled “Contribution types”](#contribution-types-1)

```ts
type PageFragmentContribution =  | {      kind: "external-script";      placement: "head" | "body:start" | "body:end";      src: string;      async?: boolean;      defer?: boolean;      attributes?: Record<string, string>;      key?: string;    }  | {      kind: "inline-script";      placement: "head" | "body:start" | "body:end";      code: string;      attributes?: Record<string, string>;      key?: string;    }  | {      kind: "html";      placement: "head" | "body:start" | "body:end";      html: string;      key?: string;    };
```

Return one fragment contribution, an array of contributions, or `null` when the plugin has nothing to add.
## Hook configuration <a id="hook-configuration"></a>
[Section titled “Hook configuration”](#hook-configuration)

Hooks accept either a handler function or a configuration object:
```ts
hooks: {  // Simple handler  "content:afterSave": async (event, ctx) => { ... },
  // With configuration  "content:beforeSave": {    priority: 50,        // Lower runs first (default: 100)    timeout: 10000,      // Max execution time in ms (default: 5000)    dependencies: [],    // Run after these plugins    errorPolicy: "abort", // "continue" or "abort" (default)    handler: async (event, ctx) => { ... },  },}
```

### Configuration options <a id="configuration-options"></a>
[Section titled “Configuration options”](#configuration-options)

```mermaid
block-beta
columns 4
  h_0["<b>Option</b>"]
  h_1["<b>Type</b>"]
  h_2["<b>Default</b>"]
  h_3["<b>Description</b>"]
  c_0_0["`priority`"]
  c_0_1["`number`"]
  c_0_2["`100`"]
  c_0_3["Execution order (lower = earlier)"]
  c_1_0["`timeout`"]
  c_1_1["`number`"]
  c_1_2["`5000`"]
  c_1_3["Max execution time in milliseconds"]
  c_2_0["`dependencies`"]
  c_2_1["`string()`"]
  c_2_2["`()`"]
  c_2_3["Plugin IDs that must run first"]
  c_3_0["`errorPolicy`"]
  c_3_1["`string`"]
  c_3_2["`'abort'`"]
  c_3_3["`'continue'` to ignore errors"]
  c_4_0["`exclusive`"]
  c_4_1["`boolean`"]
  c_4_2["`false`"]
  c_4_3["Only one plugin can be the active provider (for provider-pattern hooks like `email:deliver`, `comment:moderate`)"]
```

| Option | Type | Default | Description |
|---|---|---|---|
| `priority` | `number` | `100` | Execution order (lower = earlier) |
| `timeout` | `number` | `5000` | Max execution time in milliseconds |
| `dependencies` | `string[]` | `[]` | Plugin IDs that must run first |
| `errorPolicy` | `string` | `"abort"` | `"continue"` to ignore errors |
| `exclusive` | `boolean` | `false` | Only one plugin can be the active provider (for provider-pattern hooks like `email:deliver`, `comment:moderate`) |


## Plugin context <a id="plugin-context"></a>
[Section titled “Plugin context”](#plugin-context)

All hooks receive a context object with access to plugin APIs:
```ts
interface PluginContext {  plugin: { id: string; version: string };  storage: PluginStorage;  kv: KVAccess;  content?: ContentAccess;  media?: MediaAccess;  http?: HttpAccess;  log: LogAccess;  site: { name: string; url: string; locale: string };  url(path: string): string;  users?: UserAccess;  cron?: CronAccess;  email?: EmailAccess;}
```

See [Plugin capabilities](/plugins/creating-plugins/capabilities/) for the capability required by each context API.
`site.url` and `url()` use the same address as links in emails: the configured [`siteUrl`](/reference/configuration/#siteurl), then the **Site URL** from **Settings \> General**, then the address the site was set up on. EmDash reads it when the runtime starts, so a changed **Site URL** reaches plugins after the server restarts or, on Cloudflare Workers, as new isolates start.
## Error handling <a id="error-handling"></a>
[Section titled “Error handling”](#error-handling)

Errors in hooks are logged and handled based on `errorPolicy`:
- `"abort"` (default) — Stop execution, rollback transaction if applicable
- `"continue"` — Log error and continue to next hook

```ts
hooks: {  "content:beforeSave": {    errorPolicy: "continue", // Don't block save if this fails    handler: async (event, ctx) => {      try {        await ctx.http?.fetch("https://api.example.com/validate");      } catch (error) {        ctx.log.warn("Validation service unavailable", error);      }    },  },}
```

## Execution order <a id="execution-order"></a>
[Section titled “Execution order”](#execution-order)

Hooks run in this order:
1. Sorted by `priority` (ascending)
2. Plugins with `dependencies` run after their dependencies
3. Within same priority, order is deterministic but unspecified

```ts
// This runs first (priority 10){ priority: 10, handler: ... }
// This runs second (priority 50){ priority: 50, handler: ... }
// This runs last (default priority 100){ handler: ... }
```