---
title: Steps | Starlight
source_url: https://starlight.astro.build/hi/components/steps
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:35.033244Z'
content_hash: 40bd60aab1485b75243b7f139b271d8708c6d7d0a5ff3a735760375df006112c
breadcrumbs: []
parent: null
order: 215
license: null
---

# Steps <a id="_top"></a>

यह कंटेंट अभी तक आपकी भाषा में उपलब्ध नहीं है।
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