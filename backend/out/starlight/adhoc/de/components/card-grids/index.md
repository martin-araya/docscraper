---
title: Kartenraster | Starlight
source_url: https://starlight.astro.build/de/components/card-grids
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:29.314731Z'
content_hash: 64f4ccc4cc6274b6378f147c99ad13ab681871c59bce6ce306118e14ef312367
breadcrumbs: []
parent: null
order: 52
license: null
---

# Kartenraster <a id="_top"></a>

Um mehrere [`<Card>`](/de/components/cards/)- oder [`<LinkCard>`](/de/components/link-cards/)-Komponenten in einem Raster zu verpacken, verwende die `<CardGrid>`-Komponente.
*Vorschau*

Sterne
Sirius, Wega, Betelgeuse
Monde
Io, Europa, Ganymed
## Import <a id="import"></a>

```tsx
import { CardGrid } from '@astrojs/starlight/components';
```

## Verwendung <a id="verwendung"></a>

### Karten gruppieren <a id="karten-gruppieren"></a>

Zeige mehrere [`<Card>`](/de/components/cards/)-Komponenten nebeneinander an, wenn genügend Platz vorhanden ist, indem du sie mit der `<CardGrid>`-Komponente gruppierst.
<!-- tab: MDX -->

```javascript
import { Card, CardGrid } from '@astrojs/starlight/components';
<CardGrid>  <Card title="Schau dir das an" icon="open-book">    Interessante Inhalte, die du hervorheben möchtest.  </Card>  <Card title="Anderer Inhalt" icon="information">    Weitere Informationen, die du weitergeben möchtest.  </Card></CardGrid>
```
<!-- tab: Markdoc -->

```javascript
{% cardgrid %}{% card title="Schau dir das an" icon="open-book" %}Interessante Inhalte, die du hervorheben möchtest.{% /card %}
{% card title="Anderer Inhalt" icon="information" %}Weitere Informationen, die du weitergeben möchtest.{% /card %}{% /cardgrid %}
```
*Vorschau*

Schau dir das an
Interessante Inhalte, die du hervorheben möchtest.
Anderer Inhalt
Weitere Informationen, die du weitergeben möchtest.
### Link-Karten gruppieren <a id="link-karten-gruppieren"></a>

Zeige mehrere [`<LinkCard>`](/de/components/link-cards/)-Komponenten nebeneinander an, wenn genügend Platz vorhanden ist, indem du sie mit der `<CardGrid>`-Komponente gruppierst.
<!-- tab: MDX -->

```javascript
import { LinkCard, CardGrid } from '@astrojs/starlight/components';
<CardGrid>  <LinkCard title="Markdown verfassen" href="/de/guides/authoring-content/" />  <LinkCard title="Komponenten" href="/de/components/using-components/" /></CardGrid>
```
<!-- tab: Markdoc -->

```javascript
{% cardgrid %}{% linkcard title="Markdown verfassen" href="/de/guides/authoring-content/" /%}
{% linkcard title="Komponenten" href="/de/components/using-components/" /%}{% /cardgrid %}
```
*Vorschau*
[Markdown verfassen](/de/guides/authoring-content/)
[Komponenten](/de/components/using-components/)

### Karten staffeln <a id="karten-staffeln"></a>

Verschiebe die zweite Spalte des Rasters vertikal, um es optisch interessanter zu gestalten, indem du das Attribut [`stagger`](#stagger) zur `<CardGrid>`-Komponente hinzufügst.
Dieses Attribut ist auf deiner Homepage nützlich, um die wichtigsten Merkmale deines Projekts anzuzeigen.
<!-- tab: MDX -->

```javascript
import { Card, CardGrid } from '@astrojs/starlight/components';
<CardGrid stagger>  <Card title="Schau dir das an" icon="open-book">    Interessante Inhalte, die du hervorheben möchtest.  </Card>  <Card title="Anderer Inhalt" icon="information">    Weitere Informationen, die du weitergeben möchtest.  </Card></CardGrid>
```
<!-- tab: Markdoc -->

```javascript
{% cardgrid stagger=true %}{% card title="Schau dir das an" icon="open-book" %}Interessante Inhalte, die du hervorheben möchtest.{% /card %}
{% card title="Anderer Inhalt" icon="information" %}Weitere Informationen, die du weitergeben möchtest.{% /card %}{% /cardgrid %}
```
*Vorschau*

Schau dir das an
Interessante Inhalte, die du hervorheben möchtest.
Anderer Inhalt
Weitere Informationen, die du weitergeben möchtest.
## `<CardGrid>`-Eigenschaften <a id="cardgrid-eigenschaften"></a>

**Implementation:** [`CardGrid.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/CardGrid.astro)
Die `<CardGrid>`-Komponente akzeptiert die folgenden Eigenschaften:
### `stagger` <a id="stagger"></a>

**Typ:** `boolean`
Legt fest, ob die Karten im Raster gestaffelt werden sollen oder nicht.