---
title: Abzeichen | Starlight
source_url: https://starlight.astro.build/de/components/badges
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:35.925592Z'
content_hash: 37fc6cffc3e52bde15a8d4014fa3ad8db703c132e81d72aeba989368c8d847ab
breadcrumbs: []
parent: null
order: 51
license: null
---

# Abzeichen <a id="_top"></a>

Um wenige Informationen, wie z. B. einen Status oder eine Kategorie, anzuzeigen, verwende die `<Badge>`-Komponente.
*Vorschau*
Neu

## Import <a id="import"></a>

```tsx
import { Badge } from '@astrojs/starlight/components';
```

## Verwendung <a id="verwendung"></a>

Zeige ein Abzeichen mit der `<Badge>`-Komponente an und übergib den Inhalt, den du anzeigen möchtest, an das Attribut [`text`](#text) der `<Badge>`-Komponente.
Standardmäßig wird für das Abzeichen die Akzentfarbe des Themes deiner Website verwendet.
Um eine eingebaute Abzeichen-Farbe zu verwenden, setze das Attribut [`variant`](#variant) auf einen der unterstützten Werte.
<!-- tab: MDX -->

```javascript
import { Badge } from '@astrojs/starlight/components';
- <Badge text="Hinweis" variant="note" />- <Badge text="Erfolg" variant="success" />- <Badge text="Tipp" variant="tip" />- <Badge text="Warnung" variant="caution" />- <Badge text="Gefahr" variant="danger" />
```
<!-- tab: Markdoc -->

```text
- {% badge text="Hinweis" variant="note" /%}- {% badge text="Erfolg" variant="success" /%}- {% badge text="Tipp" variant="tip" /%}- {% badge text="Warnung" variant="caution" /%}- {% badge text="Gefahr" variant="danger" /%}
```
*Vorschau*

- 
Hinweis

- 
Erfolg

- 
Tipp

- 
Warnung

- 
Gefahr


### Verschiedene Größen verwenden <a id="verschiedene-größen-verwenden"></a>

Verwende das Attribut [`size`](#size), um die Größe des Abzeichentextes zu steuern.
<!-- tab: MDX -->

```javascript
import { Badge } from '@astrojs/starlight/components';
- <Badge text="Neu" size="small" />- <Badge text="Neu und verbessert" size="medium" />- <Badge text="Neu, verbessert und größer" size="large" />
```
<!-- tab: Markdoc -->

```text
- {% badge text="Neu" size="small" /%}- {% badge text="Neu und verbessert" size="medium" /%}- {% badge text="Neu, verbessert und größer" size="large" /%}
```
*Vorschau*

- 
Neu

- 
Neu und verbessert

- 
Neu, verbessert und größer


### Abzeichen anpassen <a id="abzeichen-anpassen"></a>

Passe Abzeichen an, indem du andere `<span>`-Attribute wie `class` oder `style` mit benutzerdefiniertem CSS verwendest.
<!-- tab: MDX -->

```javascript
import { Badge } from '@astrojs/starlight/components';
<Badge text="Individuell" variant="success" style={{ fontStyle: 'italic' }} />
```
<!-- tab: Markdoc -->

```javascript
{% badge text="Individuell" variant="success" style="font-style: italic;" /%}
```
*Vorschau*
Individuell

## `<Badge>`-Eigenschaften <a id="badge-eigenschaften"></a>

**Implementation:** [`Badge.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Badge.astro)
Die `<Badge>`-Komponente akzeptiert die folgenden Eigenschaften und auch alle [anderen `<span>`-Attribute](https://developer.mozilla.org/en-US/docs/Web/HTML/Global_attributes):
### `text` <a id="text"></a>

**Erforderlich**  

**Typ:** `string`
Der Textinhalt, der in dem Abzeichen angezeigt werden soll.
### `variant` <a id="variant"></a>

**Typ:** `'note' | 'danger' | 'success' | 'caution' | 'tip' | 'default'`  

**Standard:** `'default'`
Die zu verwendende Farbvariante des Abzeichens: `note` (blau), `tip` (lila), `danger` (rot), `caution` (orange), `success` (grün) oder `default` (Akzentfarbe des Themes).
### `size` <a id="size"></a>

**Typ:** `'small' | 'medium' | 'large'`
Bestimmt die Größe des anzuzeigenden Abzeichens.