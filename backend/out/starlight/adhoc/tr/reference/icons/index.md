---
title: Icons Reference | Starlight
source_url: https://starlight.astro.build/tr/reference/icons
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:20.109882Z'
content_hash: e4010ee9512b157e0f28dc278c7da761e635a7fb33ecc58dfe6f5905c89d9bfc
breadcrumbs: []
parent: null
order: 532
license: null
---

# Icons Reference <a id="_top"></a>

Bu içerik henüz dilinizde mevcut değil.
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