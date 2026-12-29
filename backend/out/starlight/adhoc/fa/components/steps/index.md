---
title: Steps | Starlight
source_url: https://starlight.astro.build/fa/components/steps
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:39.649295Z'
content_hash: fa12007e74396abeb517d19383f33cf786e3268b7a5a75dde027f0d6236b64bd
breadcrumbs: []
parent: null
order: 132
license: null
---

# Steps <a id="_top"></a>

این محتوا هنوز به زبان شما در دسترس نیست.
To style a numbered list of tasks to create step-by-step guides, use the `<Steps>` component.
*پیش‌نمایش*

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
*پیش‌نمایش*

1. Import the component into your MDX file:

```js
import { Steps } from '@astrojs/starlight/components';
```
2. Wrap `<Steps>` around your ordered list items.

## `<Steps>` Props <a id="steps-props"></a>

**Implementation:** [`Steps.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Steps.astro)
The `<Steps>` component does not accept any props.