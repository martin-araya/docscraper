---
title: Badges | Starlight
source_url: https://starlight.astro.build/pt-br/components/badges
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:26.409715Z'
content_hash: 9a0ee1b1752492bfd9926497bcf254284c31f6fa1c6e3dba9cb14c6826b125ec
breadcrumbs: []
parent: null
order: 388
license: null
---

# Badges <a id="_top"></a>

Este conteúdo não está disponível em sua língua ainda.
To display small pieces of information, such as a status or category, use the `<Badge>` component.
*Preview*
New

## Import <a id="import"></a>

```tsx
import { Badge } from '@astrojs/starlight/components';
```

## Usage <a id="usage"></a>

Display a badge using the `<Badge>` component and pass the content you want to display to the [`text`](#text) attribute of the `<Badge>` component.
By default, the badge will use the theme accent color of your site.
To use a built-in badge color, set the [`variant`](#variant) attribute to one of the supported values.
<!-- tab: MDX -->

```javascript
import { Badge } from '@astrojs/starlight/components';
- <Badge text="Note" variant="note" />- <Badge text="Success" variant="success" />- <Badge text="Tip" variant="tip" />- <Badge text="Caution" variant="caution" />- <Badge text="Danger" variant="danger" />
```
<!-- tab: Markdoc -->

```text
- {% badge text="Note" variant="note" /%}- {% badge text="Success" variant="success" /%}- {% badge text="Tip" variant="tip" /%}- {% badge text="Caution" variant="caution" /%}- {% badge text="Danger" variant="danger" /%}
```
*Preview*

- 
Note

- 
Success

- 
Tip

- 
Caution

- 
Danger


### Use different sizes <a id="use-different-sizes"></a>

Use the [`size`](#size) attribute to control the size of the badge text.
<!-- tab: MDX -->

```javascript
import { Badge } from '@astrojs/starlight/components';
- <Badge text="New" size="small" />- <Badge text="New and improved" size="medium" />- <Badge text="New, improved, and bigger" size="large" />
```
<!-- tab: Markdoc -->

```text
- {% badge text="New" size="small" /%}- {% badge text="New and improved" size="medium" /%}- {% badge text="New, improved, and bigger" size="large" /%}
```
*Preview*

- 
New

- 
New and improved

- 
New, improved, and bigger


### Customize badges <a id="customize-badges"></a>

Customize badges by using any other `<span>` attributes such as `class` or `style` with custom CSS.
<!-- tab: MDX -->

```javascript
import { Badge } from '@astrojs/starlight/components';
<Badge text="Custom" variant="success" style={{ fontStyle: 'italic' }} />
```
<!-- tab: Markdoc -->

```javascript
{% badge text="Custom" variant="success" style="font-style: italic;" /%}
```
*Preview*
Custom

## `<Badge>` Props <a id="badge-props"></a>

**Implementation:** [`Badge.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Badge.astro)
The `<Badge>` component accepts the following props and also any [other `<span>` attributes](https://developer.mozilla.org/en-US/docs/Web/HTML/Global_attributes):
### `text` <a id="text"></a>

**required**  

**type:** `string`
The text content to display in the badge.
### `variant` <a id="variant"></a>

**type:** `'note' | 'danger' | 'success' | 'caution' | 'tip' | 'default'`  

**default:** `'default'`
The badge color variant to use: `note` (blue), `tip` (purple), `danger` (red), `caution` (orange), `success` (green), or `default` (theme accent color).
### `size` <a id="size"></a>

**type:** `'small' | 'medium' | 'large'`
Defines the size of the badge to display.