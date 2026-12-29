---
title: Tabs | Starlight
source_url: https://starlight.astro.build/it/components/tabs
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:02.865212Z'
content_hash: 36b51e4b3b4a95fb6e8d14d85f50993f8707ab3fede7c0017149f006c06da276
breadcrumbs: []
parent: null
order: 288
license: null
---

# Tabs <a id="_top"></a>

Questi contenuti non sono ancora disponibili nella tua lingua.
To create a tabbed interface use the `<Tabs>` and `<TabItem>` components.
Tabs are useful for grouping equivalent information where a user only needs to see one of several options.
*Preview*

<!-- tab: Stars -->
Sirius, Vega, Betelgeuse
<!-- tab: Moons -->
Io, Europa, Ganymede

## Import <a id="import"></a>

```tsx
import { Tabs, TabItem } from '@astrojs/starlight/components';
```

## Usage <a id="usage"></a>

Display a tabbed interface using the `<Tabs>` and `<TabItem>` components.
Each `<TabItem>` must have a [`label`](#label) to display to users.
<!-- tab: MDX -->

```javascript
import { Tabs, TabItem } from '@astrojs/starlight/components';
<Tabs>  <TabItem label="Stars">Sirius, Vega, Betelgeuse</TabItem>  <TabItem label="Moons">Io, Europa, Ganymede</TabItem></Tabs>
```
<!-- tab: Markdoc -->

```javascript
{% tabs %}{% tabitem label="Stars" %}Sirius, Vega, Betelgeuse{% /tabitem %}
{% tabitem label="Moons" %}Io, Europa, Ganymede{% /tabitem %}{% /tabs %}
```
*Preview*

<!-- tab: Stars -->
Sirius, Vega, Betelgeuse
<!-- tab: Moons -->
Io, Europa, Ganymede

### Sync tabs <a id="sync-tabs"></a>

Keep multiple tab groups synchronized by adding the [`syncKey`](#synckey) attribute.
All `<Tabs>` on a page with the same `syncKey` value will display the same active label.
This allows your reader to choose once (e.g. their operating system or package manager), and see their choice persisted across page navigations.
To synchronize related tabs, add an identical `syncKey` property to each `<Tabs>` component and ensure that they all use the same `<TabItem>` labels:
<!-- tab: MDX -->

```javascript
import { Tabs, TabItem } from '@astrojs/starlight/components';
_Some stars:_
<Tabs syncKey="constellations">  <TabItem label="Orion">Bellatrix, Rigel, Betelgeuse</TabItem>  <TabItem label="Gemini">Pollux, Castor A, Castor B</TabItem></Tabs>
_Some exoplanets:_
<Tabs syncKey="constellations">  <TabItem label="Orion">HD 34445 b, Gliese 179 b, Wasp-82 b</TabItem>  <TabItem label="Gemini">Pollux b, HAT-P-24b, HD 50554 b</TabItem></Tabs>
```
<!-- tab: Markdoc -->

```text
_Some stars:_
{% tabs syncKey="constellations" %}{% tabitem label="Orion" %}Bellatrix, Rigel, Betelgeuse{% /tabitem %}
{% tabitem label="Gemini" %}Pollux, Castor A, Castor B{% /tabitem %}{% /tabs %}
_Some exoplanets:_
{% tabs syncKey="constellations" %}{% tabitem label="Orion" %}HD 34445 b, Gliese 179 b, Wasp-82 b{% /tabitem %}
{% tabitem label="Gemini" %}Pollux b, HAT-P-24b, HD 50554 b{% /tabitem %}{% /tabs %}
```
*Preview*

*Some stars:*
<!-- tab: Orion -->
Bellatrix, Rigel, Betelgeuse
<!-- tab: Gemini -->
Pollux, Castor A, Castor B

*Some exoplanets:*
<!-- tab: Orion -->
HD 34445 b, Gliese 179 b, Wasp-82 b
<!-- tab: Gemini -->
Pollux b, HAT-P-24b, HD 50554 b

### Add icons to tabs <a id="add-icons-to-tabs"></a>

Include an icon in a tab item using the [`icon`](#icon) attribute set to the name of [one of Starlight’s built-in icons](/reference/icons/#all-icons) to display an icon next to the label.
<!-- tab: MDX -->

```javascript
import { Tabs, TabItem } from '@astrojs/starlight/components';
<Tabs>  <TabItem label="Stars" icon="star">    Sirius, Vega, Betelgeuse  </TabItem>  <TabItem label="Moons" icon="moon">    Io, Europa, Ganymede  </TabItem></Tabs>
```
<!-- tab: Markdoc -->

```javascript
{% tabs %}{% tabitem label="Stars" icon="star" %}Sirius, Vega, Betelgeuse{% /tabitem %}
{% tabitem label="Moons" icon="moon" %}Io, Europa, Ganymede{% /tabitem %}{% /tabs %}
```
*Preview*

<!-- tab: Stars -->

Sirius, Vega, Betelgeuse
<!-- tab: Moons -->

Io, Europa, Ganymede
## `<Tabs>` Props <a id="tabs-props"></a>

**Implementation:** [`Tabs.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Tabs.astro)
The `<Tabs>` component groups multiple `<TabItem>` components together and accepts the following props:
### `syncKey` <a id="synckey"></a>

**type:** `string`
A key used to keep multiple tab groups synchronized across multiple pages.
## `<TabItem>` Props <a id="tabitem-props"></a>

**Implementation:** [`TabItem.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/TabItem.astro)
A set of tabs is composed of tab items, each with the following props:
### `label` <a id="label"></a>

**required**  

**type:** `string`
A tab item must include a `label` attribute set to the text that will be displayed in the tab.
### `icon` <a id="icon"></a>

**type:** `string`
Each tab item can include an `icon` attribute set to the name of [one of Starlight’s built-in icons](/reference/icons/#all-icons) to display an icon next to the label.