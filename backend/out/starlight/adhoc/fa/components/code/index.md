---
title: Code | Starlight
source_url: https://starlight.astro.build/fa/components/code
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:19.827790Z'
content_hash: 8254e85b4455da964d33a44a687ff91de5d5a093ade7b04c453be406b75c1223
breadcrumbs: []
parent: null
order: 127
license: null
---

# Code <a id="_top"></a>

این محتوا هنوز به زبان شما در دسترس نیست.
The `<Code>` component renders syntax highlighted code.
It is useful when using a [Markdown code block](/guides/authoring-content/#code-blocks) is not possible, for example, to render data coming from external sources like files, databases, or APIs.
*پیش‌نمایش*

*example.md*

```md
## Welcome
Hello from **space**!
```

## Import <a id="import"></a>

```tsx
import { Code } from '@astrojs/starlight/components';
```

## Usage <a id="usage"></a>

Use the `<Code>` component to render syntax highlighted code, for example when displaying code fetched from external sources.
See the [Expressive Code “Code Component” docs](https://expressive-code.com/key-features/code-component/) for full details on how to use the `<Code>` component and the list of available props.
<!-- tab: MDX -->

```javascript
import { Code } from '@astrojs/starlight/components';
export const exampleCode = `console.log('This could come from a file or CMS!');`;export const fileName = 'example.js';export const highlights = ['file', 'CMS'];
<Code code={exampleCode} lang="js" title={fileName} mark={highlights} />
```
<!-- tab: Markdoc -->

```javascript
{% code   code="console.log('This could come from a file or CMS!');"   lang="js"   title="example.js"   meta="'file' 'CMS'" /%}
```
*پیش‌نمایش*

*example.js*

```js
console.log('This could come from a file or CMS!');
```

### Display imported code <a id="display-imported-code"></a>

In MDX files and Astro components, use [Vite’s `?raw` import suffix](https://vite.dev/guide/assets#importing-asset-as-string) to import any code file as a string.
You can then pass this imported string to the `<Code>` component to include it on your page.
*src/content/docs/example.mdx*

```javascript
import { Code } from '@astrojs/starlight/components';import importedCode from '/tsconfig.json?raw';
<Code code={importedCode} lang="json" title="tsconfig.json" />
```
*پیش‌نمایش*

*tsconfig.json*

```json
{  "extends": "astro/tsconfigs/strict",  "include": [".astro/types.d.ts", "**/*"],  "exclude": ["dist"]}
```

## `<Code>` Props <a id="code-props"></a>

**Implementation:** [`Code.astro`](https://github.com/expressive-code/expressive-code/blob/main/packages/astro-expressive-code/components/Code.astro)
The `<Code>` component accepts all the props documented in the [Expressive Code “Code Component” docs](https://expressive-code.com/key-features/code-component/#available-props).