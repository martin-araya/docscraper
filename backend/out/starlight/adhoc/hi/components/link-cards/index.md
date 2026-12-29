---
title: Link Cards | Starlight
source_url: https://starlight.astro.build/hi/components/link-cards
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:36.301685Z'
content_hash: 00e0c91f1f122179ac4b7f4f415212574d5b23891f0635946ba71e4e56a3a0cb
breadcrumbs: []
parent: null
order: 214
license: null
---

# Link Cards <a id="_top"></a>

यह कंटेंट अभी तक आपकी भाषा में उपलब्ध नहीं है।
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