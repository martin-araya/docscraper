---
title: Link-Karten | Starlight
source_url: https://starlight.astro.build/de/components/link-cards
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:09.902149Z'
content_hash: 748c7019da895cdda7526ef3fa3be18b7a18c38d4accb97466abd9765da10b62
breadcrumbs: []
parent: null
order: 58
license: null
---

# Link-Karten <a id="_top"></a>

Um Links zu verschiedenen Seiten prominent anzuzeigen, verwende die `<LinkCard>`-Komponente.
*Vorschau*
[Starlight anpassen](/de/guides/customization/)Lerne, wie du deine Starlight-Website mit deinem Logo, eigenen Styles, Schriftarten und vielem mehr zu deiner eigenen machen kannst.

## Import <a id="import"></a>

```tsx
import { LinkCard } from '@astrojs/starlight/components';
```

## Verwendung <a id="verwendung"></a>

Zeige einen Link mithilfe der `<LinkCard>`-Komponente deutlich sichtbar an.
Jede `<LinkCard>` erfordert ein [`title`](#title)- und ein [`href`](#href)-Attribut.
<!-- tab: MDX -->

```javascript
import { LinkCard } from '@astrojs/starlight/components';
<LinkCard  title="Inhalte in Markdown verfassen"  href="/de/guides/authoring-content/"/>
```
<!-- tab: Markdoc -->

```javascript
{% linkcard title="Inhalte in Markdown verfassen" href="/de/guides/authoring-content/" /%}
```
*Vorschau*
[Inhalte in Markdown verfassen](/de/guides/authoring-content/)

### Füge eine Linkbeschreibung hinzu <a id="füge-eine-linkbeschreibung-hinzu"></a>

Füge einer Link-Karte mit dem Attribut [`description`](#description) eine kurze Beschreibung hinzu.
<!-- tab: MDX -->

```javascript
import { LinkCard } from '@astrojs/starlight/components';
<LinkCard  title="Internationalisierung"  href="/de/guides/i18n/"  description="Konfiguriere Starlight zur Unterstützung mehrerer Sprachen."/>
```
<!-- tab: Markdoc -->

```javascript
{% linkcard   title="Internationalisierung"   href="/de/guides/i18n/"   description="Konfiguriere Starlight zur Unterstützung mehrerer Sprachen." /%}
```
*Vorschau*
[Internationalisierung](/de/guides/i18n/)Konfiguriere Starlight zur Unterstützung mehrerer Sprachen.

### Gruppiere Link-Karten <a id="gruppiere-link-karten"></a>

Zeige mehrere Link-Karten nebeneinander an, wenn genügend Platz vorhanden ist, indem du sie mit der [`<CardGrid>`](/de/components/card-grids/)-Komponente gruppierst.
Ein Beispiel findest du in der Anleitung [„Link-Karten gruppieren“](/de/components/card-grids/#link-karten-gruppieren).
## `<LinkCard>`-Eigenschaften <a id="linkcard-eigenschaften"></a>

**Implementation:** [`LinkCard.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/LinkCard.astro)
Die `<LinkCard>`-Komponente akzeptiert die folgenden Eigenschaften sowie alle anderen [`<a>`-Elementattribute](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/a):
### `title` <a id="title"></a>

**Erforderlich**  

**Typ:** `string`
Der Titel der anzuzeigenden Link-Karte.
### `href` <a id="href"></a>

**Erforderlich**  

**Typ:** `string`
Die URL, auf die bei Interaktion mit der Karte verwiesen werden soll.
### `description` <a id="description"></a>

**Typ:** `string`
Eine optionale Beschreibung, welche unter dem Titel angezeigt wird.