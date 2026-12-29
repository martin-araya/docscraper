---
title: Karten | Starlight
source_url: https://starlight.astro.build/de/components/cards
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:36.673345Z'
content_hash: b89509123a1ed6c0334a05ff731eaba9b700b7b988161faf305c921cac54d77a
breadcrumbs: []
parent: null
order: 53
license: null
---

# Karten <a id="_top"></a>

Um Inhalte in einer Box anzuzeigen, die den Styles von Starlight entspricht, verwende die `<Card>`-Komponente.
*Vorschau*

Monde
Io, Europa, Ganymed
## Import <a id="import"></a>

```tsx
import { Card } from '@astrojs/starlight/components';
```

## Verwendung <a id="verwendung"></a>

Zeige eine Karte an, indem du die `<Card>`-Komponente verwendest und einen [`title`](#title) für die Karte angibst.
<!-- tab: MDX -->

```javascript
import { Card } from '@astrojs/starlight/components';
<Card title="Schau dir das an">  Interessante Inhalte, die du hervorheben möchtest.</Card>
```
<!-- tab: Markdoc -->

```javascript
{% card title="Schau dir das an" %}Interessante Inhalte, die du hervorheben möchtest.{% /card %}
```
*Vorschau*

Schau dir das an
Interessante Inhalte, die du hervorheben möchtest.
### Hinzufügen von Symbolen zu Karten <a id="hinzufügen-von-symbolen-zu-karten"></a>

Füge ein Symbol in eine Karte ein, indem du das Attribut [`icon`](#icon) auf den Namen [eines der in Starlight integrierten Symbole](/de/reference/icons/#alle-symbole) setzt.
<!-- tab: MDX -->

```javascript
import { Card } from '@astrojs/starlight/components';
<Card title="Sterne" icon="star">  Sirius, Wega, Betelgeuse</Card>
```
<!-- tab: Markdoc -->

```javascript
{% card title="Sterne" icon="star" %}Sirius, Wega, Betelgeuse{% /card %}
```
*Vorschau*

Sterne
Sirius, Wega, Betelgeuse
### Karten gruppieren <a id="karten-gruppieren"></a>

Zeige mehrere Karten nebeneinander an, wenn genügend Platz vorhanden ist, indem du sie mit der [`<CardGrid>`](/de/components/card-grids/)-Komponente gruppierst.
Siehe die Anleitung [„Karten gruppieren“](/de/components/card-grids/#karten-gruppieren) für ein Beispiel.
## `<Card>`-Eigenschaften <a id="card-eigenschaften"></a>

**Implementation:** [`Card.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Card.astro)
Die `<Card>`-Komponente akzeptiert die folgenden Eigenschaften:
### `title` <a id="title"></a>

**Erforderlich**  

**Typ:** `string`
Der Titel der anzuzeigenden Karte.
### `icon` <a id="icon"></a>

**Typ:** `string`
Eine Karte kann ein `icon`-Attribut enthalten, das auf den Namen [eines der in Starlight integrierten Symbole](/de/reference/icons/#alle-symbole) gesetzt ist.