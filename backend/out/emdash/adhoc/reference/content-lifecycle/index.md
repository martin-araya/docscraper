---
title: Content Lifecycle | EmDash
source_url: https://docs.emdashcms.com/reference/content-lifecycle
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:23.127263Z'
content_hash: 4a6abf3ab3fd5b474617b3bc27d76c2e5f4d33746c0a53aaae9a583319dfe455
breadcrumbs: []
parent: null
order: 84
license: null
---

# Content Lifecycle <a id="_top"></a>

EmDash keeps the published version of an entry separate from unpublished changes. The admin panel,
REST API, command-line interface (CLI), and Model Context Protocol (MCP) tools use the same lifecycle
rules.
An entry can be `draft`, `scheduled`, or `published`. A published entry can also have a draft and a
future schedule: visitors continue to receive the live revision until the scheduled draft is
published. Trash is separate from status. A trashed entry keeps its lifecycle metadata but is
excluded from ordinary content reads.
## State transitions <a id="state-transitions"></a>
[Section titled “State transitions”](#state-transitions)

The following table is the canonical contract for content state, revision pointers, and publication
timestamps. “No change” means the operation preserves the stored value.
```mermaid
block-beta
columns 7
  h_0["<b>Action</b>"]
  h_1["<b>Starting state</b>"]
  h_2["<b>Result</b>"]
  h_3["<b>Revision effect</b>"]
  h_4["<b>`publishedAt`</b>"]
  h_5["<b>`scheduledAt`</b>"]
  h_6["<b>Repeated call</b>"]
  c_0_0["Save changes"]
  c_0_1["Any active entry"]
  c_0_2["Status does not change"]
  c_0_3["On a revision-enabled collection, replaces the draft revision while the live revision remains public"]
  c_0_4["No change"]
  c_0_5["No change"]
  c_0_6["A supplied `_rev` refuses a stale save; omitting it makes the REST write unconditional"]
  c_1_0["Publish"]
  c_1_1["Draft, scheduled, or published"]
  c_1_2["Published"]
  c_1_3["Promotes the draft revision to live and clears the draft pointer"]
  c_1_4["Set on first publish; preserved on later publishes unless an authorized caller overrides it"]
  c_1_5["Cleared"]
  c_1_6["Preserves the live content and publication time, but returns a new `_rev`"]
  c_2_0["Publish when due"]
  c_2_1["Scheduled, or published with a scheduled draft"]
  c_2_2["Published"]
  c_2_3["Same as publish"]
  c_2_4["Uses the scheduled time on first publish; preserves the existing value when publishing a new draft over live content"]
  c_2_5["Cleared"]
  c_2_6["A later scheduler pass skips an entry whose schedule was already cleared"]
  c_3_0["Unpublish"]
  c_3_1["Any active entry"]
  c_3_2["Draft"]
  c_3_3["Clears the live pointer; preserves the existing draft or, on a revision-enabled collection, creates one from the live..."]
  c_3_4["Preserved"]
  c_3_5["Cleared"]
  c_3_6["An entry that is already a plain draft does not change"]
  c_4_0["Schedule"]
  c_4_1["Draft, scheduled, or published"]
  c_4_2["A draft becomes scheduled; a published entry stays published"]
  c_4_3["No change"]
  c_4_4["No change"]
  c_4_5["Set to the requested future time"]
  c_4_6["Replaces the existing schedule and returns a new `_rev`"]
  c_5_0["Unschedule"]
  c_5_1["Scheduled, or published with a schedule"]
  c_5_2["A scheduled entry becomes draft; a published entry stays published"]
  c_5_3["No change"]
  c_5_4["No change"]
  c_5_5["Cleared"]
  c_5_6["An entry without a schedule does not change"]
  c_6_0["Discard draft"]
  c_6_1["Any active entry"]
  c_6_2["Status does not change"]
  c_6_3["Clears the draft pointer; the live revision remains unchanged"]
  c_6_4["No change"]
  c_6_5["No change"]
  c_6_6["An entry without a draft does not change"]
  c_7_0["Move to Trash"]
  c_7_1["Any active entry"]
  c_7_2["Trashed and absent from ordinary reads"]
  c_7_3["Preserved"]
  c_7_4["Preserved"]
  c_7_5["Preserved"]
  c_7_6["A request for an entry already in Trash returns not found"]
  c_8_0["Restore from Trash"]
  c_8_1["Trashed"]
  c_8_2["Draft"]
  c_8_3["Clears the live pointer; preserves any draft pointer"]
  c_8_4["Preserved"]
  c_8_5["Cleared"]
  c_8_6["Requires an entry that is still in Trash"]
  c_9_0["Delete permanently"]
  c_9_1["Trashed"]
  c_9_2["Removed"]
  c_9_3["Removes the entry and its revisions"]
  c_9_4["Removed"]
  c_9_5["Removed"]
  c_9_6["Cannot be repeated or undone"]
  c_10_0["Restore a revision"]
  c_10_1["Any active entry"]
  c_10_2["Status does not change"]
  c_10_3["On a revision-enabled collection, replaces the draft with a copy of the selected revision; the live revision remains ..."]
  c_10_4["No change"]
  c_10_5["No change"]
  c_10_6["Creates a new revision and returns a new `_rev`"]
```

| Action | Starting state | Result | Revision effect | `publishedAt` | `scheduledAt` | Repeated call |
|---|---|---|---|---|---|---|
| Save changes | Any active entry | Status does not change | On a revision-enabled collection, replaces the draft revision while the live revision remains public | No change | No change | A supplied `_rev` refuses a stale save; omitting it makes the REST write unconditional |
| Publish | Draft, scheduled, or published | Published | Promotes the draft revision to live and clears the draft pointer | Set on first publish; preserved on later publishes unless an authorized caller overrides it | Cleared | Preserves the live content and publication time, but returns a new `_rev` |
| Publish when due | Scheduled, or published with a scheduled draft | Published | Same as publish | Uses the scheduled time on first publish; preserves the existing value when publishing a new draft over live content | Cleared | A later scheduler pass skips an entry whose schedule was already cleared |
| Unpublish | Any active entry | Draft | Clears the live pointer; preserves the existing draft or, on a revision-enabled collection, creates one from the live revision | Preserved | Cleared | An entry that is already a plain draft does not change |
| Schedule | Draft, scheduled, or published | A draft becomes scheduled; a published entry stays published | No change | No change | Set to the requested future time | Replaces the existing schedule and returns a new `_rev` |
| Unschedule | Scheduled, or published with a schedule | A scheduled entry becomes draft; a published entry stays published | No change | No change | Cleared | An entry without a schedule does not change |
| Discard draft | Any active entry | Status does not change | Clears the draft pointer; the live revision remains unchanged | No change | No change | An entry without a draft does not change |
| Move to Trash | Any active entry | Trashed and absent from ordinary reads | Preserved | Preserved | Preserved | A request for an entry already in Trash returns not found |
| Restore from Trash | Trashed | Draft | Clears the live pointer; preserves any draft pointer | Preserved | Cleared | Requires an entry that is still in Trash |
| Delete permanently | Trashed | Removed | Removes the entry and its revisions | Removed | Removed | Cannot be repeated or undone |
| Restore a revision | Any active entry | Status does not change | On a revision-enabled collection, replaces the draft with a copy of the selected revision; the live revision remains unchanged | No change | No change | Creates a new revision and returns a new `_rev` |


On a collection without revision support, saves and publishes use the content row instead of live
and draft pointers. Restoring a revision writes the selected field values directly to that row.
Restoring a revision on a revision-enabled collection does not publish it. Publish the entry after
reviewing the restored draft.
## Permissions and write protection <a id="permissions-and-write-protection"></a>
[Section titled “Permissions and write protection”](#permissions-and-write-protection)

Permissions depend on ownership. An Author can act on an entry they own; an Editor can perform the
same action on any entry. Permanent deletion requires an Admin.
Setting `publishedAt` during publish requires `content:publish_any`, even when the caller owns the
entry.
The REST API accepts `_rev` as an optional optimistic-concurrency precondition where shown. MCP tools
require it for the same operations so an agent must read the entry before changing it. A stale token
returns `CONFLICT`. Admin, REST, and MCP writes protected by an entry lock return `ENTRY_LOCKED`
unless an authorized request uses the supported lock override.
```mermaid
block-beta
columns 6
  h_0["<b>Action</b>"]
  h_1["<b>Permission</b>"]
  h_2["<b>REST `_rev`</b>"]
  h_3["<b>MCP `_rev`</b>"]
  h_4["<b>Entry lock</b>"]
  h_5["<b>Hooks</b>"]
  c_0_0["Save changes"]
  c_0_1["`content:edit_own` or `content:edit_any`; `content:edit_own_drafts` for the owner’s draft"]
  c_0_2["Optional"]
  c_0_3["Required"]
  c_0_4["Enforced"]
  c_0_5["`content:beforeSave`, `content:afterSave`"]
  c_1_0["Publish"]
  c_1_1["`content:publish_own` or `content:publish_any`"]
  c_1_2["Optional"]
  c_1_3["Required"]
  c_1_4["Enforced"]
  c_1_5["`content:beforePublish`, `content:afterPublish`"]
  c_2_0["Unpublish"]
  c_2_1["`content:publish_own` or `content:publish_any`"]
  c_2_2["Optional"]
  c_2_3["Required"]
  c_2_4["Enforced"]
  c_2_5["`content:beforeUnpublish`, `content:afterUnpublish`"]
  c_3_0["Schedule"]
  c_3_1["`content:publish_own` or `content:publish_any`"]
  c_3_2["Optional"]
  c_3_3["Required"]
  c_3_4["Enforced"]
  c_3_5["`content:beforeSchedule`, `content:afterSchedule`"]
  c_4_0["Unschedule"]
  c_4_1["`content:publish_own` or `content:publish_any`"]
  c_4_2["Not accepted"]
  c_4_3["Not accepted"]
  c_4_4["Enforced"]
  c_4_5["`content:afterUnschedule`"]
  c_5_0["Discard draft"]
  c_5_1["`content:edit_own` or `content:edit_any`"]
  c_5_2["Optional"]
  c_5_3["Required"]
  c_5_4["Enforced"]
  c_5_5["None"]
  c_6_0["Move to Trash"]
  c_6_1["`content:delete_own` or `content:delete_any`"]
  c_6_2["Not accepted"]
  c_6_3["Not accepted"]
  c_6_4["Enforced"]
  c_6_5["`content:beforeDelete`, `content:afterDelete`"]
  c_7_0["Restore from Trash"]
  c_7_1["`content:edit_own` or `content:edit_any`"]
  c_7_2["Not accepted"]
  c_7_3["Not accepted"]
  c_7_4["Not enforced"]
  c_7_5["`content:afterRestore`"]
  c_8_0["Delete permanently"]
  c_8_1["`content:delete_permanent`"]
  c_8_2["Not accepted"]
  c_8_3["Not accepted"]
  c_8_4["Not enforced"]
  c_8_5["`content:afterDelete`"]
  c_9_0["Restore a revision"]
  c_9_1["`content:edit_own` or `content:edit_any`"]
  c_9_2["Not accepted"]
  c_9_3["Not accepted"]
  c_9_4["Enforced"]
  c_9_5["None"]
```

| Action | Permission | REST `_rev` | MCP `_rev` | Entry lock | Hooks |
|---|---|---|---|---|---|
| Save changes | `content:edit_own` or `content:edit_any`; `content:edit_own_drafts` for the owner’s draft | Optional | Required | Enforced | `content:beforeSave`, `content:afterSave` |
| Publish | `content:publish_own` or `content:publish_any` | Optional | Required | Enforced | `content:beforePublish`, `content:afterPublish` |
| Unpublish | `content:publish_own` or `content:publish_any` | Optional | Required | Enforced | `content:beforeUnpublish`, `content:afterUnpublish` |
| Schedule | `content:publish_own` or `content:publish_any` | Optional | Required | Enforced | `content:beforeSchedule`, `content:afterSchedule` |
| Unschedule | `content:publish_own` or `content:publish_any` | Not accepted | Not accepted | Enforced | `content:afterUnschedule` |
| Discard draft | `content:edit_own` or `content:edit_any` | Optional | Required | Enforced | None |
| Move to Trash | `content:delete_own` or `content:delete_any` | Not accepted | Not accepted | Enforced | `content:beforeDelete`, `content:afterDelete` |
| Restore from Trash | `content:edit_own` or `content:edit_any` | Not accepted | Not accepted | Not enforced | `content:afterRestore` |
| Delete permanently | `content:delete_permanent` | Not accepted | Not accepted | Not enforced | `content:afterDelete` |
| Restore a revision | `content:edit_own` or `content:edit_any` | Not accepted | Not accepted | Enforced | None |


The `content:afterDelete` event sets `permanent` to `false` when an entry moves to Trash and `true`
after permanent deletion. Successful after-hooks run after the state change and may run after the
response has been sent. A plugin can reject save, publish, unpublish, schedule, or move-to-Trash from
the corresponding before-hook.
A REST save or an MCP `content_update` that sets `status` to `draft` on a published or scheduled
entry saves its other fields, then unpublishes the entry. It needs the Unpublish permission as well
as the Save changes permission. When a `content:beforeUnpublish` hook rejects it, the entry keeps its
status, live revision, and schedule, and the other fields stay saved. The error’s `details._rev` is
the `_rev` of that save.
When scheduled publication reaches its due time, it uses the publish hooks. If a
`content:beforePublish` hook rejects that scheduled attempt, EmDash clears the schedule and runs
`content:afterUnschedule`. It does the same when the publish itself refuses the entry with
`VALIDATION_ERROR` or `SLUG_CONFLICT`, since the next scheduler pass would refuse it again. In both
cases the dashboard lists the entry with the reason until it is scheduled or published again, or
the notice is dismissed. Other failures leave the schedule in place for the next pass.
## Conflicts and retries <a id="conflicts-and-retries"></a>
[Section titled “Conflicts and retries”](#conflicts-and-retries)

Use the `_rev` returned by each read or write for the next protected operation. EmDash refuses an
outdated token instead of replacing a concurrent change. Read the entry again, review the newer
state, and then decide whether to retry.
An error response does not always prove that no state changed. If a connection ends before the
client receives a response, read the entry before retrying a lifecycle operation. This also prevents
a retry from replacing work completed by another editor.
Revision restore commits the restored content and its audit revision together. If either write
fails, EmDash preserves the content and revision history from before the request.
See the [REST API reference](/reference/rest-api/) for HTTP request and response schemas, the
[MCP server reference](/reference/mcp-server/) for tool inputs, and the [hook
reference](/reference/hooks/) for event payloads.