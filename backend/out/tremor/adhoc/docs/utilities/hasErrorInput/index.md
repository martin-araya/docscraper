---
title: hasErrorInput - Tremor
source_url: https://www.tremor.so/docs/utilities/hasErrorInput
tech: tremor
version: adhoc
scraped_at: '2026-11-30T21:39:23.357585Z'
content_hash: 290de2872fc028f74a2aec9434fbfa48564f829dcad046935dd7acf11636c9a0
breadcrumbs: []
parent: null
order: 38
license: null
source_type: file
extracted_at: '2026-11-30T21:39:23.357585+00:00'
---

Utilities
# hasErrorInput

A utility to set the style of erroneous input elements globally.
[GitHub](https://github.com/tremorlabs/tremor/blob/main/src/utils/hasErrorInput.ts)
You can use the hasErrorInput utility to ensure that all input components have the same error style. This approach lets you style the error state once, rather than having to do it for each component individually.
## [](#project-structure)Project structure <a id="project-structure"></a>

If you are not sure how to structure your project or where to place the utils.ts, we have a recommended project structure for [Next.js](/docs/getting-started/installation/next), [Vite](/docs/getting-started/installation/vite), and [Remix](/docs/getting-started/installation/remix).
## [](#installation)Installation <a id="installation"></a>

1. 
1. 1

### [](#add-the-following-code-to-your-object-object-file)Add the following code to your utils.ts file. <a id="add-the-following-code-to-your-object-object-file"></a>

```ts
// Tremor hasErrorInput [v0.0.1]
export const hasErrorInput = [  // base  "ring-2",  // border color  "border-red-500 dark:border-red-700",  // ring color  "ring-red-200 dark:ring-red-700/30",]
```