---
title: Registerkarten | Starlight
source_url: https://starlight.astro.build/de/components/tabs
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:38.554576Z'
content_hash: de34f94a334365050259bddd9d037f6a17a2b62d424434211c2c570fb686c23d
breadcrumbs: []
parent: null
order: 60
license: null
---

# Registerkarten <a id="_top"></a>

Um eine Oberfläche mit Registerkarten zu erstellen, verwende die `<Tabs>`- und `<TabItem>`-Komponenten.
Registerkarten sind nützlich, um gleichwertige Informationen zu gruppieren, wenn ein Nutzer nur eine von mehreren Optionen sehen muss.
*Vorschau*

<!-- tab: Sterne -->
Sirius, Wega, Betelgeuse
<!-- tab: Monde -->
Io, Europa, Ganymed

## Import <a id="import"></a>

```tsx
import { Tabs, TabItem } from '@astrojs/starlight/components';
```

## Verwendung <a id="verwendung"></a>

Zeige eine Oberfläche mit Registerkarten an, indem du die `<Tabs>`- und `<TabItem>`-Komponenten verwendest.
Jedes `<TabItem>` muss ein [`label`](#label) haben, um es den Benutzern anzuzeigen.
<!-- tab: MDX -->

```javascript
import { Tabs, TabItem } from '@astrojs/starlight/components';
<Tabs>  <TabItem label="Sterne">Sirius, Wega, Betelgeuse</TabItem>  <TabItem label="Monde">Io, Europa, Ganymed</TabItem></Tabs>
```
<!-- tab: Markdoc -->

```javascript
{% tabs %}{% tabitem label="Sterne" %}Sirius, Wega, Betelgeuse{% /tabitem %}
{% tabitem label="Monde" %}Io, Europa, Ganymed{% /tabitem %}{% /tabs %}
```
*Vorschau*

<!-- tab: Sterne -->
Sirius, Wega, Betelgeuse
<!-- tab: Monde -->
Io, Europa, Ganymed

### Registerkarten synchronisieren <a id="registerkarten-synchronisieren"></a>

Halte mehrere Registerkarten­gruppen synchron, indem du das Attribut [`syncKey`](#synckey) hinzufügst.
Alle `<Tabs>` auf einer Seite mit demselben Wert für `syncKey` zeigen dasselbe aktive Label an.
Auf diese Weise kann dein Leser eine Auswahl treffen (z. B. sein Betriebssystem oder den Paketmanager), die dann beim Navigieren durch die Seiten beibehalten wird.
Um zusammenhängende Tabs zu synchronisieren, füge eine identische `syncKey`-Eigenschaft zu jeder `<Tabs>`-Komponente hinzu und stelle sicher, dass sie alle die gleichen `<TabItem>`-Beschriftungen verwenden:
<!-- tab: MDX -->

```javascript
import { Tabs, TabItem } from '@astrojs/starlight/components';
_Ein paar Sterne:_
<Tabs syncKey="constellations">  <TabItem label="Orion">Bellatrix, Rigel, Betelgeuse</TabItem>  <TabItem label="Zwillinge">Pollux, Castor A, Castor B</TabItem></Tabs>
_Ein paar Exoplaneten:_
<Tabs syncKey="constellations">  <TabItem label="Orion">HD 34445 b, Gliese 179 b, Wasp-82 b</TabItem>  <TabItem label="Zwillinge">Pollux b, HAT-P-24b, HD 50554 b</TabItem></Tabs>
```
<!-- tab: Markdoc -->

```text
_Ein paar Sterne:_
{% tabs syncKey="constellations" %}{% tabitem label="Orion" %}Bellatrix, Rigel, Betelgeuse{% /tabitem %}
{% tabitem label="Zwillinge" %}Pollux, Castor A, Castor B{% /tabitem %}{% /tabs %}
_Ein paar Exoplaneten:_
{% tabs syncKey="constellations" %}{% tabitem label="Orion" %}HD 34445 b, Gliese 179 b, Wasp-82 b{% /tabitem %}
{% tabitem label="Zwillinge" %}Pollux b, HAT-P-24b, HD 50554 b{% /tabitem %}{% /tabs %}
```
*Vorschau*

*Ein paar Sterne:*
<!-- tab: Orion -->
Bellatrix, Rigel, Betelgeuse
<!-- tab: Zwillinge -->
Pollux, Castor A, Castor B

*Ein paar Exoplaneten:*
<!-- tab: Orion -->
HD 34445 b, Gliese 179 b, Wasp-82 b
<!-- tab: Zwillinge -->
Pollux b, HAT-P-24b, HD 50554 b

### Hinzufügen von Symbolen zu Registerkarten <a id="hinzufügen-von-symbolen-zu-registerkarten"></a>

Füge ein Symbol in ein Tab-Element ein, indem du das Attribut [`icon`](#icon) auf den Namen [eines der in Starlight eingebauten Symbole](/de/reference/icons/#alle-symbole) setzt, um ein Symbol neben dem Label anzuzeigen.
<!-- tab: MDX -->

```javascript
import { Tabs, TabItem } from '@astrojs/starlight/components';
<Tabs>  <TabItem label="Sterne" icon="star">    Sirius, Wega, Betelgeuse  </TabItem>  <TabItem label="Monde" icon="moon">    Io, Europa, Ganymed  </TabItem></Tabs>
```
<!-- tab: Markdoc -->

```javascript
{% tabs %}{% tabitem label="Sterne" icon="star" %}Sirius, Wega, Betelgeuse{% /tabitem %}
{% tabitem label="Monde" icon="moon" %}Io, Europa, Ganymed{% /tabitem %}{% /tabs %}
```
*Vorschau*

<!-- tab: Sterne -->

Sirius, Wega, Betelgeuse
<!-- tab: Monde -->

Io, Europa, Ganymed
## `<Tabs>`-Eigenschaften <a id="tabs-eigenschaften"></a>

**Implementation:** [`Tabs.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Tabs.astro)
Die `<Tabs>`-Komponente fasst mehrere `<TabItem>`-Komponenten zusammen und akzeptiert die folgenden Eigenschaften:
### `syncKey` <a id="synckey"></a>

**Typ:** `string`
Ein Schlüssel, der verwendet wird, um mehrere Registerkarten­gruppen über mehrere Seiten hinweg zu synchronisieren.
## `<TabItem>`-Eigenschaften <a id="tabitem-eigenschaften"></a>

**Implementation:** [`TabItem.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/TabItem.astro)
Ein Satz von Tabs besteht aus Tab-Elementen, die jeweils die folgenden Eigenschaften haben:
### `label` <a id="label"></a>

**Erforderlich**  

**Typ:** `string`
Eine Registerkarte muss ein Attribut `label` enthalten, das auf den Text gesetzt ist, der in der Registerkarte angezeigt werden soll.
### `icon` <a id="icon"></a>

**Typ:** `string`
Jedes Tab-Element kann ein `icon`-Attribut enthalten, das auf den Namen [eines von Starlights eingebauten Symbolen](/de/reference/icons/#alle-symbole) gesetzt ist, um ein Symbol neben dem Label anzuzeigen.