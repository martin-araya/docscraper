---
title: Link Buttons | Starlight
source_url: https://starlight.astro.build/it/components/link-buttons
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:39.031869Z'
content_hash: f62621252042045e25c86c3b2598e074319103117cb940ae1c3946d8978f8323
breadcrumbs: []
parent: null
order: 285
license: null
---

# Link Buttons <a id="_top"></a>

Questi contenuti non sono ancora disponibili nella tua lingua.
To display visually distinct call-to-action links, use the `<LinkButton>` component.
*Preview*
[Read the docs](/getting-started/)

## Import <a id="import"></a>

```tsx
import { LinkButton } from '@astrojs/starlight/components';
```

## Usage <a id="usage"></a>

Use the `<LinkButton>` component to display a visually distinct call-to-action link.
A link button is useful for directing users to the most relevant or actionable content and is often used on landing pages.
A `<LinkButton>` requires an [`href`](#href) attribute.
Optionally, customize the appearance of the link button using the [`variant`](#variant) attribute, which can be set to `primary` (the default), `secondary`, or `minimal`.
<!-- tab: MDX -->

```javascript
import { LinkButton } from '@astrojs/starlight/components';
<LinkButton href="/getting-started/">Get started</LinkButton><LinkButton href="/reference/configuration/" variant="secondary">  Configuration Reference</LinkButton>
```
<!-- tab: Markdoc -->

```javascript
{% linkbutton href="/getting-started/" %}Get started{% /linkbutton %}
{% linkbutton href="/reference/configuration/" variant="secondary" %}Configuration Reference{% /linkbutton %}
```
*Preview*
[Get started](/getting-started/)
[Configuration Reference](/reference/configuration/)

### Add icons to link buttons <a id="add-icons-to-link-buttons"></a>

Include an icon in a link button using the [`icon`](#icon) attribute set to the name of [one of Starlight’s built-in icons](/reference/icons/#all-icons).
The [`iconPlacement`](#iconplacement) attribute can be used to place the icon before the text by setting it to `start` (defaults to `end`).
<!-- tab: MDX -->

```javascript
import { LinkButton } from '@astrojs/starlight/components';
<LinkButton  href="https://docs.astro.build"  variant="secondary"  icon="external"  iconPlacement="start">  Related: Astro</LinkButton>
```
<!-- tab: Markdoc -->

```javascript
{% linkbutton   href="https://docs.astro.build"   variant="secondary"   icon="external"   iconPlacement="start" %}Related: Astro{% /linkbutton %}
```
*Preview*
[Related: Astro](https://docs.astro.build)

## `<LinkButton>` Props <a id="linkbutton-props"></a>

**Implementation:** [`LinkButton.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/LinkButton.astro)
The `<LinkButton>` component accepts the following props and also any [other `<a>` attributes](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/a):
### `href` <a id="href"></a>

**required**  

**type:** `string`
The URL that the link button points to.
### `variant` <a id="variant"></a>

**type:** `'primary' | 'secondary' | 'minimal'`  

**default:** `'primary'`
The appearance of the link button.
Set to `primary` for a prominent call-to-action link using the theme’s accent color, `secondary` for a less prominent link, or `minimal` for a link with minimal styling.
### `icon` <a id="icon"></a>

**type:** `string`
A link button can include an `icon` attribute set to the name of [one of Starlight’s built-in icons](/reference/icons/#all-icons).
### `iconPlacement` <a id="iconplacement"></a>

**type:** `'start' | 'end'`  

**default:** `'end'`
Determines the placement of the icon in relation to the link button text.