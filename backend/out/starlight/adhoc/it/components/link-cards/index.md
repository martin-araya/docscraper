---
title: Link Cards | Starlight
source_url: https://starlight.astro.build/it/components/link-cards
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:37.779562Z'
content_hash: e8033b14a757b3895e80cc9e892c3d52a89ae846a6c7d6b5ab04ef29be0d5c5d
breadcrumbs: []
parent: null
order: 286
license: null
---

# Link Cards <a id="_top"></a>

Questi contenuti non sono ancora disponibili nella tua lingua.
To display links to different pages prominently, use the `<LinkCard>` component.
*Preview*
[Customizing Starlight](/guides/customization/)Learn how to make your Starlight site your own with custom styles, fonts, and more.

## Import <a id="import"></a>

```tsx
import { LinkCard } from '@astrojs/starlight/components';
```

## Usage <a id="usage"></a>

Display a link prominently using the `<LinkCard>` component.
Each `<LinkCard>` requires a [`title`](#title) and an [`href`](#href) attribute.
<!-- tab: MDX -->

```javascript
import { LinkCard } from '@astrojs/starlight/components';
<LinkCard title="Authoring Markdown" href="/guides/authoring-content/" />
```
<!-- tab: Markdoc -->

```javascript
{% linkcard title="Authoring Markdown" href="/guides/authoring-content/" /%}
```
*Preview*
[Authoring Markdown](/guides/authoring-content/)

### Add a link description <a id="add-a-link-description"></a>

Add a short description to a link card using the [`description`](#description) attribute.
<!-- tab: MDX -->

```javascript
import { LinkCard } from '@astrojs/starlight/components';
<LinkCard  title="Internationalization"  href="/guides/i18n/"  description="Configure Starlight to support multiple languages."/>
```
<!-- tab: Markdoc -->

```javascript
{% linkcard   title="Internationalization"   href="/guides/i18n/"   description="Configure Starlight to support multiple languages." /%}
```
*Preview*
[Internationalization](/guides/i18n/)Configure Starlight to support multiple languages.

### Group link cards <a id="group-link-cards"></a>

Display multiple link cards side-by-side when there’s enough space by grouping them using the [`<CardGrid>`](/components/card-grids/) component.
See the [“Group link cards”](/components/card-grids/#group-link-cards) guide for an example.
## `<LinkCard>` Props <a id="linkcard-props"></a>

**Implementation:** [`LinkCard.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/LinkCard.astro)
The `<LinkCard>` component accepts the following props, as well as all other [`<a>` element attributes](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/a):
### `title` <a id="title"></a>

**required**  

**type:** `string`
The title of the link card to display.
### `href` <a id="href"></a>

**required**  

**type:** `string`
The URL to link to when the card is interacted with.
### `description` <a id="description"></a>

**type:** `string`
An optional description to display below the title.