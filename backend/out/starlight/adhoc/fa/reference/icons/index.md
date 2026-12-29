---
title: Icons Reference | Starlight
source_url: https://starlight.astro.build/fa/reference/icons
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:22.586403Z'
content_hash: 7b7b0a339d98093a0b66c60e4313e9a206956465a53c8364845cb1603036676a
breadcrumbs: []
parent: null
order: 150
license: null
---

# Icons Reference <a id="_top"></a>

این محتوا هنوز به زبان شما در دسترس نیست.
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