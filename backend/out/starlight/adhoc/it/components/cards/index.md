---
title: Cards | Starlight
source_url: https://starlight.astro.build/it/components/cards
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:48.589633Z'
content_hash: 1b33e0250cd7f034a63e1679cfbefbbf0bb67a8af7d310b9b5448c065af8db4a
breadcrumbs: []
parent: null
order: 281
license: null
---

# Cards <a id="_top"></a>

Questi contenuti non sono ancora disponibili nella tua lingua.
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