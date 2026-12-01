---
title: focusInput - Tremor
source_url: https://www.tremor.so/docs/utilities/focusInput
tech: tremor
version: adhoc
scraped_at: '2026-11-30T21:39:26.826081Z'
content_hash: 1813ebe9beab3b544bcdc44b4030376ae50f43ca679bcd3111b03697136afe29
breadcrumbs: []
parent: null
order: 36
license: null
source_type: file
extracted_at: '2026-11-30T21:39:26.826081+00:00'
---

Utilities
# focusInput

A utility to set the style of focused input elements globally.
[GitHub](https://github.com/tremorlabs/tremor/blob/main/src/utils/focusInput.ts)
You can use the focusInput utility to ensure that all input components have the same :focus style. This approach lets you style the focus state once, rather than having to do it for each component individually. Read more about this pseudo-class [here](https://developer.mozilla.org/en-US/docs/Web/CSS/:focus).
## [](#project-structure)Project structure <a id="project-structure"></a>

If you are not sure how to structure your project or where to place the utils.ts, we have a recommended project structure for [Next.js](/docs/getting-started/installation/next), [Vite](/docs/getting-started/installation/vite), and [Remix](/docs/getting-started/installation/remix).
## [](#installation)Installation <a id="installation"></a>

1. 
1. 1

### [](#add-the-following-code-to-your-object-object-file)Add the following code to your utils.ts file. <a id="add-the-following-code-to-your-object-object-file"></a>

```ts
// Tremor focusInput [v0.0.2]
export const focusInput = [  // base  "focus:ring-2",  // ring color  "focus:ring-blue-200 dark:focus:ring-blue-700/30",  // border color  "focus:border-blue-500 dark:focus:border-blue-700",]
```