---
title: cx - Tremor
source_url: https://www.tremor.so/docs/utilities/cx
tech: tremor
version: adhoc
scraped_at: '2026-11-30T21:39:27.952170Z'
content_hash: 3a242d04af209e15ba33e8e177c7544102bef9a29c38fbf590e591c0f8c5ab18
breadcrumbs: []
parent: null
order: 35
license: null
source_type: file
extracted_at: '2026-11-30T21:39:27.952170+00:00'
---

Utilities
# cx

A utility for constructing className strings without style conflicts.
[clsx](https://github.com/lukeed/clsx)
[tailwind-merge](https://github.com/dcastil/tailwind-merge)
[GitHub](https://github.com/tremorlabs/tremor/blob/main/src/utils/cx.ts)
The cx utility function combines clsx and tw-merge. This enables you to construct className strings conditionally without having to worry about Tailwind CSS style conflicts.
## [](#project-structure)Project structure <a id="project-structure"></a>

If you are not sure how to structure your project or where to place the utils.ts, we have a recommended project structure for [Next.js](/docs/getting-started/installation/next), [Vite](/docs/getting-started/installation/vite), and [Remix](/docs/getting-started/installation/remix).
## [](#installation)Installation <a id="installation"></a>

1. 
1. 1

### [](#add-the-following-code-to-your-object-object-file)Add the following code to your utils.ts file. <a id="add-the-following-code-to-your-object-object-file"></a>

```ts
// Tremor cx [v0.0.0]
import clsx, { type ClassValue } from "clsx"import { twMerge } from "tailwind-merge"
export function cx(...args: ClassValue[]) {  return twMerge(clsx(...args))}
```
2. 
2. 2

### [](#optional-setup-intellisense)Optional: Setup IntelliSense <a id="optional-setup-intellisense"></a>
2. To enable autocompletion, add the following to your settings.json file.

```json
{  "tailwindCSS.experimental.classRegex": [    ["cx\\(([^)]*)\\)", "[\"'`]([^\"'`]*).*?[\"'`]"]  ]}
```
3. 
3. 3

### [](#optional-prettier-plugin-setup)Optional: Prettier plugin setup <a id="optional-prettier-plugin-setup"></a>
3. In case you are using prettier-plugin-tailwindcss to keep your class names sorted, you can add cx to the list of functions to get sorted.

```json
module.exports = {  plugins: [require('prettier-plugin-tailwindcss')],  tailwindFunctions: ['cx']};
```

## [](#example)Example <a id="example"></a>

The cx utility function is used to conditionally combine class names based on the isShowArray prop, enabling dynamic styling of the component.
```tsx
const Line = (props: LineProps) => {const { line, lineProps, getTokenProps, isShowArray = true } = props;
  return (    <span      {...lineProps}      className={cx(        'table-row',        !isShowArray ? 'absolute opacity-0' : 'relative',        lineProps.className      )}    >      <span>        {line.map((token, key) => (          <span key={key} {...getTokenProps({ token })} />        ))}      </span>    </span>  );};
```