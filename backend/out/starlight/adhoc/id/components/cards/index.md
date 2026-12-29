---
title: Cards | Starlight
source_url: https://starlight.astro.build/id/components/cards
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:37.047317Z'
content_hash: efa42ae3f9bf6c0b33347244bdf9636d831e23fbc734c11af55686185a7e755d
breadcrumbs: []
parent: null
order: 245
license: null
---

# Cards <a id="_top"></a>

Konten ini belum tersedia dalam bahasa Anda.
To display content in a box matching Starlight’s styles, use the `<Card>` component.
*Preview*

Moons
Io, Europa, Ganymede
## Import <a id="import"></a>

```tsx
import { Card } from '@astrojs/starlight/components';
```

## Usage <a id="usage"></a>

Display a card using the `<Card>` component and provide a [`title`](#title) for the card.
<!-- tab: MDX -->

```javascript
import { Card } from '@astrojs/starlight/components';
<Card title="Check this out">Interesting content you want to highlight.</Card>
```
<!-- tab: Markdoc -->

```javascript
{% card title="Check this out" %}Interesting content you want to highlight.{% /card %}
```
*Preview*

Check this out
Interesting content you want to highlight.
### Add icons to cards <a id="add-icons-to-cards"></a>

Include an icon in a card using the [`icon`](#icon) attribute set to the name of [one of Starlight’s built-in icons](/reference/icons/#all-icons).
<!-- tab: MDX -->

```javascript
import { Card } from '@astrojs/starlight/components';
<Card title="Stars" icon="star">  Sirius, Vega, Betelgeuse</Card>
```
<!-- tab: Markdoc -->

```javascript
{% card title="Stars" icon="star" %}Sirius, Vega, Betelgeuse{% /card %}
```
*Preview*

Stars
Sirius, Vega, Betelgeuse
### Group cards <a id="group-cards"></a>

Display multiple cards side-by-side when there’s enough space by grouping them using the [`<CardGrid>`](/components/card-grids/) component.
See the [“Group cards”](/components/card-grids/#group-cards) guide for an example.
## `<Card>` Props <a id="card-props"></a>

**Implementation:** [`Card.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Card.astro)
The `<Card>` component accepts the following props:
### `title` <a id="title"></a>

**required**  

**type:** `string`
The title of the card to display.
### `icon` <a id="icon"></a>

**type:** `string`
A card can include an `icon` attribute set to the name of [one of Starlight’s built-in icons](/reference/icons/#all-icons).