---
title: Seed Files | EmDash
source_url: https://docs.emdashcms.com/themes/seed-files
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:20.229840Z'
content_hash: f9df33cb349c0f4902ad39c9169aeedacd5a38c39d64c97572f9cef15d7febae
breadcrumbs: []
parent: null
order: 92
license: null
---

# Seed Files <a id="_top"></a>

A seed file describes the initial model and optional sample data for an EmDash site. Current templates store it at `seed/seed.json` and point to it with `package.json#emdash.seed`.
EmDash embeds the seed at build time. It is intended for first setup and explicit seed commands, not as a migration that runs on every deployment.
## File discovery <a id="file-discovery"></a>
[Section titled “File discovery”](#file-discovery)

The Astro integration searches for a seed in this order:
1. `.emdash/seed.json`.
2. The path in `package.json#emdash.seed`.
3. `seed/seed.json`.
4. The built-in default seed when no user seed exists.

The following package field selects the conventional template path:
*package.json*

```json
{  "emdash": {    "seed": "seed/seed.json"  }}
```

## Root shape <a id="root-shape"></a>
[Section titled “Root shape”](#root-shape)

The following example contains every root property:
*seed/seed.json*

```json
{  "$schema": "https://emdashcms.com/seed.schema.json",  "version": "1",  "defaultLocale": "en",  "meta": {    "name": "Publication",    "description": "A publication seed",    "author": "Example Studio"  },  "settings": {},  "blockTypes": [],  "collections": [],  "relations": [],  "taxonomies": [],  "bylines": [],  "content": {},  "menus": [],  "redirects": [],  "widgetAreas": [],  "sections": []}
```

```mermaid
block-beta
columns 3
  h_0["<b>Property</b>"]
  h_1["<b>Required</b>"]
  h_2["<b>Purpose</b>"]
  c_0_0["`$schema`"]
  c_0_1["No"]
  c_0_2["Editor schema URL"]
  c_1_0["`version`"]
  c_1_1["Yes"]
  c_1_2["Seed format; the only accepted value is `'1'`"]
  c_2_0["`defaultLocale`"]
  c_2_1["No"]
  c_2_2["Locale for locale-bearing rows that omit `locale`; defaults to runtime configuration, then `en`"]
  c_3_0["`meta`"]
  c_3_1["No"]
  c_3_2["Descriptive name, description, and author shown during setup"]
  c_4_0["`settings`"]
  c_4_1["No"]
  c_4_2["Partial site settings"]
  c_5_0["`blockTypes`"]
  c_5_1["No"]
  c_5_2["Versioned definitions used by `blocks` fields"]
  c_6_0["`collections`"]
  c_6_1["No"]
  c_6_2["Collection and field definitions"]
  c_7_0["`taxonomies`"]
  c_7_1["No"]
  c_7_2["Taxonomy definitions and optional terms"]
  c_8_0["`bylines`"]
  c_8_1["No"]
  c_8_2["Optional presentation-credit profiles"]
  c_9_0["`content`"]
  c_9_1["No"]
  c_9_2["Sample entries grouped by collection slug"]
  c_10_0["`menus`"]
  c_10_1["No"]
  c_10_2["Menus and nested items"]
  c_11_0["`redirects`"]
  c_11_1["No"]
  c_11_2["Local redirect rules"]
  c_12_0["`widgetAreas`"]
  c_12_1["No"]
  c_12_2["Widget areas and widgets"]
  c_13_0["`sections`"]
  c_13_1["No"]
  c_13_2["Reusable Portable Text sections"]
```

| Property | Required | Purpose |
|---|---|---|
| `$schema` | No | Editor schema URL |
| `version` | Yes | Seed format; the only accepted value is `"1"` |
| `defaultLocale` | No | Locale for locale-bearing rows that omit `locale`; defaults to runtime configuration, then `en` |
| `meta` | No | Descriptive name, description, and author shown during setup |
| `settings` | No | Partial site settings |
| `blockTypes` | No | Versioned definitions used by `blocks` fields |
| `collections` | No | Collection and field definitions |
| `taxonomies` | No | Taxonomy definitions and optional terms |
| `bylines` | No | Optional presentation-credit profiles |
| `content` | No | Sample entries grouped by collection slug |
| `menus` | No | Menus and nested items |
| `redirects` | No | Local redirect rules |
| `widgetAreas` | No | Widget areas and widgets |
| `sections` | No | Reusable Portable Text sections |


`defaultLocale` must be a non-empty string without leading or trailing whitespace.
## Settings <a id="settings"></a>
[Section titled “Settings”](#settings)

`settings` is a partial site-settings object. Common properties are `title`, `tagline`, `logo`, `favicon`, `url`, `postsPerPage`, `dateFormat`, `timezone`, `social`, and `seo`.
The setup wizard lets the administrator replace the seeded title and tagline. The default `` onConflict: "skip" `` preserves those values when the seed is applied again and fills in any supplied settings that are still missing.
*seed/seed.json*

```json
{  "version": "1",  "settings": {    "title": "Field Notes",    "tagline": "Reports from the team",    "postsPerPage": 12,    "dateFormat": "MMMM d, yyyy",    "timezone": "Europe/London"  }}
```

## Block types <a id="block-types"></a>
[Section titled “Block types”](#block-types)

`blockTypes` defines the versioned shapes used by `blocks` collection fields. EmDash applies these definitions before collections, so a field can name them in `validation.allowedTypes`.
The following seed keeps version 1 for stored content and revisions while making version 2 active for new blocks:
*seed/seed.json*

```json
{  "version": "1",  "blockTypes": [    {      "slug": "hero",      "label": "Hero",      "category": "Layout",      "currentVersion": 2,      "versions": [        {          "version": 1,          "fields": [            { "slug": "heading", "label": "Heading", "type": "string", "required": true }          ]        },        {          "version": 2,          "fields": [            { "slug": "title", "label": "Title", "type": "string", "required": true },            { "slug": "image", "label": "Image", "type": "image" }          ]        }      ]    }  ],  "collections": [    {      "slug": "pages",      "label": "Pages",      "fields": [        {          "slug": "layout",          "label": "Layout",          "type": "blocks",          "validation": { "allowedTypes": ["hero"], "maxItems": 20 }        }      ]    }  ]}
```

Version numbers are positive contiguous integers starting at 1. `currentVersion` must name one declared version. Exporting and reapplying a seed preserves the exact version numbers and active pointer; EmDash does not renumber them.
With `` onConflict: "update" ``, a seed can amend a stored version only when the new definition is compatible. Reusing an existing number for an incompatible definition fails with `BLOCK_TYPE_VERSION_CONFLICT`. Add a new version number for a breaking definition.
Stored block values include `_type`, `_version`, and `_key`. Supply those properties when seed content targets a retained version. The runtime assigns the active version and a key when a newly written block omits them.
## Collections <a id="collections"></a>
[Section titled “Collections”](#collections)

A collection requires `slug`, `label`, and `fields`:
*seed/seed.json*

```json
{  "version": "1",  "collections": [    {      "slug": "posts",      "label": "Posts",      "labelSingular": "Post",      "description": "Published articles",      "supports": ["drafts", "revisions", "search", "seo"],      "urlPattern": "/posts/{slug}",      "routable": true,      "commentsEnabled": true,      "editLocking": true,      "titleField": "title",      "dateField": "event_date",      "admin": {        "listColumns": ["event_date"]      },      "fields": [        { "slug": "title", "label": "Title", "type": "string", "required": true },        { "slug": "event_date", "label": "Event date", "type": "datetime", "indexed": true },        { "slug": "content", "label": "Content", "type": "portableText" }      ]    }  ]}
```

### Collection properties <a id="collection-properties"></a>
[Section titled “Collection properties”](#collection-properties)

```mermaid
block-beta
columns 3
  h_0["<b>Property</b>"]
  h_1["<b>Type</b>"]
  h_2["<b>Behavior</b>"]
  c_0_0["`slug`"]
  c_0_1["`string`"]
  c_0_2["Required database and API name; starts with a lowercase letter and contains lowercase letters, digits, and underscores"]
  c_1_0["`label`"]
  c_1_1["`string`"]
  c_1_2["Required plural UI label"]
  c_2_0["`labelSingular`"]
  c_2_1["`string`"]
  c_2_2["Optional singular UI label"]
  c_3_0["`description`"]
  c_3_1["`string`"]
  c_3_2["Optional admin description"]
  c_4_0["`icon`"]
  c_4_1["`string`"]
  c_4_2["Phosphor icon name for the sidebar entry, such as `calendar-blank`"]
  c_5_0["`admin.listColumns`"]
  c_5_1["`string()`"]
  c_5_2["Up to four declared field slugs shown in the content list"]
  c_6_0["`admin.quickCreate`"]
  c_6_1["`boolean`"]
  c_6_2["Whether the dashboard shows a “new entry” quick action for this collection; defaults to `true`"]
  c_7_0["`supports`"]
  c_7_1["`string()`"]
  c_7_2["Any of `drafts`, `revisions`, `preview`, `no-scheduling`, `scheduling`, `search`, and `seo`"]
  c_8_0["`urlPattern`"]
  c_8_1["`string`"]
  c_8_2["Public pattern such as `/posts/(slug)`, with at most one placeholder per path segment"]
  c_9_0["`routable`"]
  c_9_1["`boolean`"]
  c_9_2["Whether published entries require a slug; defaults to `true`"]
  c_10_0["`hidden`"]
  c_10_1["`boolean`"]
  c_10_2["Hides the generated sidebar link, command palette link, dashboard quick action, and dashboard **Content** card row; t..."]
  c_11_0["`sortOrder`"]
  c_11_1["`number`"]
  c_11_2["Explicit admin-sidebar position; ordered collections come first, ascending"]
  c_12_0["`group`"]
  c_12_1["`string`"]
  c_12_2["Admin-sidebar folder; collections with the same group share one collapsible entry"]
  c_13_0["`commentsEnabled`"]
  c_13_1["`boolean`"]
  c_13_2["Enables comments for the collection"]
  c_14_0["`editLocking`"]
  c_14_1["`boolean`"]
  c_14_2["Enables edit locks; defaults to `true`"]
  c_15_0["`titleField`"]
  c_15_1["`string`"]
  c_15_2["Field used as the entry title in the admin, search results, generated slugs, and the default SEO title"]
  c_16_0["`dateField`"]
  c_16_1["`string`"]
  c_16_2["`datetime` field slug or `publishedAt`, `createdAt`, or `updatedAt` used for the content-list date and default sort; ..."]
  c_17_0["`fields`"]
  c_17_1["`SeedField()`"]
  c_17_2["Required field definitions"]
```

| Property | Type | Behavior |
|---|---|---|
| `slug` | `string` | Required database and API name; starts with a lowercase letter and contains lowercase letters, digits, and underscores |
| `label` | `string` | Required plural UI label |
| `labelSingular` | `string` | Optional singular UI label |
| `description` | `string` | Optional admin description |
| `icon` | `string` | Phosphor icon name for the sidebar entry, such as `calendar-blank` |
| `admin.listColumns` | `string[]` | Up to four declared field slugs shown in the content list |
| `admin.quickCreate` | `boolean` | Whether the dashboard shows a “new entry” quick action for this collection; defaults to `true` |
| `supports` | `string[]` | Any of `drafts`, `revisions`, `preview`, `no-scheduling`, `scheduling`, `search`, and `seo` |
| `urlPattern` | `string` | Public pattern such as `/posts/{slug}`, with at most one placeholder per path segment |
| `routable` | `boolean` | Whether published entries require a slug; defaults to `true` |
| `hidden` | `boolean` | Hides the generated sidebar link, command palette link, dashboard quick action, and dashboard **Content** card row; the collection stays reachable by URL and API |
| `sortOrder` | `number` | Explicit admin-sidebar position; ordered collections come first, ascending |
| `group` | `string` | Admin-sidebar folder; collections with the same group share one collapsible entry |
| `commentsEnabled` | `boolean` | Enables comments for the collection |
| `editLocking` | `boolean` | Enables edit locks; defaults to `true` |
| `titleField` | `string` | Field used as the entry title in the admin, search results, generated slugs, and the default SEO title |
| `dateField` | `string` | `datetime` field slug or `publishedAt`, `createdAt`, or `updatedAt` used for the content-list date and default sort; defaults to last-updated |
| `fields` | `SeedField[]` | Required field definitions |


Collections allow scheduling by default. Add `no-scheduling` to prevent editors from creating or
changing schedules in the admin. Existing schedules still run and can be removed. The legacy
`scheduling` value is accepted for compatibility but has no effect; if both values are present,
`no-scheduling` takes precedence.
Set `dateField` to `"publishedAt"` to show publication dates rather than recent edits. Entries without a publication date show their last-updated date. You can also change this setting under **Date column source** when editing an existing content type in the admin. The Date header sorts by the configured source, including for entries whose display falls back to last-updated.
`sortOrder` belongs to the collection and controls sidebar order. `SeedField` has no `sortOrder` property. Fields are created in their array order.
The content list hides `admin.listColumns` columns while its table is narrower than 42rem (672px), such as on phones and portrait tablets. Editors still see those fields when they open an entry.
### Field properties <a id="field-properties"></a>
[Section titled “Field properties”](#field-properties)

```mermaid
block-beta
columns 3
  h_0["<b>Property</b>"]
  h_1["<b>Type</b>"]
  h_2["<b>Purpose</b>"]
  c_0_0["`slug`"]
  c_0_1["`string`"]
  c_0_2["Required field name using the collection-slug pattern"]
  c_1_0["`label`"]
  c_1_1["`string`"]
  c_1_2["Required UI label"]
  c_2_0["`type`"]
  c_2_1["`FieldType`"]
  c_2_2["Required stored field type"]
  c_3_0["`required`"]
  c_3_1["`boolean`"]
  c_3_2["Rejects an empty required value"]
  c_4_0["`unique`"]
  c_4_1["`boolean`"]
  c_4_2["Adds a uniqueness constraint"]
  c_5_0["`searchable`"]
  c_5_1["`boolean`"]
  c_5_2["Includes the field in collection search"]
  c_6_0["`indexed`"]
  c_6_1["`boolean`"]
  c_6_2["Adds a query index for supported scalar types"]
  c_7_0["`translatable`"]
  c_7_1["`boolean`"]
  c_7_2["Stores a value per locale; defaults to `true`. `false` shares one value across translations"]
  c_8_0["`defaultValue`"]
  c_8_1["any"]
  c_8_2["Initial value when the field is omitted"]
  c_9_0["`validation`"]
  c_9_1["object"]
  c_9_2["Validation rules used by generated content schemas"]
  c_10_0["`widget`"]
  c_10_1["`string`"]
  c_10_2["Admin field widget override"]
  c_11_0["`options`"]
  c_11_1["object"]
  c_11_2["Widget-specific options"]
```

| Property | Type | Purpose |
|---|---|---|
| `slug` | `string` | Required field name using the collection-slug pattern |
| `label` | `string` | Required UI label |
| `type` | `FieldType` | Required stored field type |
| `required` | `boolean` | Rejects an empty required value |
| `unique` | `boolean` | Adds a uniqueness constraint |
| `searchable` | `boolean` | Includes the field in collection search |
| `indexed` | `boolean` | Adds a query index for supported scalar types |
| `translatable` | `boolean` | Stores a value per locale; defaults to `true`. `false` shares one value across translations |
| `defaultValue` | any | Initial value when the field is omitted |
| `validation` | object | Validation rules used by generated content schemas |
| `widget` | `string` | Admin field widget override |
| `options` | object | Widget-specific options |


Supported field types are:
- `string`, `text`, `url`, and `slug`.
- `number`, `integer`, and `boolean`.
- `datetime`.
- `select` and `multiSelect`.
- `portableText`, `json`, and `repeater`.
- `blocks`.
- `image`, `file`, and `reference`.

A `reference` field stores nothing in the collection table. Its links live in the relation it binds
to; see [Relations](#relations).
Only `string`, `url`, `number`, `integer`, `boolean`, `datetime`, `select`, `reference`, and `slug` can set `` indexed: true ``. On a `reference` field the flag applies only while the field has no relation, since a bound field has no column to index.
### Field validation <a id="field-validation"></a>
[Section titled “Field validation”](#field-validation)

The generated collection schema recognizes these rules where the field type supports them:
```mermaid
block-beta
columns 2
  h_0["<b>Rule</b>"]
  h_1["<b>Used by</b>"]
  c_0_0["`min`, `max`"]
  c_0_1["Numeric fields"]
  c_1_0["`minLength`, `maxLength`, `pattern`"]
  c_1_1["String-shaped fields"]
  c_2_0["`options`"]
  c_2_1["`select` and `multiSelect`"]
  c_3_0["`subFields`, `minItems`, `maxItems`"]
  c_3_1["`repeater`"]
  c_4_0["`allowedTypes`, `minItems`, `maxItems`"]
  c_4_1["`blocks`"]
  c_5_0["`allowedMimeTypes`"]
  c_5_1["Media fields"]
```

| Rule | Used by |
|---|---|
| `min`, `max` | Numeric fields |
| `minLength`, `maxLength`, `pattern` | String-shaped fields |
| `options` | `select` and `multiSelect` |
| `subFields`, `minItems`, `maxItems` | `repeater` |
| `allowedTypes`, `minItems`, `maxItems` | `blocks` |
| `allowedMimeTypes` | Media fields |


`retiredTypes` on a blocks field is server-managed. Removing a slug from `allowedTypes` retires it so existing stored blocks remain valid while new blocks cannot use it.
`validateSeed()` does not deeply type-check every rule in `validation` or `options`. An invalid rule can therefore pass seed validation and fail later when the collection schema is built or content is written.
## Relations <a id="relations"></a>
[Section titled “Relations”](#relations)

A relation joins two collections and owns the links between their entries. A reference field binds to
one and views its links from one end. The following seed declares a relation between `posts` and
`authors` that allows one author per post:
```json
{  "relations": [    {      "slug": "post_authors",      "parentCollection": "posts",      "childCollection": "authors",      "parentLabel": "Posts",      "parentLabelSingular": "Post",      "childLabel": "Authors",      "childLabelSingular": "Author",      "maxChildrenPerParent": 1    }  ]}
```

```mermaid
block-beta
columns 4
  h_0["<b>Property</b>"]
  h_1["<b>Type</b>"]
  h_2["<b>Required</b>"]
  h_3["<b>Description</b>"]
  c_0_0["`slug`"]
  c_0_1["`string`"]
  c_0_2["Yes"]
  c_0_3["Unique name a reference field addresses it by"]
  c_1_0["`parentCollection`"]
  c_1_1["`string`"]
  c_1_2["Yes"]
  c_1_3["Collection on the parent end"]
  c_2_0["`childCollection`"]
  c_2_1["`string`"]
  c_2_2["Yes"]
  c_2_3["Collection on the child end"]
  c_3_0["`parentLabel`"]
  c_3_1["`string`"]
  c_3_2["Yes"]
  c_3_3["Names the parent’s role, as seen from the child"]
  c_4_0["`parentLabelSingular`"]
  c_4_1["`string`"]
  c_4_2["No"]
  c_4_3["Singular form of `parentLabel`"]
  c_5_0["`childLabel`"]
  c_5_1["`string`"]
  c_5_2["Yes"]
  c_5_3["Names the child’s role, as seen from the parent"]
  c_6_0["`childLabelSingular`"]
  c_6_1["`string`"]
  c_6_2["No"]
  c_6_3["Singular form of `childLabel`"]
  c_7_0["`maxChildrenPerParent`"]
  c_7_1["`` number \| null ``"]
  c_7_2["No"]
  c_7_3["How many children one parent may link (null: no limit)"]
  c_8_0["`maxParentsPerChild`"]
  c_8_1["`` number \| null ``"]
  c_8_2["No"]
  c_8_3["How many parents one child may link (null: no limit)"]
```

| Property | Type | Required | Description |
|---|---|---|---|
| `slug` | `string` | Yes | Unique name a reference field addresses it by |
| `parentCollection` | `string` | Yes | Collection on the parent end |
| `childCollection` | `string` | Yes | Collection on the child end |
| `parentLabel` | `string` | Yes | Names the parent’s role, as seen from the child |
| `parentLabelSingular` | `string` | No | Singular form of `parentLabel` |
| `childLabel` | `string` | Yes | Names the child’s role, as seen from the parent |
| `childLabelSingular` | `string` | No | Singular form of `childLabel` |
| `maxChildrenPerParent` | `` number \ | null `` | No | How many children one parent may link (null: no limit) |
| `maxParentsPerChild` | `` number \ | null `` | No | How many parents one child may link (null: no limit) |


A reference field in `collections` names the relation it binds to:
```json
{  "slug": "author",  "label": "Author",  "type": "reference",  "validation": { "relation": "post_authors" }}
```

A field can name a `targetCollection` instead and have a relation created for it, which is the
shorter path for a link only one collection views. Declare the relation in `relations` when both
collections should view it, or to set its labels and limits.
[`reference`](/reference/field-types/#reference) documents both forms and the validation keys each
one takes.
A relation’s two collections are fixed once it exists: a seed naming different ones fails rather than
leaving the links it holds pointing into a collection that is no longer an end of it. Labels and
limits are updated when the seed is applied with `` onConflict: "update" ``.
## Taxonomies <a id="taxonomies"></a>
[Section titled “Taxonomies”](#taxonomies)

Taxonomy definitions identify their target collections. Terms are sample data and are applied only when `includeContent` is true.
*seed/seed.json*

```json
{  "version": "1",  "taxonomies": [    {      "name": "category",      "label": "Categories",      "labelSingular": "Category",      "hierarchical": true,      "collections": ["posts"],      "terms": [        { "slug": "engineering", "label": "Engineering" },        { "slug": "platform", "label": "Platform", "parent": "engineering" }      ]    }  ]}
```

A taxonomy can carry a seed-local `id`, `locale`, and `translationOf`. Terms can also carry those properties. `translationOf` refers to another seed-local ID. A term must be ordered after the term it translates. Taxonomy entries of one `name` can appear in any order, because the entry that declares the taxonomy’s structure applies before its translations.
`hierarchical` and `collections` are shared by every locale of a taxonomy, so a taxonomy entry whose `translationOf` points at an entry with the same `name` can omit them. The apply engine follows `translationOf` through entries with the same `name` and takes them from the last one. Validation warns when a translation declares values other than the ones it takes, or when two entries that declare them for one taxonomy disagree. An existing taxonomy keeps its values unless an entry without `translationOf` replaces them. That happens with `` onConflict: "update" ``, and in every mode when the entry’s locale has the unedited built-in `category` or `tag` definition described in [Conflict behavior](#conflict-behavior), or when that built-in definition is the taxonomy’s only one. Export writes them only on the entry that translations point at.
Term `parent` is the parent term’s slug in the same locale. A parent on a non-hierarchical taxonomy produces a warning and is ignored. A term with `translationOf` and no `parent` takes the parent of the term it translates.
## Bylines <a id="bylines"></a>
[Section titled “Bylines”](#bylines)

Root `bylines` define presentation credits. They are sample data and require `` includeContent: true ``.
*seed/seed.json*

```json
{  "version": "1",  "bylines": [    {      "id": "byline-editor",      "slug": "alex-editor",      "displayName": "Alex Editor",      "isGuest": true    }  ]}
```

The `id` is seed-local and is used by content credits. Optional properties are `bio`, `websiteUrl`, `isGuest`, and `avatar`.
A byline avatar points to a file that already exists in configured storage:
*seed/seed.json*

```json
{  "id": "byline-editor",  "slug": "alex-editor",  "displayName": "Alex Editor",  "avatar": {    "storageKey": "avatars/alex.jpg",    "filename": "alex.jpg",    "mimeType": "image/jpeg",    "alt": "Alex Editor",    "width": 400,    "height": 400  }}
```

Byline avatar seeding creates or reuses a media row for the storage key. It does not upload or download the file.
## Content <a id="content"></a>
[Section titled “Content”](#content)

`content` groups entries by collection slug. Each entry requires a seed-local `id` and a `data` object. Routable collections also require a non-empty `slug`.
*seed/seed.json*

```json
{  "version": "1",  "content": {    "posts": [      {        "id": "post-welcome",        "slug": "welcome",        "status": "published",        "data": {          "title": "Welcome",          "content": []        },        "taxonomies": {          "category": ["engineering"]        },        "bylines": [          { "byline": "byline-editor", "roleLabel": "Editor" }        ]      }    ]  }}
```

```mermaid
block-beta
columns 3
  h_0["<b>Property</b>"]
  h_1["<b>Required</b>"]
  h_2["<b>Behavior</b>"]
  c_0_0["`id`"]
  c_0_1["Yes"]
  c_0_2["Seed-local reference ID"]
  c_1_0["`slug`"]
  c_1_1["For routable collections"]
  c_1_2["Public slug and conflict key"]
  c_2_0["`status`"]
  c_2_1["No"]
  c_2_2["`published` or `draft`; defaults to `published`"]
  c_3_0["`data`"]
  c_3_1["Yes"]
  c_3_2["Values keyed by collection field slug"]
  c_4_0["`taxonomies`"]
  c_4_1["No"]
  c_4_2["Taxonomy name to term-slug array"]
  c_5_0["`bylines`"]
  c_5_1["No"]
  c_5_2["Ordered credits referencing root byline IDs"]
  c_6_0["`locale`"]
  c_6_1["No"]
  c_6_2["BCP 47 locale; defaults through `defaultLocale`"]
  c_7_0["`translationOf`"]
  c_7_1["No"]
  c_7_2["Seed-local content ID in the same collection"]
```

| Property | Required | Behavior |
|---|---|---|
| `id` | Yes | Seed-local reference ID |
| `slug` | For routable collections | Public slug and conflict key |
| `status` | No | `published` or `draft`; defaults to `published` |
| `data` | Yes | Values keyed by collection field slug |
| `taxonomies` | No | Taxonomy name to term-slug array |
| `bylines` | No | Ordered credits referencing root byline IDs |
| `locale` | No | BCP 47 locale; defaults through `defaultLocale` |
| `translationOf` | No | Seed-local content ID in the same collection |


For a routable entry, the seed-local `id` is not its database identity. EmDash creates a database ID and records the mapping for later references. For a slugless entry in a collection with `` routable: false ``, EmDash uses the seed `id` as the stored ID so reapplication remains idempotent.
On reads, `entry.id` is the Astro route identifier and is normally the slug. The stored database ID is `entry.data.id`.
## Content references <a id="content-references"></a>
[Section titled “Content references”](#content-references)

Use a `$ref:` string inside `data` to replace a seed-local content ID with the created database ID:
*seed/seed.json*

```json
{  "id": "event-opening",  "slug": "opening-night",  "data": {    "title": "Opening night",    "venue": "$ref:venue-main-hall"  }}
```

Reference targets must appear early enough to be present in the apply engine’s ID map. An unresolved `$ref:` value remains as the original literal string; `validateSeed()` does not reject it.
For a reference field, declare the links from the parent end of its relation. Both ends view one set
of links, so a field on the child collection would restate links the parent already carries.
## Media references <a id="media-references"></a>
[Section titled “Media references”](#media-references)

Use `$media` in content data to download a URL, upload it with the supplied storage adapter, create a media row, and replace the object with a media field value:
*seed/seed.json*

```json
{  "featured_image": {    "$media": {      "url": "https://example.com/images/launch.jpg",      "filename": "launch.jpg",      "alt": "A product launch on stage",      "caption": "Launch event"    }  }}
```

`caption` sets the caption for this content use; an empty string explicitly clears it. The optional
`libraryCaption` sets the default caption on a newly created library item, independently of the
per-use caption. Use `null` for no library default. If `libraryCaption` is omitted, a new library item
uses `caption` as its default. Reusing an existing item does not overwrite its library metadata.
Seed exports include both fields so that restoring per-use captions also preserves library defaults.
In a Portable Text `image` block or a `gallery` image, `$media` in `asset` becomes a media reference (`` _type: "reference" ``, `_ref`, `url`, `provider`), and the media’s alt text and dimensions fill the image’s own `alt`, `width`, and `height` when they are missing.
To import an image from the local filesystem, use `file` instead of `url`:
*seed/seed.json*

```json
{  "featured_image": {    "$media": {      "file": "assets/launch.jpg",      "alt": "A product launch on stage"    }  }}
```

Place the image at `seed/assets/launch.jpg`. The `` emdash seed `` CLI, setup wizard, and dev-bypass resolve `file` relative to the selected seed file’s directory. Programmatic callers must set `mediaBasePath` to the directory containing the files. Supply exactly one non-null `file` or `url`; null values are treated as absent. Absolute paths, paths outside the base directory, and symlinks that escape it are rejected.
Local files require a Node.js filesystem at seed-apply time. They are not bundled into the deployment. For Astro setup, the seed directory must remain at the same path used during the build. On Workers, use public URLs for `$media`. The `` emdash seed `` CLI applies to local SQLite and filesystem storage, not D1 or R2. URL references still reject localhost and internal hosts; `file` does not fetch over HTTP.
The filename defaults to the local file’s basename, and its extension determines the MIME type. Local files use the same storage upload, image dimensions, captions, and content-hash deduplication as downloaded media. Within one apply call, repeated references to the same file or URL reuse the resolved media value.
When no storage adapter is supplied, `$media` references are skipped and resolve to `null`. With `` skipMediaDownload: true ``, URL references become external media values and no storage adapter is required; local files are skipped and resolve to `null`.
The `` emdash seed `` CLI has a `--skip-media` flag that sets this option. In that mode URL references remain external URLs instead of being downloaded and stored, and local file references resolve to `null`.
## Menus <a id="menus"></a>
[Section titled “Menus”](#menus)

Menus are structural data and are applied even when `includeContent` is false:
*seed/seed.json*

```json
{  "version": "1",  "menus": [    {      "name": "primary",      "label": "Primary navigation",      "items": [        {          "type": "page",          "label": "About",          "ref": "page-about",          "collection": "pages"        },        {          "type": "custom",          "label": "Contact",          "url": "/contact",          "target": "_self"        }      ]    }  ]}
```

Allowed item types are `custom`, `page`, `post`, `taxonomy`, and `collection`. `custom` requires `url`; `page` and `post` require `ref`. Items can include `id`, `translationOf`, `label`, `collection`, `titleAttr`, `cssClasses`, `locale`, `target`, and nested `children`.
For `page` and `post`, `ref` names a seed content ID. A missing target produces a validation warning and a menu item without a resolved content reference. Existing menu items are deleted and recreated whenever that menu is applied, independent of `onConflict`.
## Redirects <a id="redirects"></a>
[Section titled “Redirects”](#redirects)

Redirects require local source and destination paths:
*seed/seed.json*

```json
{  "version": "1",  "redirects": [    {      "source": "/old-path",      "destination": "/new-path",      "type": 308,      "enabled": true,      "groupName": "WordPress migration"    }  ]}
```

Both paths must start with one `/`. Protocol-relative URLs, path traversal segments, and newlines are rejected. Allowed status codes are `301`, `302`, `307`, and `308`.
## Widget areas <a id="widget-areas"></a>
[Section titled “Widget areas”](#widget-areas)

A widget area contains `content`, `menu`, or `component` widgets:
*seed/seed.json*

```json
{  "version": "1",  "widgetAreas": [    {      "name": "sidebar",      "label": "Sidebar",      "widgets": [        {          "type": "menu",          "title": "Explore",          "menuName": "primary"        },        {          "type": "component",          "title": "Recent posts",          "componentId": "core:recent-posts",          "props": { "count": 5 }        }      ]    }  ]}
```

A content widget stores Portable Text in `content`. A menu widget requires `menuName`. A component widget requires `componentId` and can pass `props`. There is no `settings` property on `SeedWidget`.
Existing widgets in an area are deleted and recreated whenever the area is applied, independent of `onConflict`.
## Sections <a id="sections"></a>
[Section titled “Sections”](#sections)

Sections contain reusable Portable Text content:
*seed/seed.json*

```json
{  "version": "1",  "sections": [    {      "slug": "newsletter-signup",      "title": "Newsletter signup",      "description": "Signup call to action",      "keywords": ["newsletter", "email"],      "source": "theme",      "content": []    }  ]}
```

Section slugs contain lowercase letters, digits, and hyphens. `source` is `theme`, `user`, or `import`; a seed defaults it to `theme`. Theme sections cannot be deleted in the admin. Sections are structural and are applied even when `includeContent` is false.
## Localization <a id="localization"></a>
[Section titled “Localization”](#localization)

`defaultLocale` fills missing locales for taxonomies, terms, menus, menu items, and content. The active runtime i18n configuration takes precedence when present.
Localized taxonomies, terms, menus, menu items, and content use seed-local `id` and `translationOf` fields. Place the source item before a translation so the apply engine can resolve its translation group. A translated content entry must set `locale`, and its `translationOf` must name another entry in the same collection.
## Apply a seed programmatically <a id="apply-a-seed-programmatically"></a>
[Section titled “Apply a seed programmatically”](#apply-a-seed-programmatically)

`applySeed()` and `validateSeed()` are exported from `emdash/seed`. The following helper validates before applying:
*src/apply-project-seed.ts*

```ts
import {  applySeed,  validateSeed,  type SeedApplyOptions,  type SeedFile,} from "emdash/seed";
type SeedDatabase = Parameters<typeof applySeed>[0];
export async function applyProjectSeed(  db: SeedDatabase,  seed: SeedFile,  options: SeedApplyOptions,) {  const validation = validateSeed(seed);  if (!validation.valid) {    throw new Error(validation.errors.join("\n"));  }
  return applySeed(db, seed, options);}
```

### `SeedApplyOptions` <a id="seedapplyoptions"></a>
[Section titled “SeedApplyOptions”](#seedapplyoptions)

```mermaid
block-beta
columns 3
  h_0["<b>Option</b>"]
  h_1["<b>Default</b>"]
  h_2["<b>Current behavior</b>"]
  c_0_0["`includeContent`"]
  c_0_1["`false`"]
  c_0_2["Includes content entries, bylines, and taxonomy terms"]
  c_1_0["`onConflict`"]
  c_1_1["`'skip'`"]
  c_1_2["`'skip'`, `'update'`, or `'error'` for supported entity conflicts"]
  c_2_0["`storage`"]
  c_2_1["none"]
  c_2_2["Storage adapter required for `$media` uploads"]
  c_3_0["`skipMediaDownload`"]
  c_3_1["`false`"]
  c_3_2["Keeps `$media` URLs as external media values; skips local files"]
  c_4_0["`mediaBasePath`"]
  c_4_1["none"]
  c_4_2["Required base directory for local `$media.file` paths"]
```

| Option | Default | Current behavior |
|---|---|---|
| `includeContent` | `false` | Includes content entries, bylines, and taxonomy terms |
| `onConflict` | `"skip"` | `"skip"`, `"update"`, or `"error"` for supported entity conflicts |
| `storage` | none | Storage adapter required for `$media` uploads |
| `skipMediaDownload` | `false` | Keeps `$media` URLs as external media values; skips local files |
| `mediaBasePath` | none | Required base directory for local `$media.file` paths |


Programmatic application defaults `includeContent` to `false`. The setup wizard passes the administrator’s sample-content choice. The `` emdash seed `` CLI includes content by default unless `--no-content` is set.
### Conflict behavior <a id="conflict-behavior"></a>
[Section titled “Conflict behavior”](#conflict-behavior)

`onConflict` is not a transaction policy for the entire seed:
- Collections, fields, bylines, content, redirects, and sections support skip, update, and error behavior.
- Taxonomy definitions and terms honor the applicable conflict mode. The exception is the built-in `category` and `tag` definitions that every new database starts with: until a site edits them, a seed that declares them replaces them in every mode.
- Settings use per-key conflict handling. `skip` creates missing settings and preserves existing values. `update` overwrites every supplied setting; for `seo` and `social`, only the supplied fields are overwritten. `error` stops at the first existing setting; settings created earlier in seed order remain applied.
- Existing menus retain their menu row but replace all items.
- Existing widget areas retain their area row but replace all widgets.
- A content conflict is matched by collection, slug, and locale. A slugless entry in a non-routable collection is matched by its seed ID.

With `` onConflict: "update" ``, content data is replaced and its byline and taxonomy assignments are reconciled to the seed. Test update mode on a copy before using it against an existing site.
`applySeed()` returns counters for collections, fields, taxonomies, bylines, menus, redirects, widget areas, sections, settings, content, and media.
## Validation behavior <a id="validation-behavior"></a>
[Section titled “Validation behavior”](#validation-behavior)

`validateSeed()` returns `` { valid, errors, warnings } ``. `applySeed()` calls it and throws `` Invalid seed file `` when errors are present.
The validator checks the structural rules required by the apply engine, including:
- Version and non-empty `defaultLocale`.
- Collection, field, taxonomy, term, menu, widget-area, section, byline, and content container shapes.
- Required names, labels, IDs, slugs, and supported field or widget types.
- Duplicate identifiers in their relevant scope.
- Indexed field types and `admin.listColumns` references.
- Taxonomy parents, content translations, content byline references, and menu item requirements.
- Safe local redirect paths and status codes.

Some conditions are warnings rather than errors. Examples include a taxonomy with no collections, a parent on a flat taxonomy, or a menu content reference that is absent from the seed.
The validator does not prove that all `data` values conform to their collection fields. It also does not deeply validate site settings, field `validation`, field `options`, arbitrary Portable Text blocks, component widget props, `$ref:` targets in content data, or remote `$media` availability. A valid seed can still fail during schema creation, content validation, network download, or storage upload.
Use the `$schema` URL for editor assistance and run the executable validator before applying:
*Terminal window*

```bash
npx emdash seed seed/seed.json --validate
```

## CLI commands <a id="cli-commands"></a>
[Section titled “CLI commands”](#cli-commands)

Apply a seed to a local SQLite database with explicit conflict behavior:
*Terminal window*

```bash
npx emdash seed seed/seed.json --database ./data.db --on-conflict skip
```

Apply a seed without downloading or storing `$media` references, leaving URLs as external references and skipping local files:
*Terminal window*

```bash
npx emdash seed seed/seed.json --database ./data.db --skip-media
```

Export the current local model and all content back to the template path:
*Terminal window*

```bash
npx emdash export-seed --database ./data.db --with-content=all > seed/seed.json
```

`export-seed` works directly on a local SQLite file. For a deployed D1 database, export it to a local file first. Review exported settings, content, and media references before committing the result. To make exported media importable on another site, pass `--media-base-url`; see [Media URLs](/reference/cli/#media-urls).
## Next steps <a id="next-steps"></a>
[Section titled “Next steps”](#next-steps)

- [Create a theme](/themes/creating-themes/) to use a seed in a reusable Astro template.
- [Schema evolution](/deployment/schema-evolution/) to update an existing deployed site’s model.
- [CLI reference](/reference/cli/) for database and export options.