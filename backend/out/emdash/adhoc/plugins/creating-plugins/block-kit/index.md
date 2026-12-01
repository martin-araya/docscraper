---
title: Block Kit | EmDash
source_url: https://docs.emdashcms.com/plugins/creating-plugins/block-kit
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:20.922752Z'
content_hash: beaf0a5b0f9a1cfaa44fc305bebddcc46c2104020c41d9fbf40fea153097df91
breadcrumbs: []
parent: null
order: 61
license: null
---

# Block Kit <a id="_top"></a>

EmDash’s Block Kit lets sandboxed plugins describe their admin UI as JSON. The host renders the blocks — no plugin-supplied JavaScript ever runs in the browser.
## How it works <a id="how-it-works"></a>
[Section titled “How it works”](#how-it-works)

1. The user navigates to a plugin’s admin page.
2. The admin sends a `page_load` interaction to the plugin’s admin route.
3. The plugin returns a `BlockResponse` containing an array of blocks.
4. The admin renders the blocks using the `BlockRenderer` component.
5. When the user interacts (clicks a button, submits a form), the admin sends the interaction back to the plugin.
6. The plugin returns new blocks, and the cycle repeats.

Add `@emdash-cms/blocks` and `zod` to the plugin when it defines a Block Kit page:
*Terminal window*

```sh
pnpm add @emdash-cms/blocks zod
```

Declare the page in the plugin manifest so the admin has a navigation entry to load:
*emdash-plugin.jsonc*

```jsonc
"admin": {  "pages": [{ "path": "/settings", "label": "Settings", "icon": "settings" }],}
```

The following `admin` route validates the interaction, renders a form on page load, and stores its values on submit:
*src/plugin.ts*

```typescript
import type { SandboxedPlugin } from "emdash/plugin";import type { BlockResponse } from "@emdash-cms/blocks";import { z } from "zod";
const interactionSchema = z.discriminatedUnion("type", [  z.object({ type: z.literal("page_load"), page: z.string() }),  z.object({    type: z.literal("block_action"),    action_id: z.string(),    block_id: z.string().optional(),    value: z.unknown().optional(),  }),  z.object({    type: z.literal("form_submit"),    action_id: z.string(),    block_id: z.string().optional(),    values: z.object({ api_url: z.url(), enabled: z.boolean() }),  }),]);
function renderSettings(): BlockResponse {  return {    blocks: [      { type: "header", text: "Save Log settings" },      {        type: "form",        block_id: "settings",        fields: [          { type: "text_input", action_id: "api_url", label: "API URL" },          { type: "toggle", action_id: "enabled", label: "Enabled", initial_value: true },        ],        submit: { label: "Save", action_id: "save" },      },    ],  };}
const plugin: SandboxedPlugin = {  routes: {    admin: {      handler: async (routeCtx, ctx) => {        const parsed = interactionSchema.safeParse(routeCtx.input);        if (!parsed.success) return { blocks: [] };        const interaction = parsed.data;
        if (interaction.type === "page_load") {          return renderSettings();        }
        if (interaction.type === "form_submit" && interaction.action_id === "save") {          await ctx.settings.set("apiUrl", interaction.values.api_url);          await ctx.settings.set("enabled", interaction.values.enabled);          return {            ...renderSettings(),            toast: { message: "Settings saved", type: "success" },          };        }
        return { blocks: [] };      },    },  },};
export default plugin;
```

The `admin` route is private by default. EmDash sends the correct CSRF header when the admin calls it. The handler still validates `routeCtx.input` because its TypeScript type is `unknown` and a caller can invoke a private plugin route outside the Block Kit page.
EmDash validates every sandboxed page and widget response before the admin renders it. An invalid block, unsafe URL, link to an undeclared plugin page, or response over the Block Kit limits fails the request instead of reaching the browser. A response can contain up to 256 KiB, 20 nested levels, 2,000 nodes, 1,000 items per array, and 64 KiB per string.
## UI locale and direction <a id="ui-locale-and-direction"></a>
[Section titled “UI locale and direction”](#ui-locale-and-direction)

Read `routeCtx.ui` when a page or widget needs to return text for the administrator’s active locale. The host derives this value from the admin locale cookie or request language and verifies the requested page or widget against the plugin manifest.
*src/plugin.ts*

```typescript
import type { SandboxedPlugin } from "emdash/plugin";
const plugin: SandboxedPlugin = {  routes: {    admin: {      handler: async (routeCtx) => {        if (!routeCtx.ui) return { blocks: [] };
        const heading = routeCtx.ui.locale === "ar" ? "حالة المحتوى" : "Content status";        return {          blocks: [{ type: "header", text: heading }],        };      },    },  },};
export default plugin;
```

`routeCtx.ui` contains the surface, locale, and text direction. The admin locale is separate from `ctx.site.locale`, which describes the site’s default content locale. Manifest labels remain static strings.
## Navigation links <a id="navigation-links"></a>
[Section titled “Navigation links”](#navigation-links)

Use a `link` element to navigate without dispatching a Block Kit action. EmDash constructs internal URLs from structured targets, so plugins do not need to know admin route paths.
*src/plugin.ts*

```typescript
return {  blocks: [    {      type: "actions",      elements: [        {          type: "link",          label: "Edit article",          target: { kind: "content", collection: "posts", id: "01K5POSTEXAMPLE", locale: "en" },          appearance: "primary",        },        {          type: "link",          label: "Plugin settings",          target: { kind: "plugin-settings" },        },      ],    },  ],};
```

The available targets are:
- `content`, with a collection, saved entry ID, and optional content locale;
- `plugin-page`, with a path declared by the same plugin;
- `plugin-settings`; and
- `external`, with an absolute HTTP, HTTPS, or `mailto:` URL.

External links open in a new tab with `` noopener noreferrer ``. Link elements do not accept `action_id` and cannot appear as form fields. Use a button when the interaction must call the plugin route.
Block images use the same browser-resource policy. Root-relative image URLs are allowed. An external image must use HTTPS and its hostname must appear in the plugin’s `allowedHosts`. A plugin with `network:request:unrestricted` can load an HTTPS image from any hostname. Other external images cause the complete Block Kit response to be rejected.
## Row actions in tables <a id="row-actions-in-tables"></a>
[Section titled “Row actions in tables”](#row-actions-in-tables)

Set a table column’s `format` to `element` to place a button, link, or menu in each row. Each row stores the element under the column’s key; a row without a value leaves the cell empty. Use a `menu` element when a row offers several choices behind one button:
*src/plugin.ts*

```typescript
return {  blocks: [    {      type: "table",      page_action_id: "missing_page",      columns: [        { key: "title", label: "Entry" },        { key: "languages", label: "Missing" },        { key: "action", label: "Actions", format: "element" },      ],      rows: [        {          title: "Hello world",          languages: "French, Italian",          action: {            type: "menu",            action_id: "translate",            label: "Translate",            items: [              { label: "French", value: "fr:01K5POSTEXAMPLE" },              { label: "Italian", value: "it:01K5POSTEXAMPLE" },            ],          },        },      ],    },  ],};
```

Choosing a menu item sends a `block_action` with the menu’s `action_id` and the item’s `value`. Item values must be unique within a menu. Element cells accept only `button`, `link`, and `menu` elements. A menu can also appear in an `actions` block, as a section accessory, or in empty-state actions, but not as a form field. The `` elements.menu(actionId, label, items, { style }) `` builder returns the same shape.
## Saved-entry panels and actions <a id="saved-entry-panels-and-actions"></a>
[Section titled “Saved-entry panels and actions”](#saved-entry-panels-and-actions)

Declare an editor panel when a plugin needs to show information beside a saved entry. Panels start collapsed and call their private route only when an editor opens them.
The following manifest adds a panel for posts and a confirmed repair action:
*emdash-plugin.jsonc*

```jsonc
"admin": {  "editorPanels": [    {      "id": "content-health",      "title": "Content health",      "route": "editor/content-health",      "collections": ["posts"],      "draft": {        "read": { "translatable": true },        "patch": { "fields": ["title", "excerpt", "body"] },      },    },  ],  "editorActions": [    {      "id": "repair-metadata",      "label": "Repair metadata",      "route": "editor/repair-metadata",      "placement": "overflow",      "style": "danger",      "confirm": {        "title": "Repair metadata?",        "text": "This changes the saved entry.",        "confirm": "Repair",        "deny": "Cancel",      },    },  ],}
```

Each referenced route must be private. Its `permission` controls which editors can invoke the extension. The host also reloads the saved entry and checks its owner before calling the plugin.
Editor extension routes receive an attested `routeCtx.ui` value. For `content-editor-panel` and `content-editor-action` surfaces, `routeCtx.ui.entry` contains the collection, saved entry ID, content locale, and version. `routeCtx.ui.extensionId` identifies the selected declaration. Use `ctx.content` with the `content:read` capability when the plugin needs saved content.
A panel receives `` { type: "panel_load" } `` when it opens. Panel load never includes draft data. Its later button and form interactions use the usual `block_action` and `form_submit` shapes. When the plugin declares `admin.editor-draft:read` and the extension narrows `draft.read`, an explicit interaction also receives `routeCtx.input.draft`. The snapshot contains only selected current values, sanitized field definitions, saved identity, and the persisted base revision. Use `fields` for explicit slugs, `` translatable: true `` for the collection’s translatable fields, or both. Draft access requires an explicit `collections` list.
`admin.editor-draft:patch` is independent of read access. It permits a route to return a whole-field patch after an explicit interaction:
*src/plugin.ts*

```typescript
const draft = routeCtx.input.draft;
return {  blocks: [],  patch: {    type: "editor-draft-patch",    operations: [      { op: "set", field: "title", value: translate(draft.fields.title) },      { op: "clear", field: "excerpt" },    ],  },};
```

EmDash validates every operation together against the current server schema, capability, collection, field selector, locale, base revision, ownership, count limits, and byte limits. The browser repeats identity, generation, and field checks before showing a host-rendered preview. Applying the preview marks the form dirty and does not save, create a revision, or run hooks. If the result holds Portable Text the rich text editor can’t load, such as an unsupported mark, Apply refuses the whole result and shows a notice instead. In a collection with revisions, the first save after Apply keeps the draft revision it replaces, so the user can restore the values from before the patch. Any edit made while the plugin is working rejects the complete result.
Saved-only editor actions remain disabled while the form has unsaved changes. Draft-aware actions can run against the unsaved form. An action receives `` { type: "editor_action" } `` and, when declared, the same bounded draft snapshot. Return an object containing an optional toast and at most one terminal effect:
*src/plugin.ts*

```typescript
return {  toast: { type: "success", message: "Metadata repaired" },  refresh: true,};
```

Use `` refresh: true `` to reload the entry, `navigate` with a structured link target, or `patch` to propose unsaved field changes. A response cannot combine terminal effects. EmDash rejects unknown commands, unsafe navigation, invalid or stale patches, and responses over the Block Kit limits before applying an effect.
## Block Kit in native plugins <a id="block-kit-in-native-plugins"></a>
[Section titled “Block Kit in native plugins”](#block-kit-in-native-plugins)

A native plugin can render Block Kit pages and widgets without shipping React. Declare `admin.pages` or `admin.widgets` in `definePlugin()`, leave `admin.entry` unset, and add a route named `admin`:
*src/index.ts*

```typescript
import { definePlugin } from "emdash";
export function createPlugin() {  return definePlugin({    id: "plugin-status",    version: "0.1.0",    routes: {      admin: {        handler: async (ctx) => {          // Validate ctx.input as in the sandboxed example above.          return { blocks: [{ type: "header", text: "Status" }] };        },      },    },    admin: {      pages: [{ path: "/status", label: "Status", icon: "gauge" }],    },  });}
```

A native plugin uses Block Kit when it declares pages, widgets, or editor extensions and no `admin.entry`. Setting `admin.entry` switches it to [React admin pages](/plugins/creating-native-plugins/react-admin/). Declare the `admin` route explicitly: the implicit `admin` route exists only for older sandboxed bundles. A native handler receives a single `RouteContext`, so the interaction arrives as `ctx.input`.
Two behaviors described above differ for a native plugin’s admin pages and dashboard widgets:
- `ctx.ui` carries the admin locale and text direction when the admin loads a page or widget the plugin declares, as it does for sandboxed plugins. A request for an undeclared page or widget gets `ctx.ui` as `undefined` instead of the error a sandboxed plugin receives, so check it before reading `ctx.ui.locale`. Native editor panels and actions receive `ctx.ui` too.
- EmDash does not validate a native plugin’s page or widget response before the admin renders it. Keep native responses within the same block types, limits, and link and image rules, because the same renderer draws them.

## Block types <a id="block-types"></a>
[Section titled “Block types”](#block-types)

```mermaid
block-beta
columns 2
  h_0["<b>Type</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`header`"]
  c_0_1["Large bold heading"]
  c_1_0["`section`"]
  c_1_1["Text with optional accessory element"]
  c_2_0["`divider`"]
  c_2_1["Horizontal rule"]
  c_3_0["`fields`"]
  c_3_1["Two-column label/value grid"]
  c_4_0["`table`"]
  c_4_1["Data table with formatting, sorting, pagination"]
  c_5_0["`actions`"]
  c_5_1["Horizontal row of buttons and controls"]
  c_6_0["`stats`"]
  c_6_1["Dashboard metric cards with trend indicators"]
  c_7_0["`form`"]
  c_7_1["Input fields with conditional visibility and submit"]
  c_8_0["`image`"]
  c_8_1["Block-level image with alt text and an optional title"]
  c_9_0["`context`"]
  c_9_1["Small muted help text"]
  c_10_0["`columns`"]
  c_10_1["2–3 column layout with nested blocks"]
  c_11_0["`empty`"]
  c_11_1["Empty-state title with an optional description, command, and action buttons"]
  c_12_0["`accordion`"]
  c_12_1["Collapsible section wrapping nested blocks"]
  c_13_0["`chart`"]
  c_13_1["Line or bar time series, or a chart with custom options"]
  c_14_0["`banner`"]
  c_14_1["Status or alert message with a title or description"]
  c_15_0["`meter`"]
  c_15_1["Numeric value displayed against a minimum and maximum"]
  c_16_0["`code`"]
  c_16_1["Read-only TypeScript, TSX, JSONC, Bash, or CSS code"]
  c_17_0["`tab`"]
  c_17_1["Labelled panels containing nested blocks"]
```

| Type | Description |
|---|---|
| `header` | Large bold heading |
| `section` | Text with optional accessory element |
| `divider` | Horizontal rule |
| `fields` | Two-column label/value grid |
| `table` | Data table with formatting, sorting, pagination |
| `actions` | Horizontal row of buttons and controls |
| `stats` | Dashboard metric cards with trend indicators |
| `form` | Input fields with conditional visibility and submit |
| `image` | Block-level image with alt text and an optional title |
| `context` | Small muted help text |
| `columns` | 2–3 column layout with nested blocks |
| `empty` | Empty-state title with an optional description, command, and action buttons |
| `accordion` | Collapsible section wrapping nested blocks |
| `chart` | Line or bar time series, or a chart with custom options |
| `banner` | Status or alert message with a title or description |
| `meter` | Numeric value displayed against a minimum and maximum |
| `code` | Read-only TypeScript, TSX, JSONC, Bash, or CSS code |
| `tab` | Labelled panels containing nested blocks |


## Element types <a id="element-types"></a>
[Section titled “Element types”](#element-types)

```mermaid
block-beta
columns 2
  h_0["<b>Type</b>"]
  h_1["<b>Description</b>"]
  c_0_0["`button`"]
  c_0_1["Action button with optional confirmation dialog"]
  c_1_0["`link`"]
  c_1_1["Host-resolved internal or external navigation"]
  c_2_0["`menu`"]
  c_2_1["Button that opens a list of choices; each choice dispatches an action"]
  c_3_0["`text_input`"]
  c_3_1["Single-line or multiline text input"]
  c_4_0["`number_input`"]
  c_4_1["Numeric input with min/max"]
  c_5_0["`select`"]
  c_5_1["Dropdown select"]
  c_6_0["`toggle`"]
  c_6_1["On/off switch"]
  c_7_0["`secret_input`"]
  c_7_1["Masked input for API keys and tokens"]
  c_8_0["`checkbox`"]
  c_8_1["Select several values from a fixed list"]
  c_9_0["`combobox`"]
  c_9_1["Searchable single-value selection"]
  c_10_0["`date_input`"]
  c_10_1["Date value"]
  c_11_0["`radio`"]
  c_11_1["Single choice from a visible option list"]
```

| Type | Description |
|---|---|
| `button` | Action button with optional confirmation dialog |
| `link` | Host-resolved internal or external navigation |
| `menu` | Button that opens a list of choices; each choice dispatches an action |
| `text_input` | Single-line or multiline text input |
| `number_input` | Numeric input with min/max |
| `select` | Dropdown select |
| `toggle` | On/off switch |
| `secret_input` | Masked input for API keys and tokens |
| `checkbox` | Select several values from a fixed list |
| `combobox` | Searchable single-value selection |
| `date_input` | Date value |
| `radio` | Single choice from a visible option list |


The Portable Text field editor also supports `repeater` and `media_picker`. They are not form fields for a sandboxed plugin admin page.
### Repeat images with captions <a id="repeat-images-with-captions"></a>
[Section titled “Repeat images with captions”](#repeat-images-with-captions)

A repeater in a native plugin’s Portable Text block supports `text_input`, `number_input`, `select`, `toggle`, and `media_picker` subfields. Each media picker stores the selected asset’s URL string in its row.
The following field captures images and captions. Add `slides` to the block’s `fields` array:
*src/index.ts*

```typescript
import { elements } from "@emdash-cms/blocks";
const slides = elements.repeater("slides", "Slides", [  elements.mediaPicker("image", "Image", { mimeTypeFilter: "image/" }),  elements.textInput("caption", "Caption"),]);
```

### Load select options from a plugin route <a id="load-select-options-from-a-plugin-route"></a>
[Section titled “Load select options from a plugin route”](#load-select-options-from-a-plugin-route)

A `select` in a Portable Text block’s `fields` can set `optionsRoute` to fill its dropdown from one of the plugin’s own routes. The same works for a `select` nested in a `repeater` in those fields.
*src/index.ts*

```typescript
definePlugin({  id: "plugin-cards",  version: "0.1.0",  storage: {    cards: { indexes: ["title"] },  },  routes: {    "cards/list": {      handler: async (ctx) => {        const result = await ctx.storage.cards.query({ limit: 100 });        return {          items: result.items.map((card) => ({ id: card.id, name: card.data.title })),        };      },    },  },  admin: {    portableTextBlocks: [      {        type: "card",        label: "Card",        fields: [          {            type: "select",            action_id: "cardId",            label: "Card",            options: [],            optionsRoute: "cards/list",          },        ],      },    ],  },});
```

Each `select` with `optionsRoute` calls the route when it renders, so a block with two such fields, or a repeater with several items, sends one request for each. Collapsing and reopening a repeater item sends the request again. The request is `` POST /_emdash/api/plugins/<pluginId>/<optionsRoute> ``. The request carries the `` X-EmDash-Request: 1 `` header and an empty JSON object as its body. The route is a normal plugin route, so it needs the `plugins:manage` permission unless it declares another `permission`.
The handler returns `` { items: Array<{ id: string; name: string }> } ``. The route responds with the standard EmDash envelope (`` { success: true, data: { items: [...] } } ``, see [API routes](/plugins/creating-plugins/api-routes/)), and the block editor reads the options from `data.items`. The admin shows each item as an option with `id` as the stored value and `name` as the label. Extra properties on an item are ignored.
While the request runs, the field shows a loading state. If the request fails, the response is not OK, or the response has no `items` array, the field falls back to the static `options` array. A static `options` array that is empty leaves the dropdown without choices in that case.
`optionsRoute` only takes effect in the Portable Text block editor. The Block Kit renderer for admin pages, widgets, and saved-entry panels, and the declarative field widget renderer, read only the static `options` array and ignore `optionsRoute`. A `select` in those places must list its options statically, and a Block Kit response must give it at least one.
## Builder helpers <a id="builder-helpers"></a>
[Section titled “Builder helpers”](#builder-helpers)

The `@emdash-cms/blocks` package exports the same shapes through `blocks` and `elements` builder objects. Builders reduce property-name mistakes while returning ordinary JSON-compatible objects:
```typescript
import { blocks, elements } from "@emdash-cms/blocks";
const { header, form } = blocks;const { textInput, toggle, select, link } = elements;
return {  blocks: [    header("SEO Settings"),    form({      blockId: "settings",      fields: [        textInput("site_title", "Site Title", { initialValue: "My Site" }),        toggle("generate_sitemap", "Generate Sitemap", { initialValue: true }),        select("robots", "Default Robots", [          { label: "Index, Follow", value: "index,follow" },          { label: "No Index", value: "noindex,follow" },        ]),      ],      submit: { label: "Save", actionId: "save" },    }),    blocks.actions([link("Open settings", { kind: "plugin-page", path: "/settings" })]),  ],};
```

## Conditional fields <a id="conditional-fields"></a>
[Section titled “Conditional fields”](#conditional-fields)

Form fields can be conditionally shown based on other field values:
```json
{  "type": "toggle",  "action_id": "auth_enabled",  "label": "Enable Authentication"}
```

```json
{  "type": "secret_input",  "action_id": "api_key",  "label": "API Key",  "condition": { "field": "auth_enabled", "eq": true }}
```

The `api_key` field only appears when `auth_enabled` is toggled on. Conditions are evaluated client-side with no round-trip.
`secret_input` uses `` has_value: true `` to show that a value already exists; it does not accept or return the stored value on page load. The field masks typing in the browser. Declare the matching key as `` type: "secret" `` in `admin.settingsSchema` and save it through `ctx.settings` so EmDash encrypts it. Follow [Secret settings](/plugins/creating-plugins/settings/#secret-values) before storing credentials.
## Try it <a id="try-it"></a>
[Section titled “Try it”](#try-it)

Use the [Block Playground](https://blocks.emdashcms.com/) to interactively build and test block layouts.