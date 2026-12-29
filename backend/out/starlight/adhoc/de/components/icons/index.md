---
title: Symbole | Starlight
source_url: https://starlight.astro.build/de/components/icons
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:02.151948Z'
content_hash: 830533cc581795d65d6eaf5b51ff386c0bde27f0f30b74b362a0d0c269722be6
breadcrumbs: []
parent: null
order: 56
license: null
---

# Symbole <a id="_top"></a>

Um Symbole aus Starlights [eingebautem Symbol-Set](/de/reference/icons/#alle-symbole) anzuzeigen, verwende die `<Icon>`-Komponente.
*Vorschau*

## Import <a id="import"></a>

```tsx
import { Icon } from '@astrojs/starlight/components';
```

## Verwendung <a id="verwendung"></a>

Zeige ein Symbol mit der `<Icon>`-Komponente an.
Ein Symbol benötigt einen [`name`](#name), der auf [eines der in Starlight integrierten Symbole](/de/reference/icons/#alle-symbole) gesetzt ist, und kann optional ein [`label`](#label) enthalten, um Kontext für Screenreader zu liefern.
<!-- tab: MDX -->

```javascript
import { Icon } from '@astrojs/starlight/components';
<Icon name="star" /><Icon name="starlight" label="Das Starlight-Logo" />
```
<!-- tab: Markdoc -->

```javascript
{% icon name="star" /%}{% icon name="starlight" label="Das Starlight-Logo" /%}
```
*Vorschau*

### Anpassen von Symbolen <a id="anpassen-von-symbolen"></a>

Die Attribute [`size`](#size) und [`color`](#color) können verwendet werden, um das Aussehen des Symbols mit CSS-Einheiten und Farbwerten anzupassen.
Das Attribut [`class`](#class) kann verwendet werden, um dem Symbol eigene CSS-Klassen hinzuzufügen.
<!-- tab: MDX -->

```javascript
import { Icon } from '@astrojs/starlight/components';
<Icon name="star" color="goldenrod" size="2rem" /><Icon name="rocket" color="var(--sl-color-text-accent)" />
```
<!-- tab: Markdoc -->

```javascript
{% icon name="star" color="goldenrod" size="2rem" /%}{% icon name="rocket" color="var(--sl-color-text-accent)" /%}
```
*Vorschau*

## `<Icon>`-Eigenschaften <a id="icon-eigenschaften"></a>

**Implementation:** [`Icon.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Icon.astro)
Die `<Icon>`-Komponente akzeptiert die folgenden Eigenschaften:
### `name` <a id="name"></a>

**Erforderlich**  

**Typ:** [`StarlightIcon`](/de/reference/icons/#starlighticon-typ)
Der Name des anzuzeigenden Symbols wird auf [eines der in Starlight integrierten Symbole](/de/reference/icons/#alle-symbole) gesetzt.
### `label` <a id="label"></a>

**Typ:** `string`
Eine optionale Beschriftung, die den Kontext für unterstützende Technologien wie Bildschirm­lesegeräte liefert.
Wenn `label` nicht gesetzt ist, wird das Symbol von assistiven Technologien vollständig ausgeblendet.
In diesem Fall ist darauf zu achten, dass der Kontext auch ohne das Symbol verständlich ist.
Ein Link, der nur das Symbol enthält, **muss** das Attribut `label` enthalten, um zugänglich zu sein, aber wenn ein Link Text enthält und das Symbol rein dekorativ ist, kann es sinnvoll sein, das `label` wegzulassen.
### `size` <a id="size"></a>

**Typ:** `string`
Die Größe des Symbols in CSS-Einheiten.
### `color` <a id="color"></a>

**Typ:** `string`
Die Farbe des Symbols unter Verwendung eines CSS-Farbwerts.
### `class` <a id="class"></a>

**Typ:** `string`
Benutzerdefinierte CSS-Klassen, die dem Symbol hinzugefügt werden können.