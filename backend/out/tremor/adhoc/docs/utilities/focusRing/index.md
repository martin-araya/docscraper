---
title: focusRing - Tremor
source_url: https://www.tremor.so/docs/utilities/focusRing
tech: tremor
version: adhoc
scraped_at: '2026-11-30T21:39:27.685490Z'
content_hash: c98f85d1ee103f8826c846b03983e2dca8ab2623cd04f3c9f9a5860b84c51252
breadcrumbs: []
parent: null
order: 37
license: null
source_type: file
extracted_at: '2026-11-30T21:39:27.685490+00:00'
---

Utilities
# focusRing

A utility to set the style of focused elements globally.
[GitHub](https://github.com/tremorlabs/tremor/blob/main/src/utils/focusRing.ts)
You can use the focusRing utility to ensure that all components have the same :focus-visible style. This approach lets you style the focus state once, rather than having to do it for each component individually. Read more about this pseudo-class [here](https://developer.mozilla.org/en-US/docs/Web/CSS/:focus-visible#focus_vs_focus-visible).
## [](#project-structure)Project structure <a id="project-structure"></a>

If you are not sure how to structure your project or where to place the utils.ts, we have a recommended project structure for [Next.js](/docs/getting-started/installation/next), [Vite](/docs/getting-started/installation/vite), and [Remix](/docs/getting-started/installation/remix).
## [](#installation)Installation <a id="installation"></a>

1. 
1. 1

### [](#add-the-following-code-to-your-object-object-file)Add the following code to your utils.ts file. <a id="add-the-following-code-to-your-object-object-file"></a>

```ts
// Tremor focusRing [v0.0.1]
export const focusRing = [  // base  "outline outline-offset-2 outline-0 focus-visible:outline-2",  // outline color  "outline-blue-500 dark:outline-blue-500",]
```