---
title: MCP Server Reference | EmDash
source_url: https://docs.emdashcms.com/reference/mcp-server
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:19.699345Z'
content_hash: 322c71a535f0d5413931a6ebf54b095615471840903d9b7ddefdda7adccbe9ae
breadcrumbs: []
parent: null
order: 87
license: null
---

# MCP Server Reference <a id="_top"></a>

EmDash exposes a built-in [Model Context Protocol](https://modelcontextprotocol.io) (MCP) server at `/_emdash/api/mcp`. MCP clients use it to read and manage content, bylines, schemas, media, taxonomies, menus, revisions, and settings, and to export or import the whole site.
## Authentication <a id="authentication"></a>
[Section titled “Authentication”](#authentication)

The MCP endpoint requires a Bearer token. EmDash supports these token flows:
```mermaid
block-beta
columns 2
  h_0["<b>Method</b>"]
  h_1["<b>Use</b>"]
  c_0_0["OAuth 2.1 Authorization Code with Proof Key for Code Exchange (PKCE)"]
  c_0_1["Interactive MCP clients. The user approves the requested scopes in a browser."]
  c_1_0["Personal access token"]
  c_1_1["Long-lived access for a client or automation. Tokens use the `ec_pat_` prefix and are created in the admin."]
  c_2_0["OAuth 2.0 Device Authorization Grant"]
  c_2_1["Command-line clients that ask the user to approve a code in a browser. `` emdash login `` uses this flow."]
```

| Method | Use |
|---|---|
| OAuth 2.1 Authorization Code with Proof Key for Code Exchange (PKCE) | Interactive MCP clients. The user approves the requested scopes in a browser. |
| Personal access token | Long-lived access for a client or automation. Tokens use the `ec_pat_` prefix and are created in the admin. |
| OAuth 2.0 Device Authorization Grant | Command-line clients that ask the user to approve a code in a browser. `` emdash login `` uses this flow. |


Session cookies do not authenticate the MCP endpoint.
### Scopes <a id="scopes"></a>
[Section titled “Scopes”](#scopes)

OAuth and personal access tokens limit which tools a client can call. The user’s role is checked separately, so a scope never grants a permission the user does not have.
```mermaid
block-beta
columns 2
  h_0["<b>Scope</b>"]
  h_1["<b>Access</b>"]
  c_0_0["`content:read`"]
  c_0_1["Read and search content, bylines, taxonomies, terms, menus, and revisions. Draft-like content also requires the user’..."]
  c_1_0["`content:write`"]
  c_1_1["Create and change content, bylines, and revisions. It also grants `taxonomies:manage` and `menus:manage` for compatib..."]
  c_2_0["`media:read`"]
  c_2_1["Read media records."]
  c_3_0["`media:write`"]
  c_3_1["Upload, register, update, and delete media."]
  c_4_0["`schema:read`"]
  c_4_1["Read collections and fields."]
  c_5_0["`schema:write`"]
  c_5_1["Create, update, and delete collections and fields."]
  c_6_0["`taxonomies:manage`"]
  c_6_1["Create, update, and delete taxonomy definitions and terms."]
  c_7_0["`menus:manage`"]
  c_7_1["Create, update, and delete menus and menu items."]
  c_8_0["`settings:read`"]
  c_8_1["Read site settings."]
  c_9_0["`settings:manage`"]
  c_9_1["Update site settings."]
  c_10_0["`mcp:tools`"]
  c_10_1["Call MCP tools exposed by any enabled plugin."]
  c_11_0["`mcp:tools:`"]
  c_11_1["Call MCP tools exposed by one enabled plugin."]
  c_12_0["`transfer:export`"]
  c_12_1["Export the whole site as a site package and download it."]
  c_13_0["`transfer:analyze`"]
  c_13_1["Upload a site package and analyze it for import."]
  c_14_0["`transfer:execute`"]
  c_14_1["Start, advance, cancel, and abandon a site import."]
  c_15_0["`admin`"]
  c_15_1["Call every core tool, including the site transfer tools. Plugin tools still require `mcp:tools` or the plugin-specifi..."]
```

| Scope | Access |
|---|---|
| `content:read` | Read and search content, bylines, taxonomies, terms, menus, and revisions. Draft-like content also requires the user’s `content:read_drafts` permission. |
| `content:write` | Create and change content, bylines, and revisions. It also grants `taxonomies:manage` and `menus:manage` for compatibility with existing tokens. |
| `media:read` | Read media records. |
| `media:write` | Upload, register, update, and delete media. |
| `schema:read` | Read collections and fields. |
| `schema:write` | Create, update, and delete collections and fields. |
| `taxonomies:manage` | Create, update, and delete taxonomy definitions and terms. |
| `menus:manage` | Create, update, and delete menus and menu items. |
| `settings:read` | Read site settings. |
| `settings:manage` | Update site settings. |
| `mcp:tools` | Call MCP tools exposed by any enabled plugin. |
| `mcp:tools:<pluginId>` | Call MCP tools exposed by one enabled plugin. |
| `transfer:export` | Export the whole site as a [site package](/guides/site-transfer/) and download it. |
| `transfer:analyze` | Upload a site package and analyze it for import. |
| `transfer:execute` | Start, advance, cancel, and abandon a site import. |
| `admin` | Call every core tool, including the site transfer tools. Plugin tools still require `mcp:tools` or the plugin-specific scope. |


The `admin` scope includes `transfer:export`, `transfer:analyze`, and `transfer:execute`. Each transfer scope grants only its own actions and requires the administrator role. To let a client, such as an agent, analyze a site package without exporting or importing, grant `transfer:analyze` instead of `admin`.
The authorization-code consent page lets the user remove requested scopes. EmDash also intersects the request with the client’s registered scopes and the user’s role, and refuses an empty grant.
### Role requirements <a id="role-requirements"></a>
[Section titled “Role requirements”](#role-requirements)

The following table shows the minimum role for the broad capability. Ownership checks can require a higher role when a user acts on another user’s content.
```mermaid
block-beta
columns 2
  h_0["<b>Capability</b>"]
  h_1["<b>Minimum role</b>"]
  c_0_0["Read published content, media, taxonomies, terms, and menus"]
  c_0_1["Subscriber"]
  c_1_0["Read drafts, scheduled content, trash, comparisons, and revisions"]
  c_1_1["Contributor"]
  c_2_0["Read, start, and reply to editorial comment threads"]
  c_2_1["Contributor"]
  c_3_0["Create content, edit owned drafts, or upload media"]
  c_3_1["Contributor"]
  c_4_0["Edit owned published or scheduled content, publish owned content, or register media"]
  c_4_1["Author"]
  c_5_0["Manage bylines, taxonomies, menus, or all users’ content"]
  c_5_1["Editor"]
  c_6_0["Read schemas or settings"]
  c_6_1["Editor"]
  c_7_0["Change schemas or settings, permanently delete content, or repair media usage"]
  c_7_1["Admin"]
  c_8_0["Export or import the whole site"]
  c_8_1["Admin"]
```

| Capability | Minimum role |
|---|---|
| Read published content, media, taxonomies, terms, and menus | Subscriber |
| Read drafts, scheduled content, trash, comparisons, and revisions | Contributor |
| Read, start, and reply to editorial comment threads | Contributor |
| Create content, edit owned drafts, or upload media | Contributor |
| Edit owned published or scheduled content, publish owned content, or register media | Author |
| Manage bylines, taxonomies, menus, or all users’ content | Editor |
| Read schemas or settings | Editor |
| Change schemas or settings, permanently delete content, or repair media usage | Admin |
| Export or import the whole site | Admin |


See [user roles](/guides/authentication/#user-roles) for the complete role definitions.
## Transport <a id="transport"></a>
[Section titled “Transport”](#transport)

The server uses stateless Streamable HTTP. Each request is independent; the server does not keep an MCP session or a Server-Sent Events connection.
```mermaid
block-beta
columns 3
  h_0["<b>Method</b>"]
  h_1["<b>Endpoint</b>"]
  h_2["<b>Behavior</b>"]
  c_0_0["`POST`"]
  c_0_1["`/_emdash/api/mcp`"]
  c_0_2["Accepts JSON-RPC initialization, tool listing, and tool calls."]
  c_1_0["`GET`"]
  c_1_1["`/_emdash/api/mcp`"]
  c_1_2["Returns `` 405 Method Not Allowed ``."]
  c_2_0["`DELETE`"]
  c_2_1["`/_emdash/api/mcp`"]
  c_2_2["Returns `` 405 Method Not Allowed ``."]
```

| Method | Endpoint | Behavior |
|---|---|---|
| `POST` | `/_emdash/api/mcp` | Accepts JSON-RPC initialization, tool listing, and tool calls. |
| `GET` | `/_emdash/api/mcp` | Returns `` 405 Method Not Allowed ``. |
| `DELETE` | `/_emdash/api/mcp` | Returns `` 405 Method Not Allowed ``. |


Responses use [JSON-RPC 2.0](https://www.jsonrpc.org/specification). Call `tools/list` to obtain the current input schemas and MCP annotations before constructing a tool request.
## Tool inventory <a id="tool-inventory"></a>
[Section titled “Tool inventory”](#tool-inventory)

The following inventory matches the static tools returned by `tools/list`. The registered title is included because clients may display it instead of the tool name.
### Content tools <a id="content-tools"></a>
[Section titled “Content tools”](#content-tools)

```mermaid
block-beta
columns 3
  h_0["<b>Tool</b>"]
  h_1["<b>Registered title</b>"]
  h_2["<b>Required scope</b>"]
  c_0_0["`content_list`"]
  c_0_1["List Content"]
  c_0_2["`content:read`"]
  c_1_0["`content_get`"]
  c_1_1["Get Content"]
  c_1_2["`content:read`"]
  c_2_0["`content_create`"]
  c_2_1["Create Content"]
  c_2_2["`content:write`"]
  c_3_0["`content_update`"]
  c_3_1["Update Content"]
  c_3_2["`content:write`"]
  c_4_0["`content_delete`"]
  c_4_1["Delete Content (Trash)"]
  c_4_2["`content:write`"]
  c_5_0["`content_restore`"]
  c_5_1["Restore Content"]
  c_5_2["`content:write`"]
  c_6_0["`content_permanent_delete`"]
  c_6_1["Permanently Delete Content"]
  c_6_2["`content:write`"]
  c_7_0["`content_publish`"]
  c_7_1["Publish Content"]
  c_7_2["`content:write`"]
  c_8_0["`content_unpublish`"]
  c_8_1["Unpublish Content"]
  c_8_2["`content:write`"]
  c_9_0["`content_schedule`"]
  c_9_1["Schedule Content"]
  c_9_2["`content:write`"]
  c_10_0["`content_unschedule`"]
  c_10_1["Cancel Scheduled Publication"]
  c_10_2["`content:write`"]
  c_11_0["`content_compare`"]
  c_11_1["Compare Live vs Draft"]
  c_11_2["`content:read`"]
  c_12_0["`content_discard_draft`"]
  c_12_1["Discard Draft"]
  c_12_2["`content:write`"]
  c_13_0["`content_list_trashed`"]
  c_13_1["List Trashed Content"]
  c_13_2["`content:read`"]
  c_14_0["`content_duplicate`"]
  c_14_1["Duplicate Content"]
  c_14_2["`content:write`"]
  c_15_0["`content_translations`"]
  c_15_1["Get Content Translations"]
  c_15_2["`content:read`"]
```

| Tool | Registered title | Required scope |
|---|---|---|
| `content_list` | List Content | `content:read` |
| `content_get` | Get Content | `content:read` |
| `content_create` | Create Content | `content:write` |
| `content_update` | Update Content | `content:write` |
| `content_delete` | Delete Content (Trash) | `content:write` |
| `content_restore` | Restore Content | `content:write` |
| `content_permanent_delete` | Permanently Delete Content | `content:write` |
| `content_publish` | Publish Content | `content:write` |
| `content_unpublish` | Unpublish Content | `content:write` |
| `content_schedule` | Schedule Content | `content:write` |
| `content_unschedule` | Cancel Scheduled Publication | `content:write` |
| `content_compare` | Compare Live vs Draft | `content:read` |
| `content_discard_draft` | Discard Draft | `content:write` |
| `content_list_trashed` | List Trashed Content | `content:read` |
| `content_duplicate` | Duplicate Content | `content:write` |
| `content_translations` | Get Content Translations | `content:read` |


### Byline tools <a id="byline-tools"></a>
[Section titled “Byline tools”](#byline-tools)

```mermaid
block-beta
columns 3
  h_0["<b>Tool</b>"]
  h_1["<b>Registered title</b>"]
  h_2["<b>Required scope</b>"]
  c_0_0["`byline_list`"]
  c_0_1["List Bylines"]
  c_0_2["`content:read`"]
  c_1_0["`byline_get`"]
  c_1_1["Get Byline"]
  c_1_2["`content:read`"]
  c_2_0["`byline_create`"]
  c_2_1["Create Byline"]
  c_2_2["`content:write`"]
  c_3_0["`byline_update`"]
  c_3_1["Update Byline"]
  c_3_2["`content:write`"]
  c_4_0["`byline_delete`"]
  c_4_1["Delete Byline"]
  c_4_2["`content:write`"]
  c_5_0["`byline_translations`"]
  c_5_1["List Byline Translations"]
  c_5_2["`content:read`"]
```

| Tool | Registered title | Required scope |
|---|---|---|
| `byline_list` | List Bylines | `content:read` |
| `byline_get` | Get Byline | `content:read` |
| `byline_create` | Create Byline | `content:write` |
| `byline_update` | Update Byline | `content:write` |
| `byline_delete` | Delete Byline | `content:write` |
| `byline_translations` | List Byline Translations | `content:read` |


### Schema tools <a id="schema-tools"></a>
[Section titled “Schema tools”](#schema-tools)

```mermaid
block-beta
columns 3
  h_0["<b>Tool</b>"]
  h_1["<b>Registered title</b>"]
  h_2["<b>Required scope</b>"]
  c_0_0["`schema_list_collections`"]
  c_0_1["List Collections"]
  c_0_2["`schema:read`"]
  c_1_0["`schema_get_collection`"]
  c_1_1["Get Collection Schema"]
  c_1_2["`schema:read`"]
  c_2_0["`schema_list_block_types`"]
  c_2_1["List Block Types"]
  c_2_2["`schema:read`"]
  c_3_0["`schema_get_block_type`"]
  c_3_1["Get Block Type"]
  c_3_2["`schema:read`"]
  c_4_0["`schema_create_block_type`"]
  c_4_1["Create Block Type"]
  c_4_2["`schema:write`"]
  c_5_0["`schema_update_block_type`"]
  c_5_1["Update Block Type"]
  c_5_2["`schema:write`"]
  c_6_0["`schema_activate_block_type_version`"]
  c_6_1["Activate Block Type Version"]
  c_6_2["`schema:write`"]
  c_7_0["`schema_create_collection`"]
  c_7_1["Create Collection"]
  c_7_2["`schema:write`"]
  c_8_0["`schema_delete_collection`"]
  c_8_1["Delete Collection"]
  c_8_2["`schema:write`"]
  c_9_0["`schema_update_collection`"]
  c_9_1["Update Collection"]
  c_9_2["`schema:write`"]
  c_10_0["`schema_create_field`"]
  c_10_1["Add Field to Collection"]
  c_10_2["`schema:write`"]
  c_11_0["`schema_delete_field`"]
  c_11_1["Remove Field from Collection"]
  c_11_2["`schema:write`"]
  c_12_0["`schema_update_field`"]
  c_12_1["Update Field"]
  c_12_2["`schema:write`"]
  c_13_0["`schema_reorder_fields`"]
  c_13_1["Reorder Fields"]
  c_13_2["`schema:write`"]
```

| Tool | Registered title | Required scope |
|---|---|---|
| `schema_list_collections` | List Collections | `schema:read` |
| `schema_get_collection` | Get Collection Schema | `schema:read` |
| `schema_list_block_types` | List Block Types | `schema:read` |
| `schema_get_block_type` | Get Block Type | `schema:read` |
| `schema_create_block_type` | Create Block Type | `schema:write` |
| `schema_update_block_type` | Update Block Type | `schema:write` |
| `schema_activate_block_type_version` | Activate Block Type Version | `schema:write` |
| `schema_create_collection` | Create Collection | `schema:write` |
| `schema_delete_collection` | Delete Collection | `schema:write` |
| `schema_update_collection` | Update Collection | `schema:write` |
| `schema_create_field` | Add Field to Collection | `schema:write` |
| `schema_delete_field` | Remove Field from Collection | `schema:write` |
| `schema_update_field` | Update Field | `schema:write` |
| `schema_reorder_fields` | Reorder Fields | `schema:write` |


`schema_create_field` accepts the REST field-creation settings, including `url` and
`repeater` types, `widget`, `options`, and `sortOrder`. Define repeater sub-fields
in `validation.subFields`. For example, call it with:
```json
{  "collection": "posts",  "slug": "reader_url",  "label": "Reader URL",  "type": "url",  "sortOrder": 0}
```

For reference fields, set `validation.targetCollection` to create a relation, or
`validation.relation` to bind an existing relation. The older
`options.collection` target setting is also accepted.
Call `schema_reorder_fields` with a `collection` slug and a `fieldSlugs` array in
the desired editor order to reorder fields in one call.
`schema_update_collection` accepts `admin`, `hidden`, and `sortOrder` along with
the other collection settings. Pass `` admin: { "quickCreate": false, "listColumns": ["title"] } `` to configure quick create and the admin list columns. Providing
`admin` replaces the current admin configuration; omit it to preserve that
configuration. Set collection `sortOrder` to `null` to restore alphabetical sidebar
ordering. Field `sortOrder` must be a non-negative integer.
### Media tools <a id="media-tools"></a>
[Section titled “Media tools”](#media-tools)

```mermaid
block-beta
columns 3
  h_0["<b>Tool</b>"]
  h_1["<b>Registered title</b>"]
  h_2["<b>Required scope</b>"]
  c_0_0["`media_list`"]
  c_0_1["List Media"]
  c_0_2["`media:read`"]
  c_1_0["`media_create`"]
  c_1_1["Confirm Signed Media Upload"]
  c_1_2["`media:write`"]
  c_2_0["`media_upload`"]
  c_2_1["Upload Media"]
  c_2_2["`media:write`"]
  c_3_0["`media_get`"]
  c_3_1["Get Media Item"]
  c_3_2["`media:read`"]
  c_4_0["`media_update`"]
  c_4_1["Update Media Metadata"]
  c_4_2["`media:write`"]
  c_5_0["`media_delete`"]
  c_5_1["Delete Media"]
  c_5_2["`media:write`"]
  c_6_0["`media_usage_repair`"]
  c_6_1["Repair Media Usage Index"]
  c_6_2["`admin`"]
```

| Tool | Registered title | Required scope |
|---|---|---|
| `media_list` | List Media | `media:read` |
| `media_create` | Confirm Signed Media Upload | `media:write` |
| `media_upload` | Upload Media | `media:write` |
| `media_get` | Get Media Item | `media:read` |
| `media_update` | Update Media Metadata | `media:write` |
| `media_delete` | Delete Media | `media:write` |
| `media_usage_repair` | Repair Media Usage Index | `admin` |


### Search tool <a id="search-tool"></a>
[Section titled “Search tool”](#search-tool)

```mermaid
block-beta
columns 3
  h_0["<b>Tool</b>"]
  h_1["<b>Registered title</b>"]
  h_2["<b>Required scope</b>"]
  c_0_0["`search`"]
  c_0_1["Search Content"]
  c_0_2["`content:read`"]
```

| Tool | Registered title | Required scope |
|---|---|---|
| `search` | Search Content | `content:read` |


### Taxonomy tools <a id="taxonomy-tools"></a>
[Section titled “Taxonomy tools”](#taxonomy-tools)

```mermaid
block-beta
columns 3
  h_0["<b>Tool</b>"]
  h_1["<b>Registered title</b>"]
  h_2["<b>Required scope</b>"]
  c_0_0["`taxonomy_list`"]
  c_0_1["List Taxonomies"]
  c_0_2["`content:read`"]
  c_1_0["`taxonomy_get`"]
  c_1_1["Get Taxonomy Definition"]
  c_1_2["`content:read`"]
  c_2_0["`taxonomy_create`"]
  c_2_1["Create Taxonomy Definition"]
  c_2_2["`taxonomies:manage`"]
  c_3_0["`taxonomy_update`"]
  c_3_1["Update Taxonomy Definition"]
  c_3_2["`taxonomies:manage`"]
  c_4_0["`taxonomy_delete`"]
  c_4_1["Delete Taxonomy Definition"]
  c_4_2["`taxonomies:manage`"]
  c_5_0["`taxonomy_list_terms`"]
  c_5_1["List Taxonomy Terms"]
  c_5_2["`content:read`"]
  c_6_0["`taxonomy_create_term`"]
  c_6_1["Create Taxonomy Term"]
  c_6_2["`taxonomies:manage`"]
  c_7_0["`taxonomy_update_term`"]
  c_7_1["Update Taxonomy Term"]
  c_7_2["`taxonomies:manage`"]
  c_8_0["`taxonomy_delete_term`"]
  c_8_1["Delete Taxonomy Term"]
  c_8_2["`taxonomies:manage`"]
  c_9_0["`taxonomy_term_translations`"]
  c_9_1["List Term Translations"]
  c_9_2["`content:read`"]
```

| Tool | Registered title | Required scope |
|---|---|---|
| `taxonomy_list` | List Taxonomies | `content:read` |
| `taxonomy_get` | Get Taxonomy Definition | `content:read` |
| `taxonomy_create` | Create Taxonomy Definition | `taxonomies:manage` |
| `taxonomy_update` | Update Taxonomy Definition | `taxonomies:manage` |
| `taxonomy_delete` | Delete Taxonomy Definition | `taxonomies:manage` |
| `taxonomy_list_terms` | List Taxonomy Terms | `content:read` |
| `taxonomy_create_term` | Create Taxonomy Term | `taxonomies:manage` |
| `taxonomy_update_term` | Update Taxonomy Term | `taxonomies:manage` |
| `taxonomy_delete_term` | Delete Taxonomy Term | `taxonomies:manage` |
| `taxonomy_term_translations` | List Term Translations | `content:read` |


### Menu tools <a id="menu-tools"></a>
[Section titled “Menu tools”](#menu-tools)

```mermaid
block-beta
columns 3
  h_0["<b>Tool</b>"]
  h_1["<b>Registered title</b>"]
  h_2["<b>Required scope</b>"]
  c_0_0["`menu_list`"]
  c_0_1["List Menus"]
  c_0_2["`content:read`"]
  c_1_0["`menu_get`"]
  c_1_1["Get Menu with Items"]
  c_1_2["`content:read`"]
  c_2_0["`menu_translations`"]
  c_2_1["List Menu Translations"]
  c_2_2["`content:read`"]
  c_3_0["`menu_create`"]
  c_3_1["Create Menu"]
  c_3_2["`menus:manage`"]
  c_4_0["`menu_update`"]
  c_4_1["Update Menu"]
  c_4_2["`menus:manage`"]
  c_5_0["`menu_delete`"]
  c_5_1["Delete Menu"]
  c_5_2["`menus:manage`"]
  c_6_0["`menu_set_items`"]
  c_6_1["Set Menu Items"]
  c_6_2["`menus:manage`"]
```

| Tool | Registered title | Required scope |
|---|---|---|
| `menu_list` | List Menus | `content:read` |
| `menu_get` | Get Menu with Items | `content:read` |
| `menu_translations` | List Menu Translations | `content:read` |
| `menu_create` | Create Menu | `menus:manage` |
| `menu_update` | Update Menu | `menus:manage` |
| `menu_delete` | Delete Menu | `menus:manage` |
| `menu_set_items` | Set Menu Items | `menus:manage` |


### Revision tools <a id="revision-tools"></a>
[Section titled “Revision tools”](#revision-tools)

```mermaid
block-beta
columns 3
  h_0["<b>Tool</b>"]
  h_1["<b>Registered title</b>"]
  h_2["<b>Required scope</b>"]
  c_0_0["`revision_list`"]
  c_0_1["List Revisions"]
  c_0_2["`content:read`"]
  c_1_0["`revision_restore`"]
  c_1_1["Restore Revision"]
  c_1_2["`content:write`"]
```

| Tool | Registered title | Required scope |
|---|---|---|
| `revision_list` | List Revisions | `content:read` |
| `revision_restore` | Restore Revision | `content:write` |


### Editorial comment tools <a id="editorial-comment-tools"></a>
[Section titled “Editorial comment tools”](#editorial-comment-tools)

```mermaid
block-beta
columns 3
  h_0["<b>Tool</b>"]
  h_1["<b>Registered title</b>"]
  h_2["<b>Required scope</b>"]
  c_0_0["`editorial_thread_list`"]
  c_0_1["List Editorial Threads"]
  c_0_2["`content:read`"]
  c_1_0["`editorial_mentionable_list`"]
  c_1_1["List People to Mention"]
  c_1_2["`content:read`"]
  c_2_0["`editorial_thread_create`"]
  c_2_1["Start Editorial Thread"]
  c_2_2["`content:write`"]
  c_3_0["`editorial_comment_create`"]
  c_3_1["Reply to Editorial Thread"]
  c_3_2["`content:write`"]
  c_4_0["`editorial_thread_resolve`"]
  c_4_1["Resolve Editorial Thread"]
  c_4_2["`content:write`"]
```

| Tool | Registered title | Required scope |
|---|---|---|
| `editorial_thread_list` | List Editorial Threads | `content:read` |
| `editorial_mentionable_list` | List People to Mention | `content:read` |
| `editorial_thread_create` | Start Editorial Thread | `content:write` |
| `editorial_comment_create` | Reply to Editorial Thread | `content:write` |
| `editorial_thread_resolve` | Resolve Editorial Thread | `content:write` |


### Settings tools <a id="settings-tools"></a>
[Section titled “Settings tools”](#settings-tools)

```mermaid
block-beta
columns 3
  h_0["<b>Tool</b>"]
  h_1["<b>Registered title</b>"]
  h_2["<b>Required scope</b>"]
  c_0_0["`settings_get`"]
  c_0_1["Get Site Settings"]
  c_0_2["`settings:read`"]
  c_1_0["`settings_update`"]
  c_1_1["Update Site Settings"]
  c_1_2["`settings:manage`"]
```

| Tool | Registered title | Required scope |
|---|---|---|
| `settings_get` | Get Site Settings | `settings:read` |
| `settings_update` | Update Site Settings | `settings:manage` |


### Site transfer tools <a id="site-transfer-tools"></a>
[Section titled “Site transfer tools”](#site-transfer-tools)

`transfer:*` means any one of `transfer:export`, `transfer:analyze`, or `transfer:execute`. The `admin` scope satisfies every requirement in this table.
```mermaid
block-beta
columns 3
  h_0["<b>Tool</b>"]
  h_1["<b>Registered title</b>"]
  h_2["<b>Required scope</b>"]
  c_0_0["`site_transfer_capabilities`"]
  c_0_1["Get Site Transfer Capabilities"]
  c_0_2["`transfer:*`"]
  c_1_0["`site_export_start`"]
  c_1_1["Start Site Export"]
  c_1_2["`transfer:export`"]
  c_2_0["`site_export_status`"]
  c_2_1["Get Site Export Status"]
  c_2_2["`transfer:export`"]
  c_3_0["`site_import_analyze`"]
  c_3_1["Analyze Site Import"]
  c_3_2["`transfer:analyze`"]
  c_4_0["`site_import_start`"]
  c_4_1["Start Site Import"]
  c_4_2["`transfer:execute`"]
  c_5_0["`site_import_status`"]
  c_5_1["Get Site Import Status"]
  c_5_2["`transfer:*`"]
  c_6_0["`site_import_resume`"]
  c_6_1["Resume Site Import"]
  c_6_2["`transfer:execute`"]
  c_7_0["`site_import_receipt`"]
  c_7_1["Get Site Import Receipt"]
  c_7_2["`transfer:*`"]
```

| Tool | Registered title | Required scope |
|---|---|---|
| `site_transfer_capabilities` | Get Site Transfer Capabilities | `transfer:*` |
| `site_export_start` | Start Site Export | `transfer:export` |
| `site_export_status` | Get Site Export Status | `transfer:export` |
| `site_import_analyze` | Analyze Site Import | `transfer:analyze` |
| `site_import_start` | Start Site Import | `transfer:execute` |
| `site_import_status` | Get Site Import Status | `transfer:*` |
| `site_import_resume` | Resume Site Import | `transfer:execute` |
| `site_import_receipt` | Get Site Import Receipt | `transfer:*` |


`site_export_start` and `site_import_start` also accept a token without the scope when an admin approves the request. For the operation an approved request starts, `site_export_status`, `site_import_status`, `site_import_resume`, and `site_import_receipt` then accept the same token without the scope.
## Use the tool schemas <a id="use-the-tool-schemas"></a>
[Section titled “Use the tool schemas”](#use-the-tool-schemas)

`tools/list` returns each tool’s description, JSON input schema, and annotations. Read that metadata before constructing a call so your client uses the fields, allowed values, and limits supported by the installed EmDash version.
For example, a client updating an article first calls `content_get` and keeps the returned `_rev`. It can then send this JSON-RPC request:
```json
{  "jsonrpc": "2.0",  "id": 2,  "method": "tools/call",  "params": {    "name": "content_update",    "arguments": {      "collection": "articles",      "id": "01JARTICLE0000000000000000",      "data": { "title": "Updated title" },      "_rev": "opaque-revision-token"    }  }}
```

The result is returned as JSON text in the first content block. A tool with an output schema may also return the same value in `structuredContent`.
## Content lifecycle and bylines <a id="content-lifecycle-and-bylines"></a>
[Section titled “Content lifecycle and bylines”](#content-lifecycle-and-bylines)

The [content lifecycle reference](/reference/content-lifecycle/) defines the state, revision,
permission, conflict, and hook behavior shared by MCP, REST, the CLI, and the admin panel.
`content_get` returns an opaque `_rev` value to callers with `content:read_drafts`; other callers cannot edit content and do not receive it. Pass it to `content_update`, `content_publish`, `content_unpublish`, `content_schedule`, or `content_discard_draft`. A stale value returns a conflict, so read the item again before retrying.
`content_update` is a partial update: omitted fields keep their current values. Updating a published item stages a draft while the live version remains unchanged. Use `content_compare` to review the live and draft values, then call `content_publish` to make the draft live or `content_discard_draft` to remove it. `content_delete` moves an item to trash; only `content_permanent_delete` removes a trashed item permanently.
Bylines are reusable author or contributor credits. `byline_create` can create a guest credit or link a byline to a CMS user. A user can have only one byline per locale. A translation created with `translationOf` keeps the source byline’s user unless you pass `userId`; pass `null` to leave the translation unlinked. Pass the returned byline ID in the `bylines` input accepted by `content_create` and `content_update`. Deleting a byline removes that credit from content and clears it as the primary byline.
While another user holds an entry’s [edit lock](/reference/rest-api/#entry-edit-lock) because they have it open in the admin, `content_update`, `content_delete`, `content_publish`, `content_unpublish`, `content_schedule`, `content_unschedule`, `content_discard_draft` and `revision_restore` fail with `ENTRY_LOCKED`, and the error names the holder. Reading the item again does not clear the refusal. Pass `` overrideLock: true `` to write anyway.
Content tools that take an ID also accept a slug. `content_get`, `content_update`, `content_delete`, `content_restore`, `content_permanent_delete`, `content_publish`, `content_unpublish`, `content_schedule`, `content_unschedule` and `content_discard_draft` take an optional `locale` for the slug lookup. Without it, `content_get` returns the default locale’s entry, or the entry with the lowest locale code when the default locale has none. The tools that change content fail with `AMBIGUOUS_LOCALE` when the slug exists in more than one locale; pass `locale` or the entry’s ID.
While people [co-edit an entry](/guides/working-with-content/#edit-with-other-people) in the admin, the entry has no edit lock, and these writes appear in their editors. Their saves change `_rev` every few seconds, so a write that sends `_rev` conflicts more often. `content_publish`, `content_unpublish`, `content_schedule` and `content_discard_draft` also conflict while the editors hold edits that aren’t saved yet.
## Editorial comments <a id="editorial-comments"></a>
[Section titled “Editorial comments”](#editorial-comments)

Editorial comment threads are private review notes on an entry, separate from the public comments visitors post. `editorial_thread_list` returns an entry’s threads with all of their comments, open threads by default.
`editorial_thread_create` starts a thread on the whole entry, or on a field when you pass `field`. To comment on specific text, pass `field` and `quote`, where `field` is a rich text (`portableText`) field. The tool looks for the quote in the entry’s current draft and fails with `VALIDATION_ERROR` when the quote isn’t there. It also fails when the quote is in a block without a `_key`, which Portable Text written through the API or a seed can lack until the entry is saved in the admin, and when the quote appears more than once; pass `prefix` or `suffix`, the text just before or after the quote, to choose one. Passing `prefix` or `suffix` without `quote` fails with `VALIDATION_ERROR`.
Mention a user in a comment body with `<@USER_ID>`. To find a user’s ID, call `editorial_mentionable_list` with part of their display name as `query`; it returns up to 10 users who can take part in threads, without email addresses. Text such as `@Ada` mentions nobody. Mentioning a user who can’t take part in threads fails with `VALIDATION_ERROR`. When the site has an email provider, a new comment emails mentioned users and the thread’s earlier participants.
`editorial_thread_resolve` resolves a thread, or reopens it with `` status: "open" ``. Editors can resolve any thread. Other users can resolve threads they started, and Authors can resolve threads on entries they own. Replying to a resolved thread reopens it.
## Translations <a id="translations"></a>
[Section titled “Translations”](#translations)

Content, byline, taxonomy term, and menu translation tools return every locale variant in the relevant translation group. Use the creation tool’s `translationOf` input when its schema provides one; `tools/list` is authoritative for the required fields.
`content_translations` accepts a collection and content ID or slug. The byline, taxonomy-term, and menu translation tools accept either one record’s ID or the shared translation-group ID. A user without draft access sees only published content translations.
## Schemas, media, taxonomies, and menus <a id="schemas-media-taxonomies-and-menus"></a>
[Section titled “Schemas, media, taxonomies, and menus”](#schemas-media-taxonomies-and-menus)

Schema tools change the database structure. Use `schema_get_collection` before creating content or changing fields; it returns the available field names, types, constraints, and validation rules. Collection and field deletion remove stored content or field values and cannot be undone.
Use `media_upload` to send base64-encoded bytes. Uploads are subject to the configured size and MIME-type limits, and identical bytes may return an existing media item with `` deduplicated: true ``.
`media_create` confirms a pending upload created through `` POST /_emdash/api/media/upload-url ``. Upload the file with the returned signed URL, then call `media_create` from the same user account with the returned `storageKey`. The tool checks that the stored file exists and matches the size supplied when the upload URL was requested before making it available in the media library. The confirmed file is stored under a new key, so use the `storageKey` and `url` of the media item that `media_create` returns, not the key from the upload URL response.
Taxonomy definitions describe the classification and the collections it applies to; terms are the individual values assigned to content. Hierarchical terms can use `parentId`, but a parent must belong to the same taxonomy and cannot create a cycle. Creating or updating a term with `parentId` in a non-hierarchical taxonomy returns `VALIDATION_ERROR`. A term with children must have those children removed or moved before deletion.
`menu_set_items` replaces a menu’s complete item list in one atomic operation. The array order becomes the menu order. A nested item’s `parentIndex` points to an earlier item in the same array, so place every parent before its children.
`media_usage_repair` can process one collection or every collection and may run for a long time on a large site. Its `complete`, `partial`, `failed`, and `stale` statuses are successful tool responses. Inspect the returned status and counts instead of relying on `isError`; authentication, validation, and unexpected execution failures set `` isError: true ``.
## Site transfer <a id="site-transfer"></a>
[Section titled “Site transfer”](#site-transfer)

The `site_*` tools export a whole site as a [site package](/guides/site-transfer/) and import a package into an empty site. They start and drive operations and return bounded summaries. They never carry package bytes, media, record contents, principal email addresses, or download URLs. Download an export, and upload a package for import, with the [CLI](/reference/cli/#emdash-site) or the [REST API](/guides/site-transfer/#import-with-the-rest-api), then refer to the operation by its ID.
Every transfer tool requires the Admin role. The role is checked before the scope, so a non-admin caller receives `INSUFFICIENT_PERMISSIONS` and no approval request is created.
### Export <a id="export"></a>
[Section titled “Export”](#export)

`site_export_start` accepts `comments` (default `true`) and returns the new operation. `site_export_status` runs one bounded export step on each call and reports the operation and `nextRequestInMs`. Call it again after that delay until `nextRequestInMs` is `null`. Pass `` advance: false `` to read the status without running a step. Once the export is complete, the result also includes `totals`: record counts by kind, media count and bytes, and package file count and bytes.
### Import <a id="import"></a>
[Section titled “Import”](#import)

Upload the package first. The CLI’s `` emdash site import <file> --analyze `` uploads and analyzes it and prints the operation ID.
`site_import_analyze` runs one bounded analysis step per call. Repeat it until `nextRequestInMs` is `null`; the result then includes a plan summary with `packageDigest`, `planDigest`, `executable`, counts, sizes, principals, decisions, transformations, warnings, and blockers. Each transformation is listed as its `code`, the record `kind` when it has one, and a `count`, without the IDs or values it applies to. Principals, warnings, and blockers list at most 50 items each, with the full count in `total`. Principals are listed without email addresses, with the suggested and currently mapped target user IDs. Pass `decisions` to map principals to target user IDs (or `null`) and to choose the package or target title and tagline. Each change produces a new `planDigest`.
`site_import_start` takes the operation ID and the `packageDigest` and `planDigest` of the latest plan. The plan must have no blockers. The tool has `` destructiveHint: true ``: once started, the import writes to the site and blocks other writes until it completes or an administrator abandons it. Show the user the plan and get their confirmation before calling it.
`site_import_resume` runs one bounded import step and reports the operation and `nextRequestInMs`. Call it until `nextRequestInMs` is `null`; it is safe to repeat after a disconnect. `site_import_status` reports the operation and uploaded file counts without advancing the import. `site_import_receipt` returns the complete receipt, including `receiptDigest`, once the import is complete.
While an import is executing, and after it fails or is cancelled until it is abandoned, every other tool that can write fails with `TRANSFER_IMPORT_IN_PROGRESS`. This includes plugin tools. Tools annotated `` readOnlyHint: true `` and the eight `site_*` tools keep working, and `initialize` and `tools/list` are never blocked. During media usage activation, write tools fail with `MEDIA_USAGE_ACTIVATION_IN_PROGRESS` in the same way.
Operation summaries include `id`, `kind`, `state`, `stage`, `progress`, `packageDigest`, `planDigest`, `error` (`` { code } `` or `null`), and timestamps. `progress` is `` { done, total } `` steps, plus `records`, the records an export has written so far, and `bytesDone` and `bytesTotal`, once they are known. The MCP tools cannot cancel or abandon an import; use the [REST API](/guides/site-transfer/#cancel-an-import).
### Approvals <a id="approvals"></a>
[Section titled “Approvals”](#approvals)

A token with `admin` or the needed transfer scope never asks for approval. For a token without either, such as an agent granted only `transfer:analyze`, `site_export_start` and `site_import_start` run when an administrator approves the request:
1. The first call without the scope creates a pending approval request and fails with `TRANSFER_APPROVAL_REQUIRED`. The message text and `_meta.details` carry the `approvalId` and its `expiresAt`. Calling again with the same arguments and no `approvalId` returns the same open request.
2. An administrator approves the request under **Approval requests** in **Settings → Transfer**, or with the session-only approval endpoint of the [REST API](/reference/rest-api/#site-transfer). API tokens cannot approve requests.
3. The client repeats the call with the same arguments and the `approvalId`. The approval is used up when that call starts the operation. If the operation fails to start, the client can retry with the same `approvalId` until it expires.

A request is bound to the user, the token, the action, and the exact arguments: the export options, or the import operation ID and both digests. A pending request expires 15 minutes after it is made, and an approved one 15 minutes after approval. A call with different arguments or another token, or with a denied, expired, or used approval, fails with `TRANSFER_APPROVAL_INVALID`.
`site_import_start` checks the digests, the operation state, and the plan’s blockers before it creates a request, so an administrator is only asked to approve an import that can run. An approval needs a token ID, so a caller without one receives `INSUFFICIENT_SCOPE`.
After an approved call starts an operation, the same user and token can call `site_export_status`, or `site_import_status`, `site_import_resume`, and `site_import_receipt`, for that operation without the scope.
## Plugin tools <a id="plugin-tools"></a>
[Section titled “Plugin tools”](#plugin-tools)

An administrator must enable each plugin’s MCP surface. Enabled tools appear in `tools/list` with an MCP-safe plugin prefix followed by `__<localName>` (for example, `@acme/calendar` and `createEvent` become `acme__calendar__createEvent`) and require `mcp:tools` or `mcp:tools:<pluginId>` for token-authenticated calls. EmDash also checks the permission declared by the plugin route and records the plugin, tool, route, and actor in the audit log.
Scoped IDs with ambiguous separators include a short hash before the local tool name. Use `tools/list` to discover generated names. If two tools generate the same name, EmDash keeps the first and logs a warning for the skipped tool.
Because plugin tools are installation-specific, they are not part of the static inventory above.
## OAuth discovery <a id="oauth-discovery"></a>
[Section titled “OAuth discovery”](#oauth-discovery)

MCP clients discover the authorization server from the protected-resource metadata:
```text
GET /.well-known/oauth-protected-resource
```

The response identifies `/_emdash/api/mcp` as the protected resource and links to the authorization server. Clients then read its metadata at:
```text
GET /.well-known/oauth-authorization-server/_emdash
```

That document supplies the current authorization, token, registration, and device-authorization endpoints, supported scopes, grant types, and the `S256` PKCE method. Use the discovered values instead of hard-coding the OAuth protocol routes.
An unauthenticated MCP request returns a `401` response with the discovery URL:
```text
HTTP/1.1 401 UnauthorizedWWW-Authenticate: Bearer resource_metadata="https://example.com/.well-known/oauth-protected-resource"
```

## Errors <a id="errors"></a>
[Section titled “Errors”](#errors)

A tool failure has `` isError: true ``. The first text block starts with a stable code, and `_meta.code` repeats it for clients that read structured metadata:
```json
{  "content": [{ "type": "text", "text": "[NOT_FOUND] Collection 'articles' not found" }],  "isError": true,  "_meta": { "code": "NOT_FOUND" }}
```

A refusal from an entry’s edit lock carries the holder in `_meta.details`:
```json
{  "content": [{ "type": "text", "text": "[ENTRY_LOCKED] Ada is holding this entry" }],  "isError": true,  "_meta": {    "code": "ENTRY_LOCKED",    "details": {      "userId": "01JB...",      "userName": "Ada",      "acquiredAt": "2026-05-01T09:12:04.117Z",      "expiresAt": "2026-05-01T09:19:04.117Z"    }  }}
```

Authentication failures use codes such as `INSUFFICIENT_SCOPE` and `INSUFFICIENT_PERMISSIONS`. Transport failures use the JSON-RPC internal-error code `-32603` and do not expose the underlying exception.