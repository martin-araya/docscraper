---
title: Asides | Starlight
source_url: https://starlight.astro.build/it/components/asides
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:05.141489Z'
content_hash: 8fc11bbe4d6216b80f58b957e45afdd4ecf1a283d27a554b3b3d466895fef6ad
breadcrumbs: []
parent: null
order: 278
license: null
---

# Asides <a id="_top"></a>

Questi contenuti non sono ancora disponibili nella tua lingua.
To display secondary information alongside a page’s main content, use the `<Aside>` component.
*Preview*

## Import <a id="import"></a>

```tsx
import { Aside } from '@astrojs/starlight/components';
```

## Usage <a id="usage"></a>

Display an aside (also known as “admonitions” or “callouts”) using the `<Aside>` component.
An `<Aside>` can have an optional [`type`](#type) attribute, which controls the aside’s color, icon, and default title.
<!-- tab: MDX -->

```javascript
import { Aside } from '@astrojs/starlight/components';
<Aside>Some content in an aside.</Aside>
<Aside type="caution">Some cautionary content.</Aside>
<Aside type="tip">
Other content is also supported in asides.
``` js// A code snippet, for example.```
</Aside>
<Aside type="danger">Do not give your password to anyone.</Aside>
```
<!-- tab: Markdoc -->

```javascript
{% aside %}Some content in an aside.{% /aside %}
{% aside type="caution" %}Some cautionary content.{% /aside %}
{% aside type="tip" %}Other content is also supported in asides.
``` js// A code snippet, for example.```{% /aside %}
{% aside type="danger" %}Do not give your password to anyone.{% /aside %}
```
*Preview*

Starlight also provides a custom syntax for rendering asides in Markdown and MDX as an alternative to the `<Aside>` component.
See the [“Authoring Content in Markdown”](/guides/authoring-content/#asides) guide for details of the custom syntax.
### Use custom titles <a id="use-custom-titles"></a>

Override the default aside titles by using the [`title`](#title) attribute.
<!-- tab: MDX -->

```javascript
import { Aside } from '@astrojs/starlight/components';
<Aside type="caution" title="Watch out!">  A warning aside *with* a custom title.</Aside>
```
<!-- tab: Markdoc -->

```javascript
{% aside type="caution" title="Watch out!" %}A warning aside *with* a custom title.{% /aside %}
```
*Preview*

### Use custom icons <a id="use-custom-icons"></a>

Override the default aside icons by using the [`icon`](#icon) attribute set to the name of [one of Starlight’s built-in icons](/reference/icons/#all-icons).
<!-- tab: MDX -->

```javascript
import { Aside } from '@astrojs/starlight/components';
<Aside type="tip" icon="starlight">  A tip aside *with* a custom icon.</Aside>
```
<!-- tab: Markdoc -->

```javascript
{% aside type="tip" icon="starlight" %}A tip aside *with* a custom icon.{% /aside %}
```
*Preview*

## `<Aside>` Props <a id="aside-props"></a>

**Implementation:** [`Aside.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Aside.astro)
The `<Aside>` component accepts the following props:
### `type` <a id="type"></a>

**type:** `'note' | 'tip' | 'caution' | 'danger'`  

**default:** `'note'`
The type of aside to display:
- `note` asides (the default) are blue and display an information icon.
- `tip` asides are purple and display a rocket icon.
- `caution` asides are yellow and display a triangular warning icon.
- `danger` asides are red and display an octagonal warning icon.

### `title` <a id="title"></a>

**type:** `string`
The title of the aside to display.
If `title` is not set, the default title for the current aside `type` will be used.
### `icon` <a id="icon"></a>

**type:** [`StarlightIcon`](/reference/icons/#starlighticon-type)
An aside can include an `icon` attribute set to the name of [one of Starlight’s built-in icons](/reference/icons/#all-icons).