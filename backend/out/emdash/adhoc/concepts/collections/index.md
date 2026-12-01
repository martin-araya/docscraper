---
title: Collections and fields | EmDash
source_url: https://docs.emdashcms.com/concepts/collections
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:23.156995Z'
content_hash: df6ca7e89a6ac316bb131abb94036d5617587781049d6a8d57012643cea69e00
breadcrumbs: []
parent: null
order: 6
license: null
---

# Collections and fields <a id="_top"></a>

A collection defines one kind of content and the form editors use to create it. Its fields define
the values each entry can contain. For example, a Products collection could contain a title, price,
description, product image, and reference to a Brand entry.
Administrators manage collections under **Content Types**. Seed files can define the same collection
settings when a site or environment is set up from configuration.
## Collection identity <a id="collection-identity"></a>
[Section titled “Collection identity”](#collection-identity)

Every collection has a plural label, an optional singular label, and a slug. Labels appear in the
admin panel. The slug identifies the collection in queries, API routes, seed files, and the database.
For example, a collection labelled **Blog Posts** can use **Blog Post** as its singular label and
`posts` as its slug. Astro code then queries it by that slug:
```ts
import { getEmDashCollection } from "emdash";
const { entries: posts } = await getEmDashCollection("posts");
```

Choose the slug before creating the collection. The admin panel does not rename collection slugs or
field slugs later because existing queries and stored columns depend on them. Slugs start with a
lowercase letter, contain only lowercase letters, numbers, and underscores, and have a maximum of 63
characters. EmDash also rejects reserved names used by its own routes and entry data.
## Collection behavior <a id="collection-behavior"></a>
[Section titled “Collection behavior”](#collection-behavior)

Collection settings control how editors and public pages use the entries:
- **Routable** requires a public slug before an entry can be published. A URL pattern can combine
the entry slug or ID with its publication date to produce the public path. Each placeholder
needs its own path segment: `/{year}/{month}/{slug}.html` is valid, but `/{year}{month}/{slug}`
and `/{slug}-{id}` are rejected.
- **Drafts** lets editors save work before publishing it.
- **Revisions** keeps snapshots of content history.
- **Preview** provides signed preview URLs for unpublished content.
- **Scheduling** is enabled by default. Editors can schedule new entries and changes to published
entries. Add `no-scheduling` to `supports` through a seed file, the schema API, or MCP when editors
must not create or change schedules; this flag has no checkbox in the Content Type editor. An
existing schedule can still run or be removed. The legacy `scheduling` value is accepted for
compatibility but has no effect; `no-scheduling` takes precedence when both values are present.
- **Search** enables full-text search for fields marked as searchable.
- **SEO** adds title, description, and image metadata fields and includes the collection in the
sitemap. See [Built-in SEO Features](/guides/seo/).
- **Edit locking** holds an entry while one editor is working and refuses other writers until the
lock is released. It applies when the editor uses
[single-editor mode](/guides/working-with-content/#single-editor-mode).
- **Comments** can be enabled per collection, with moderation and automatic closing settings.
The built-in moderator approves a comment from a signed-in user at once while **Auto-approve
authenticated users** is on, which is the default. With **First-time commenters only**
moderation, any other comment is held for review unless the email address in the comment already
has an approved comment anywhere on the site. EmDash does not verify that address, so a comment
from anyone who types such an address is published without review. When every comment must be
reviewed, choose **All comments require approval** and turn off **Auto-approve authenticated
users**.
- **Icon** names the Phosphor icon shown next to the collection in the sidebar and command
palette, such as `calendar-blank`; a name that does not resolve falls back to the default icon.
- **Hide from navigation** removes the sidebar entry, the command palette link, the dashboard quick
action, and the dashboard **Content** card row while the collection stays reachable by URL, API,
and plugins. Turning off **Quick action on the dashboard** removes only the quick action, for
collections that plugins or imports fill rather than editors.
- **Group** places the collection in a collapsible sidebar folder. Collections with the same group
share one folder, positioned where the first of them would appear. A taxonomy joins the folder when
every collection it is assigned to is shown in that folder.

Enable behavior that the site actually uses. For example, turning on Preview supplies preview URLs,
but the Astro page must still render the entry and its preview state correctly. See [Preview
mode](/guides/preview/) for that complete flow.
## Field types <a id="field-types"></a>
[Section titled “Field types”](#field-types)

Choose a field type for the value editors enter and the way application code receives it. EmDash
supports 17 field types:
```mermaid
block-beta
columns 3
  h_0["<b>Content need</b>"]
  h_1["<b>Field types</b>"]
  h_2["<b>What editors work with</b>"]
  c_0_0["Short or long text"]
  c_0_1["`string`, `text`, `slug`, `url`"]
  c_0_2["Text inputs, text areas, and URL values"]
  c_1_0["Numbers"]
  c_1_1["`number`, `integer`"]
  c_1_2["Decimal or whole-number inputs"]
  c_2_0["State and time"]
  c_2_1["`boolean`, `datetime`"]
  c_2_2["A switch or date-and-time picker"]
  c_3_0["Fixed choices"]
  c_3_1["`select`, `multiSelect`"]
  c_3_2["One or several choices from configured options"]
  c_4_0["Rich or structured data"]
  c_4_1["`portableText`, `json`, `repeater`, `blocks`"]
  c_4_2["Rich text, JSON, repeated groups, or an ordered block composition"]
  c_5_0["Media"]
  c_5_1["`image`, `file`"]
  c_5_2["An item selected from the media library"]
  c_6_0["Relationships"]
  c_6_1["`reference`"]
  c_6_2["An entry selected from another collection"]
```

| Content need | Field types | What editors work with |
|---|---|---|
| Short or long text | `string`, `text`, `slug`, `url` | Text inputs, text areas, and URL values |
| Numbers | `number`, `integer` | Decimal or whole-number inputs |
| State and time | `boolean`, `datetime` | A switch or date-and-time picker |
| Fixed choices | `select`, `multiSelect` | One or several choices from configured options |
| Rich or structured data | `portableText`, `json`, `repeater`, `blocks` | Rich text, JSON, repeated groups, or an ordered block composition |
| Media | `image`, `file` | An item selected from the media library |
| Relationships | `reference` | An entry selected from another collection |


The type is more than an editor control. It also determines how EmDash stores and validates the
value and how generated TypeScript declarations describe it. The [field types
reference](/reference/field-types/) lists each type’s value shape and options.
## Field rules <a id="field-rules"></a>
[Section titled “Field rules”](#field-rules)

Every custom field has a label and slug. The following options further describe its behavior:
- **Required** prevents an entry from being saved without a value.
- **Unique** prevents two entries in the collection from using the same value.
- **Default value** supplies a starting value when appropriate.
- **Validation** can limit text length, number ranges, patterns, choices, file types, or repeater
length according to the field type.
- **Searchable** includes supported text fields in the collection’s full-text search index.
- **Indexed** creates a database index for sorting or filtering on a supported field.
- **Translatable** controls whether each locale has its own value. A non-translatable value is shared
across translations of the same entry.

Turn on **Indexed** when a query sorts or filters by that custom field. The index helps the database
find matching or ordered entries, but it uses additional storage and adds work whenever content is
created or updated. Do not index a field only because a page displays it.
Indexes are available for `string`, `url`, `number`, `integer`, `boolean`, `datetime`, `select`,
`reference`, and `slug` fields. Rich text, JSON, repeaters, and multiple-choice values contain more
complex data and cannot use this kind of index.
A reference field stores nothing in the collection’s own table. Configure it with the target
collection, and allow multiple values only when the field should link several entries. EmDash keeps
the links separately and returns the linked entries under `references` rather than in `data`, so a
reference lets code load or identify related content without copying the target entry into the
source entry. See [`reference`](/reference/field-types/#reference) for the stored shape and the
behavior of a field with no target collection, and [Relations](/guides/relations/) for the workflow
around it.
## Changing fields later <a id="changing-fields-later"></a>
[Section titled “Changing fields later”](#changing-fields-later)

Labels, validation, search settings, indexes, widget options, and display order can change without
replacing the field. Adding a field keeps every existing entry, although those entries need a value
for the new field if the site expects one.
The migration must convert existing values, update the model, and keep old and new application code
compatible during deployment. Follow [Evolving a deployed site’s
schema](/deployment/schema-evolution/) before making one of these changes.
## Related tasks <a id="related-tasks"></a>
[Section titled “Related tasks”](#related-tasks)

Use [Working with content](/guides/working-with-content/) to create and publish entries. Use
[Querying content](/guides/querying-content/) to filter and sort them. Read [Content
model](/concepts/content-model/) for generated types and seed files.