---
title: Icons Reference | Starlight
source_url: https://starlight.astro.build/hi/reference/icons
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:33.412994Z'
content_hash: f55076a3421ff5193f3c7e46f670fdec8fb614545eb78ee4e2980c5471102e78
breadcrumbs: []
parent: null
order: 233
license: null
---

# Icons Reference <a id="_top"></a>

यह कंटेंट अभी तक आपकी भाषा में उपलब्ध नहीं है।
Starlight provides a set of built-in icons that you can display in your content using the `<Icon>` component.
## Use icons <a id="use-icons"></a>

Icons can be displayed using the [`<Icon>`](/components/icons/) component.
They are also often used in other components, such as [cards](/components/cards/) or settings like [hero actions](/reference/frontmatter/#hero).
## `StarlightIcon` type <a id="starlighticon-type"></a>

Use the `StarlightIcon` TypeScript type to reference the names of [Starlight’s built-in icons](#all-icons).
*src/icon.ts*

```ts
import type { StarlightIcon } from '@astrojs/starlight/types';
function getIconLabel(icon: StarlightIcon) {  // …}
```

## All icons <a id="all-icons"></a>

A list of all available icons is shown below with their associated names. Click an icon to copy its name to your clipboard.