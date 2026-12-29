---
title: Steps | Starlight
source_url: https://starlight.astro.build/da/components/steps
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:02.223488Z'
content_hash: 948169636a1408630ff3bbdb0b3d0aaed1dd80293898910f7864faf7799b4e85
breadcrumbs: []
parent: null
order: 23
license: null
---

# Steps <a id="_top"></a>

Dette indhold er ikke tilgængeligt i dit sprog endnu.
To style a numbered list of tasks to create step-by-step guides, use the `<Steps>` component.
*Preview*

1. Create a new Starlight project:
[npm](#tab-panel-0-0)[pnpm](#tab-panel-0-1)[Yarn](#tab-panel-0-2)`npm create astro@latest -- --template starlight``pnpm create astro --template starlight``yarn create astro --template starlight`
2. Write your first documentation page.

## Import <a id="import"></a>

```tsx
import { Steps } from '@astrojs/starlight/components';
```

## Usage <a id="usage"></a>

Use the `<Steps>` component to style numbered lists of tasks.
This is useful for more complex step-by-step guides where each step needs to be clearly highlighted.
Wrap `<Steps>` around a standard Markdown ordered list.
All the usual Markdown syntax is applicable inside `<Steps>`.
<!-- tab: MDX -->

```javascript
import { Steps } from '@astrojs/starlight/components';
<Steps>
1. Import the component into your MDX file:
   ``` js   import { Steps } from '@astrojs/starlight/components';   ```
2. Wrap `<Steps>` around your ordered list items.
</Steps>
```
<!-- tab: Markdoc -->

```javascript
{% steps %}
1. Import the component into your MDX file:
   ``` js   import { Steps } from '@astrojs/starlight/components';   ```
2. Wrap `<Steps>` around your ordered list items.
{% /steps %}
```
*Preview*

1. Import the component into your MDX file:

```js
import { Steps } from '@astrojs/starlight/components';
```
2. Wrap `<Steps>` around your ordered list items.

## `<Steps>` Props <a id="steps-props"></a>

**Implementation:** [`Steps.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Steps.astro)
The `<Steps>` component does not accept any props.