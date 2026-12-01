---
title: Portable Text rendering components | EmDash
source_url: https://docs.emdashcms.com/plugins/creating-native-plugins/portable-text-components
tech: emdash
version: adhoc
scraped_at: '2026-12-01T01:53:20.964795Z'
content_hash: 8810ee10ec73027a23716c05d2b064d8cba97f207424ee7d9f69911823b92a0b
breadcrumbs: []
parent: null
order: 57
license: null
---

# Portable Text rendering components <a id="_top"></a>

A plugin-defined Portable Text block has two parts:
- A declarative block definition tells the EmDash editor how to insert and edit the block.
- An Astro component renders the saved block on the public site.

The block definition uses the shared plugin runtime and is compatible with sandboxed plugins. Loading an Astro component from the package requires a native descriptor because Astro must import it while building the host site.
## Define the editor block <a id="define-the-editor-block"></a>
[Section titled “Define the editor block”](#define-the-editor-block)

Declare blocks in `admin.portableTextBlocks` inside `definePlugin()`. The following definition adds a callout with a heading, body, and tone:
*src/index.ts*

```typescript
return definePlugin({  id: "plugin-callout",  version: "0.1.0",  admin: {    portableTextBlocks: [      {        type: "callout",        label: "Callout",        icon: "info",        description: "Highlight supporting information",        category: "Sections",        fields: [          {            type: "text_input",            action_id: "heading",            label: "Heading",          },          {            type: "text_input",            action_id: "body",            label: "Body",            multiline: true,          },          {            type: "select",            action_id: "tone",            label: "Tone",            options: [              { value: "note", label: "Note" },              { value: "warning", label: "Warning" },            ],            initial_value: "note",          },        ],      },    ],  },});
```

The block fields control how the block appears in the slash menu and edit dialog:
```mermaid
block-beta
columns 3
  h_0["<b>Field</b>"]
  h_1["<b>Required</b>"]
  h_2["<b>Behavior</b>"]
  c_0_0["`type`"]
  c_0_1["Yes"]
  c_0_2["Becomes the saved Portable Text block’s `_type` and the renderer-map key. Keep it unique across the enabled plugins."]
  c_1_0["`label`"]
  c_1_1["Yes"]
  c_1_2["Names the block in the editor."]
  c_2_0["`icon`"]
  c_2_1["No"]
  c_2_2["Uses the editor’s supported icon key when one matches; otherwise the editor shows its generic block icon."]
  c_3_0["`description`"]
  c_3_1["No"]
  c_3_2["Adds supporting text in the slash menu."]
  c_4_0["`category`"]
  c_4_1["No"]
  c_4_2["Groups the block in the slash menu. The default category is `Embeds`."]
  c_5_0["`placeholder`"]
  c_5_1["No"]
  c_5_2["Sets the simple URL input’s placeholder when `fields` is omitted."]
  c_6_0["`fields`"]
  c_6_1["No"]
  c_6_2["Replaces the simple URL input with Block Kit form elements. Each `action_id` becomes a property on the saved block."]
```

| Field | Required | Behavior |
|---|---|---|
| `type` | Yes | Becomes the saved Portable Text block’s `_type` and the renderer-map key. Keep it unique across the enabled plugins. |
| `label` | Yes | Names the block in the editor. |
| `icon` | No | Uses the editor’s supported icon key when one matches; otherwise the editor shows its generic block icon. |
| `description` | No | Adds supporting text in the slash menu. |
| `category` | No | Groups the block in the slash menu. The default category is `Embeds`. |
| `placeholder` | No | Sets the simple URL input’s placeholder when `fields` is omitted. |
| `fields` | No | Replaces the simple URL input with Block Kit form elements. Each `action_id` becomes a property on the saved block. |


Use the Block Kit element shapes documented in [Block Kit](/plugins/creating-plugins/block-kit/) for `fields`. The example stores a block shaped like the following value:
```json
{  "_type": "callout",  "_key": "01JEXAMPLEKEY",  "heading": "Before you publish",  "body": "Check the preview on a small screen.",  "tone": "warning"}
```

## Add the Astro component <a id="add-the-astro-component"></a>
[Section titled “Add the Astro component”](#add-the-astro-component)

1. Create an Astro component that accepts the saved block as `node`.

`astro-portabletext` passes custom type components a `node` prop. It does not pass the block as `value`. The renderer uses styled text for the optional heading because the block can appear at any depth in the document; a fixed heading element could skip or repeat a heading level.

*src/astro/Callout.astro*

```text
---interface CalloutNode {    _type: "callout";    _key: string;    heading?: string;    body?: string;    tone?: "note" | "warning";}
interface Props {    node: CalloutNode;}
const { node } = Astro.props;---
<aside class:list={["callout", `callout--${node.tone ?? "note"}`]}>    {node.heading && <p class="callout__heading"><strong>{node.heading}</strong></p>}    {node.body && <p>{node.body}</p>}</aside>
```
2. Export the component in a map named `blockComponents`.

Each key must match the block definition’s `type`.

*src/astro/index.ts*

```typescript
import Callout from "./Callout.astro";
export const blockComponents = {    callout: Callout,};
```
3. Add `componentsEntry` to the descriptor factory.

*src/index.ts*

```typescript
export function calloutPlugin(): PluginDescriptor {    return {        id: "plugin-callout",        version: "0.1.0",        format: "native",        entrypoint: "@example/plugin-callout",        componentsEntry: "@example/plugin-callout/astro",    };}
```
4. Export the `./astro` entry from the npm package. The entry must resolve to the module that exports `blockComponents`. [Distributing native plugins](/plugins/creating-native-plugins/distributing/#package-exports) shows a complete package definition.

## Rendering order and overrides <a id="rendering-order-and-overrides"></a>
[Section titled “Rendering order and overrides”](#rendering-order-and-overrides)

EmDash automatically adds plugin components to its `<PortableText>` component. Components merge in the following order:
1. EmDash built-in components
2. Plugin `blockComponents`
3. Components passed by the site to `<PortableText>`

Later entries override earlier ones with the same type key. A site can therefore replace only the callout renderer while leaving the plugin’s editor definition enabled:
*src/pages/article.astro*

```text
---import { PortableText } from "emdash/ui";import SiteCallout from "../components/SiteCallout.astro";---
<PortableText  value={entry.body}  components={{    type: {      callout: SiteCallout,    },  }}/>
```