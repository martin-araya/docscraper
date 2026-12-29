---
title: Icons | Starlight
source_url: https://starlight.astro.build/it/components/icons
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:53.183184Z'
content_hash: bd7f8c636a3fed22db4f83db5692382f43927c7539708e578b897e37c12212c4
breadcrumbs: []
parent: null
order: 284
license: null
---

# Icons <a id="_top"></a>

Questi contenuti non sono ancora disponibili nella tua lingua.
To display icons from Starlight’s [built-in icon set](/reference/icons/#all-icons), use the `<Icon>` component.
*Preview*

## Import <a id="import"></a>

```tsx
import { Icon } from '@astrojs/starlight/components';
```

## Usage <a id="usage"></a>

Display an icon using the `<Icon>` component.
An icon requires a [`name`](#name) set to [one of Starlight’s built-in icons](/reference/icons/#all-icons) and can optionally include a [`label`](#label) to provide context for screen readers.
<!-- tab: MDX -->

```javascript
import { Icon } from '@astrojs/starlight/components';
<Icon name="star" /><Icon name="starlight" label="The Starlight logo" />
```
<!-- tab: Markdoc -->

```javascript
{% icon name="star" /%}{% icon name="starlight" label="The Starlight logo" /%}
```
*Preview*

### Customize icons <a id="customize-icons"></a>

The [`size`](#size) and [`color`](#color) attributes can be used to adjust the icon’s appearance using CSS units and color values.
The [`class`](#class) attribute can be used to add custom CSS classes to the icon.
<!-- tab: MDX -->

```javascript
import { Icon } from '@astrojs/starlight/components';
<Icon name="star" color="goldenrod" size="2rem" /><Icon name="rocket" color="var(--sl-color-text-accent)" />
```
<!-- tab: Markdoc -->

```javascript
{% icon name="star" color="goldenrod" size="2rem" /%}{% icon name="rocket" color="var(--sl-color-text-accent)" /%}
```
*Preview*

## `<Icon>` Props <a id="icon-props"></a>

**Implementation:** [`Icon.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Icon.astro)
The `<Icon>` component accepts the following props:
### `name` <a id="name"></a>

**required**  

**type:** [`StarlightIcon`](/reference/icons/#starlighticon-type)
The name of the icon to display set to [one of Starlight’s built-in icons](/reference/icons/#all-icons).
### `label` <a id="label"></a>

**type:** `string`
An optional label to provide context for assistive technologies, such as screen readers.
When `label` is not set, the icon will be completely hidden from assistive technologies.
In this case, make sure the context is still understandable without the icon.
For example, a link containing only the icon **must** include the `label` attribute in order to be accessible, but if a link contains text and the icon is purely decorative, omitting the `label` may make sense.
### `size` <a id="size"></a>

**type:** `string`
The size of the icon using CSS units.
### `color` <a id="color"></a>

**type:** `string`
The color of the icon using a CSS color value.
### `class` <a id="class"></a>

**type:** `string`
Custom CSS classes to add to the icon.