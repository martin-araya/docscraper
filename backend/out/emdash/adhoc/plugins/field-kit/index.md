---
title: Field Kit | EmDash
source_url: https://docs.emdashcms.com/plugins/field-kit
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:21.855796Z'
content_hash: a430be22d42d0bba2a06db21ef7579193247e2e6fedb9bac3ce729f859701f6d
breadcrumbs: []
parent: null
order: 74
license: null
---

# Field Kit <a id="_top"></a>

EmDash’s `json` field type stores arbitrary structured data. Its default editor is a single-line input for raw JSON. Field Kit is a first-party native plugin that adds four widgets configured through field `options` in a seed file.
## Installation <a id="installation"></a>
[Section titled “Installation”](#installation)

Install the package from npm:
*Terminal window*

```bash
npm i @emdash-cms/plugin-field-kit
```

Import `fieldKitPlugin`, call it, and add the result to `` plugins: [] ``:
*astro.config.mjs*

```typescript
import { defineConfig } from "astro/config";import emdash from "emdash/astro";import { fieldKitPlugin } from "@emdash-cms/plugin-field-kit";
export default defineConfig({  integrations: [    emdash({      plugins: [fieldKitPlugin()],    }),  ],});
```

Attach a widget to any `json` field by setting `widget` to `field-kit:<name>`. The following field definition uses the `list` widget:
```json
{  "slug": "ingredients",  "type": "json",  "widget": "field-kit:list",  "options": {    "fields": [{ "key": "name", "label": "Name", "type": "text", "required": true }]  }}
```

## Widgets <a id="widgets"></a>
[Section titled “Widgets”](#widgets)

```mermaid
block-beta
columns 3
  h_0["<b>Widget</b>"]
  h_1["<b>Use for</b>"]
  h_2["<b>Stored value</b>"]
  c_0_0["`object-form`"]
  c_0_1["Inline form for flat JSON objects"]
  c_0_2["`` ( key: value, ... ) ``"]
  c_1_0["`list`"]
  c_1_1["Ordered array editor with add / remove / reorder"]
  c_1_2["`` (( ... ), ...) ``"]
  c_2_0["`grid`"]
  c_2_1["Rows × columns matrix"]
  c_2_2["`` ( rowKey: ( colKey: value ) ) ``"]
  c_3_0["`tags`"]
  c_3_1["Free-form chip/tag input"]
  c_3_2["`` ('tag1', 'tag2') ``"]
```

| Widget | Use for | Stored value |
|---|---|---|
| `object-form` | Inline form for flat JSON objects | `` { key: value, ... } `` |
| `list` | Ordered array editor with add / remove / reorder | `` [{ ... }, ...] `` |
| `grid` | Rows × columns matrix | `` { rowKey: { colKey: value } } `` |
| `tags` | Free-form chip/tag input | `` ["tag1", "tag2"] `` |


If a widget is missing its required `options` (e.g. `fields` for `object-form`/`list`, or `rows`/`columns` for `grid`), the editor renders an inline “Widget misconfigured” warning instead of a broken input — useful while iterating on seed schemas.
### object-form <a id="object-form"></a>
[Section titled “object-form”](#object-form)

Renders a group of typed sub-fields that store as a single JSON object. Good for fixed-shape structured data like nutrition facts or contact info. The following field definition configures a nutrition object:
```json
{  "slug": "nutrition",  "type": "json",  "widget": "field-kit:object-form",  "options": {    "collapsed": false,    "fields": [      { "key": "calories", "label": "Calories", "type": "number", "suffix": "kcal" },      { "key": "protein", "label": "Protein", "type": "number", "suffix": "g" },      { "key": "fat", "label": "Fat", "type": "number", "suffix": "g" },      { "key": "carbs", "label": "Carbs", "type": "number", "suffix": "g" }    ]  }}
```

Stored value: `` { "calories": 250, "protein": 12.5, "fat": 8, "carbs": 30 } ``.
```mermaid
block-beta
columns 4
  h_0["<b>Option</b>"]
  h_1["<b>Type</b>"]
  h_2["<b>Default</b>"]
  h_3["<b>Description</b>"]
  c_0_0["`fields`"]
  c_0_1["`SubFieldDef()`"]
  c_0_2["*(required)*"]
  c_0_3["Sub-field definitions — see Sub-fields."]
  c_1_0["`collapsed`"]
  c_1_1["`boolean`"]
  c_1_2["`false`"]
  c_1_3["Render the group collapsed by default."]
  c_2_0["`helpText`"]
  c_2_1["`string`"]
  c_2_2["—"]
  c_2_3["Help text shown below the widget."]
```

| Option | Type | Default | Description |
|---|---|---|---|
| `fields` | `SubFieldDef[]` | *(required)* | Sub-field definitions — see [Sub-fields](#sub-fields). |
| `collapsed` | `boolean` | `false` | Render the group collapsed by default. |
| `helpText` | `string` | — | Help text shown below the widget. |


### list <a id="list"></a>
[Section titled “list”](#list)

An ordered array editor with add, remove, and reorder controls. Each row is a JSON object whose shape is defined by `fields`. The row header shows a summary rendered from a Mustache-style template. The following field definition configures an ingredients list:
```json
{  "slug": "ingredients",  "type": "json",  "widget": "field-kit:list",  "options": {    "itemLabel": "Ingredient",    "min": 1,    "max": 50,    "sortable": true,    "summary": "{{name}} — {{amount}}",    "fields": [      { "key": "name", "label": "Name", "type": "text", "required": true },      { "key": "amount", "label": "Amount", "type": "text" },      { "key": "optional", "label": "Optional", "type": "boolean" }    ]  }}
```

The stored value is an array of row objects:
```json
[  { "name": "Flour", "amount": "500g", "optional": false },  { "name": "Butter", "amount": "200g", "optional": false }]
```

```mermaid
block-beta
columns 4
  h_0["<b>Option</b>"]
  h_1["<b>Type</b>"]
  h_2["<b>Default</b>"]
  h_3["<b>Description</b>"]
  c_0_0["`fields`"]
  c_0_1["`SubFieldDef()`"]
  c_0_2["*(required)*"]
  c_0_3["Sub-field definitions for each row."]
  c_1_0["`itemLabel`"]
  c_1_1["`string`"]
  c_1_2["`'Item'`"]
  c_1_3["Singular label for a row (used in the “Add” button and fallback row titles)."]
  c_2_0["`min`"]
  c_2_1["`number`"]
  c_2_2["—"]
  c_2_3["Minimum number of items. Below this, the remove button hides."]
  c_3_0["`max`"]
  c_3_1["`number`"]
  c_3_2["—"]
  c_3_3["Maximum number of items. At this count, the add button hides."]
  c_4_0["`sortable`"]
  c_4_1["`boolean`"]
  c_4_2["`true`"]
  c_4_3["Show up/down reorder buttons."]
  c_5_0["`summary`"]
  c_5_1["`string`"]
  c_5_2["—"]
  c_5_3["Mustache template rendered as the collapsed-row title. See Summary templates."]
  c_6_0["`helpText`"]
  c_6_1["`string`"]
  c_6_2["—"]
  c_6_3["Help text shown below the widget."]
```

| Option | Type | Default | Description |
|---|---|---|---|
| `fields` | `SubFieldDef[]` | *(required)* | Sub-field definitions for each row. |
| `itemLabel` | `string` | `"Item"` | Singular label for a row (used in the “Add” button and fallback row titles). |
| `min` | `number` | — | Minimum number of items. Below this, the remove button hides. |
| `max` | `number` | — | Maximum number of items. At this count, the add button hides. |
| `sortable` | `boolean` | `true` | Show up/down reorder buttons. |
| `summary` | `string` | — | Mustache template rendered as the collapsed-row title. See [Summary templates](#summary-templates). |
| `helpText` | `string` | — | Help text shown below the widget. |


### grid <a id="grid"></a>
[Section titled “grid”](#grid)

A two-dimensional matrix of rows × columns. Each cell can be a toggle, text input, number input, or select. Useful for matrices like seasonal availability, price tables, or feature comparisons. The following field definition configures a seasonal availability grid:
```json
{  "slug": "availability",  "type": "json",  "widget": "field-kit:grid",  "options": {    "cell": "toggle",    "rows": [      { "key": "berries", "label": "Berries" },      { "key": "stoneFruit", "label": "Stone fruit" },      { "key": "citrus", "label": "Citrus" }    ],    "columns": [      { "key": "spring", "label": "Spring" },      { "key": "summer", "label": "Summer" },      { "key": "autumn", "label": "Autumn" },      { "key": "winter", "label": "Winter" }    ]  }}
```

The stored value is an object keyed by row, then by column:
```json
{  "berries": { "spring": false, "summer": true, "autumn": false, "winter": false },  "stoneFruit": { "spring": false, "summer": true, "autumn": true, "winter": false },  "citrus": { "spring": false, "summer": false, "autumn": true, "winter": true }}
```

```mermaid
block-beta
columns 4
  h_0["<b>Option</b>"]
  h_1["<b>Type</b>"]
  h_2["<b>Default</b>"]
  h_3["<b>Description</b>"]
  c_0_0["`rows`"]
  c_0_1["`GridAxisDef()`"]
  c_0_2["*(required)*"]
  c_0_3["Row definitions: `` ( key, label, image? ) ``."]
  c_1_0["`columns`"]
  c_1_1["`GridAxisDef()`"]
  c_1_2["*(required)*"]
  c_1_3["Column definitions: `` ( key, label, image? ) ``."]
  c_2_0["`cell`"]
  c_2_1["`'toggle'` \| `'text'` \| `'number'` \| `'select'`"]
  c_2_2["`'toggle'`"]
  c_2_3["Cell input type, applied uniformly to every cell."]
  c_3_0["`cellOptions`"]
  c_3_1["`string()` \| `` Array ``"]
  c_3_2["`()`"]
  c_3_3["Required when `cell` is `'select'`."]
  c_4_0["`helpText`"]
  c_4_1["`string`"]
  c_4_2["—"]
  c_4_3["Help text shown below the widget."]
```

| Option | Type | Default | Description |
|---|---|---|---|
| `rows` | `GridAxisDef[]` | *(required)* | Row definitions: `` { key, label, image? } ``. |
| `columns` | `GridAxisDef[]` | *(required)* | Column definitions: `` { key, label, image? } ``. |
| `cell` | `"toggle"` \ | `"text"` \ | `"number"` \ | `"select"` | `"toggle"` | Cell input type, applied uniformly to every cell. |
| `cellOptions` | `string[]` \ | `` Array<{ label, value }> `` | `[]` | Required when `cell` is `"select"`. |
| `helpText` | `string` | — | Help text shown below the widget. |


### tags <a id="tags"></a>
[Section titled “tags”](#tags)

A chip-style input for arrays of strings. Supports a fixed `suggestions` list, free-form custom values (toggleable), case transforms, and an optional `max`. The following field definition configures a keywords tag input:
```json
{  "slug": "keywords",  "type": "json",  "widget": "field-kit:tags",  "options": {    "placeholder": "Add a keyword…",    "max": 10,    "transform": "lowercase",    "allowCustom": true,    "suggestions": ["vegan", "vegetarian", "gluten-free", "dairy-free", "nut-free"]  }}
```

Stored value: `` ["vegan", "gluten-free"] ``.
Press `Enter` or `,` to commit a tag. `Backspace` on an empty input removes the last tag. Duplicate tags are silently ignored.
```mermaid
block-beta
columns 4
  h_0["<b>Option</b>"]
  h_1["<b>Type</b>"]
  h_2["<b>Default</b>"]
  h_3["<b>Description</b>"]
  c_0_0["`placeholder`"]
  c_0_1["`string`"]
  c_0_2["`'Add...'`"]
  c_0_3["Input placeholder shown when no tags are present."]
  c_1_0["`max`"]
  c_1_1["`number`"]
  c_1_2["—"]
  c_1_3["Maximum number of tags. The input hides at the limit."]
  c_2_0["`suggestions`"]
  c_2_1["`string()`"]
  c_2_2["`()`"]
  c_2_3["Autocomplete suggestions surfaced via a ``."]
  c_3_0["`allowCustom`"]
  c_3_1["`boolean`"]
  c_3_2["`true`"]
  c_3_3["When `false`, only values from `suggestions` can be added."]
  c_4_0["`transform`"]
  c_4_1["`'none'` \| `'lowercase'` \| `'uppercase'` \| `'trim'`"]
  c_4_2["`'none'`"]
  c_4_3["Normalize tags as they’re added."]
  c_5_0["`helpText`"]
  c_5_1["`string`"]
  c_5_2["—"]
  c_5_3["Help text shown below the widget."]
```

| Option | Type | Default | Description |
|---|---|---|---|
| `placeholder` | `string` | `"Add..."` | Input placeholder shown when no tags are present. |
| `max` | `number` | — | Maximum number of tags. The input hides at the limit. |
| `suggestions` | `string[]` | `[]` | Autocomplete suggestions surfaced via a `<datalist>`. |
| `allowCustom` | `boolean` | `true` | When `false`, only values from `suggestions` can be added. |
| `transform` | `"none"` \ | `"lowercase"` \ | `"uppercase"` \ | `"trim"` | `"none"` | Normalize tags as they’re added. |
| `helpText` | `string` | — | Help text shown below the widget. |


## Sub-fields <a id="sub-fields"></a>
[Section titled “Sub-fields”](#sub-fields)

`object-form` and `list` accept an `options.fields` array of typed sub-field definitions. Each entry has a `key` (the JSON object key it writes to), a `label`, a `type`, and type-specific extras.
```mermaid
block-beta
columns 3
  h_0["<b>Sub-field type</b>"]
  h_1["<b>Renders as</b>"]
  h_2["<b>Notable extras</b>"]
  c_0_0["`text`"]
  c_0_1["Single-line input"]
  c_0_2["`placeholder`"]
  c_1_0["`textarea`"]
  c_1_1["Multi-line input"]
  c_1_2["`rows` (default `3`), `placeholder`"]
  c_2_0["`number`"]
  c_2_1["Numeric input"]
  c_2_2["`min`, `max`, `step`, `prefix`, `suffix`, `placeholder`"]
  c_3_0["`boolean`"]
  c_3_1["Toggle switch"]
  c_3_2["—"]
  c_4_0["`select`"]
  c_4_1["Dropdown"]
  c_4_2["`` options: string() \| Array ``, `placeholder`"]
  c_5_0["`date`"]
  c_5_1["Date input"]
  c_5_2["—"]
  c_6_0["`color`"]
  c_6_1["Native color picker paired with a hex text input"]
  c_6_2["—"]
  c_7_0["`url`"]
  c_7_1["URL input (HTML5 `type='url'`)"]
  c_7_2["`placeholder`"]
```

| Sub-field type | Renders as | Notable extras |
|---|---|---|
| `text` | Single-line input | `placeholder` |
| `textarea` | Multi-line input | `rows` (default `3`), `placeholder` |
| `number` | Numeric input | `min`, `max`, `step`, `prefix`, `suffix`, `placeholder` |
| `boolean` | Toggle switch | — |
| `select` | Dropdown | `` options: string[] \ | Array<{ label, value }> ``, `placeholder` |
| `date` | Date input | — |
| `color` | Native color picker paired with a hex text input | — |
| `url` | URL input (HTML5 `type="url"`) | `placeholder` |


Common props on every sub-field: `required`, `helpText`, `defaultValue`.
## Summary templates <a id="summary-templates"></a>
[Section titled “Summary templates”](#summary-templates)

The `list` widget renders each collapsed row using a Mustache-style template in `options.summary`. `{{key}}` is replaced with the row’s value for that key (coerced to a string). Falsy values fall back to `` "{itemLabel} {n}" ``. The following template combines two keys:
```plaintext
"summary": "{{name}} — {{amount}}"
```

Renders rows like `` Flour — 500g ``. The template is plain string substitution — no HTML, no nested expressions.
## Data durability <a id="data-durability"></a>
[Section titled “Data durability”](#data-durability)

Field Kit widgets store plain JSON in the field’s existing column, using only that column. If you remove `@emdash-cms/plugin-field-kit` from your config, the data stays valid — the field reverts to the default `json` text input.
This applies even when you change the widget shape: unknown keys on stored objects are preserved on the next write, so you can evolve a schema without losing data captured under an older field set.
## See also <a id="see-also"></a>
[Section titled “See also”](#see-also)

- [Plugin Overview](/plugins/overview/) — how EmDash plugins work.
- [Choosing a plugin format](/plugins/creating-plugins/choosing-a-format/) — write your own field widgets if Field Kit doesn’t fit.
- [Discussion #571](https://github.com/emdash-cms/emdash/discussions/571) — the proposal that led to this plugin.