---
title: Link-Buttons | Starlight
source_url: https://starlight.astro.build/de/components/link-buttons
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:21.458461Z'
content_hash: 00c4d2743ad475cc036efdbf1ecb8efe83835e3c8b5b14aecf80fed4b65f6553
breadcrumbs: []
parent: null
order: 57
license: null
---

# Link-Buttons <a id="_top"></a>

Um visuell eindeutige Call-to-Action-Links anzuzeigen, verwende die `<LinkButton>`-Komponente.
*Vorschau*
[Lies die Dokumentation](/de/getting-started/)

## Import <a id="import"></a>

```tsx
import { LinkButton } from '@astrojs/starlight/components';
```

## Verwendung <a id="verwendung"></a>

Verwende die `<LinkButton>`-Komponente, um einen visuell eindeutigen Call-to-Action-Link anzuzeigen.
Ein Link-Button ist nützlich, um Nutzer zu den relevantesten oder handlungsrelevanten Inhalten zu leiten und wird häufig auf Landing Pages verwendet.
Ein `<LinkButton>` benötigt ein [`href`](#href)-Attribut.
Optional kann das Aussehen des Link-Buttons mit dem Attribut [`variant`](#variant) angepasst werden, das auf `primary` (Standard), `secondary` oder `minimal` gesetzt werden kann.
<!-- tab: MDX -->

```javascript
import { LinkButton } from '@astrojs/starlight/components';
<LinkButton href="/de/getting-started/">Los geht's</LinkButton><LinkButton href="/de/reference/configuration/" variant="secondary">  Konfigurationsreferenz</LinkButton>
```
<!-- tab: Markdoc -->

```javascript
{% linkbutton href="/de/getting-started/" %}Los geht's{% /linkbutton %}
{% linkbutton href="/de/reference/configuration/" variant="secondary" %}Konfigurationsreferenz{% /linkbutton %}
```
*Vorschau*
[Los geht’s](/de/getting-started/)
[Konfigurationsreferenz](/de/reference/configuration/)

### Hinzufügen von Symbolen zu Link-Buttons <a id="hinzufügen-von-symbolen-zu-link-buttons"></a>

Füge ein Symbol in einen Link-Button ein, indem du das Attribut [`icon`](#icon) auf den Namen [eines der in Starlight integrierten Symbole](/de/reference/icons/#alle-symbole) setzt.
Das Attribut [`iconPlacement`](#iconplacement) kann verwendet werden, um das Symbol vor dem Text zu platzieren, indem man es auf `start` setzt (Standardwert ist `end`).
<!-- tab: MDX -->

```javascript
import { LinkButton } from '@astrojs/starlight/components';
<LinkButton  href="https://docs.astro.build"  variant="secondary"  icon="external"  iconPlacement="start">  Verwandt: Astro</LinkButton>
```
<!-- tab: Markdoc -->

```javascript
{% linkbutton   href="https://docs.astro.build"   variant="secondary"   icon="external"   iconPlacement="start" %}Verwandt: Astro{% /linkbutton %}
```
*Vorschau*
[Verwandt: Astro](https://docs.astro.build)

## `<LinkButton>`-Eigenschaften <a id="linkbutton-eigenschaften"></a>

**Implementation:** [`LinkButton.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/LinkButton.astro)
Die `<LinkButton>`-Komponente akzeptiert die folgenden Eigenschaften und auch alle [anderen `<a>`-Attribute](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/a):
### `href` <a id="href"></a>

**Erforderlich**  

**Typ:** `string`
Die URL, auf die der Link-Button zeigt.
### `variant` <a id="variant"></a>

**Typ:** `'primary' | 'secondary' | 'minimal'`  

**Standard:** `'primary'`
Das Aussehen des Link-Buttons.
Setze auf `primary` für einen auffälligen Call-to-Action-Link mit der Akzentfarbe des Themas, auf `secondary` für einen weniger auffälligen Link oder auf `minimal` für einen Link mit minimalem Styling.
### `icon` <a id="icon"></a>

**Typ:** `string`
Ein Link-Button kann ein `icon`-Attribut enthalten, das auf den Namen [eines der in Starlight integrierten Symbole](/de/reference/icons/#alle-symbole) gesetzt ist.
### `iconPlacement` <a id="iconplacement"></a>

**Typ:** `'start' | 'end'`  

**Standard:** `'end'`
Bestimmt die Platzierung des Symbols im Verhältnis zum Text des Link-Buttons.