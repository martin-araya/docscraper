---
title: Card Grids | Starlight
source_url: https://starlight.astro.build/it/components/card-grids
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:17.155726Z'
content_hash: 9c91ab98318688b886da7604f57d577611a3f6d0f883ed304bcdd6a827a36d90
breadcrumbs: []
parent: null
order: 280
license: null
---

# Card Grids <a id="_top"></a>

Questi contenuti non sono ancora disponibili nella tua lingua.
To wrap multiple [`<Card>`](/components/cards/) or [`<LinkCard>`](/components/link-cards/) components in a grid, use the`<CardGrid>` component.
*Preview*

Stars
Sirius, Vega, Betelgeuse
Moons
Io, Europa, Ganymede
## Import <a id="import"></a>

```tsx
import { CardGrid } from '@astrojs/starlight/components';
```

## Usage <a id="usage"></a>

### Group cards <a id="group-cards"></a>

Display multiple [`<Card>`](/components/cards/) components side-by-side when there’s enough space by grouping them using the `<CardGrid>` component.
<!-- tab: MDX -->

```javascript
import { Card, CardGrid } from '@astrojs/starlight/components';
<CardGrid>  <Card title="Check this out" icon="open-book">    Interesting content you want to highlight.  </Card>  <Card title="Other feature" icon="information">    More information you want to share.  </Card></CardGrid>
```
<!-- tab: Markdoc -->

```javascript
{% cardgrid %}{% card title="Check this out" icon="open-book" %}Interesting content you want to highlight.{% /card %}
{% card title="Other feature" icon="information" %}More information you want to share.{% /card %}{% /cardgrid %}
```
*Preview*

Check this out
Interesting content you want to highlight.
Other feature
More information you want to share.
### Group link cards <a id="group-link-cards"></a>

Display multiple [`<LinkCard>`](/components/link-cards/) components side-by-side when there’s enough space by grouping them using the `<CardGrid>` component.
<!-- tab: MDX -->

```javascript
import { LinkCard, CardGrid } from '@astrojs/starlight/components';
<CardGrid>  <LinkCard title="Authoring Markdown" href="/guides/authoring-content/" />  <LinkCard title="Components" href="/components/using-components/" /></CardGrid>
```
<!-- tab: Markdoc -->

```javascript
{% cardgrid %}{% linkcard title="Authoring Markdown" href="/guides/authoring-content/" /%}
{% linkcard title="Components" href="/components/using-components/" /%}{% /cardgrid %}
```
*Preview*
[Authoring Markdown](/guides/authoring-content/)
[Components](/components/using-components/)

### Stagger cards <a id="stagger-cards"></a>

Shift the second column of the grid vertically to add visual interest by adding the [`stagger`](#stagger) attribute to the `<CardGrid>` component.
This attribute is useful on your home page to display your project’s key features.
<!-- tab: MDX -->

```javascript
import { Card, CardGrid } from '@astrojs/starlight/components';
<CardGrid stagger>  <Card title="Check this out" icon="open-book">    Interesting content you want to highlight.  </Card>  <Card title="Other feature" icon="information">    More information you want to share.  </Card></CardGrid>
```
<!-- tab: Markdoc -->

```javascript
{% cardgrid stagger=true %}{% card title="Check this out" icon="open-book" %}Interesting content you want to highlight.{% /card %}
{% card title="Other feature" icon="information" %}More information you want to share.{% /card %}{% /cardgrid %}
```
*Preview*

Check this out
Interesting content you want to highlight.
Other feature
More information you want to share.
## `<CardGrid>` Props <a id="cardgrid-props"></a>

**Implementation:** [`CardGrid.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/CardGrid.astro)
The `<CardGrid>` component accepts the following props:
### `stagger` <a id="stagger"></a>

**type:** `boolean`
Defines whether to stagger the cards in the grid or not.