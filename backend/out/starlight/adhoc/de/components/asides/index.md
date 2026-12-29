---
title: Nebenbemerkungen | Starlight
source_url: https://starlight.astro.build/de/components/asides
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:46.275795Z'
content_hash: 0cb7e1b91c46d4a1c17923f52b0d923890e9a2876af4761362d213cdaaea93ef
breadcrumbs: []
parent: null
order: 50
license: null
---

# Nebenbemerkungen <a id="_top"></a>

Um sekundäre Informationen neben dem Hauptinhalt einer Seite anzuzeigen, verwende die `<Aside>`-Komponente.
*Vorschau*

## Import <a id="import"></a>

```tsx
import { Aside } from '@astrojs/starlight/components';
```

## Verwendung <a id="verwendung"></a>

Zeige eine Nebenbemerkung (auch bekannt als „Hinweise“, „Ermahnungen“ oder „Aufrufe“) mithilfe der `<Aside>`-Komponente.
Ein `<Aside>` kann ein optionales [`type`](#type)-Attribut haben, welches die Farbe, das Symbol und den Standardtitel der Nebenbemerkung steuert.
<!-- tab: MDX -->

```javascript
import { Aside } from '@astrojs/starlight/components';
<Aside>Einige Inhalte am Rande.</Aside>
<Aside type="caution">Einige warnende Inhalte.</Aside>
<Aside type="tip">
Auch andere Inhalte werden durch Nebenbemerkungen unterstützt.
``` js// Ein Codeschnipsel zum Beispiel.```
</Aside>
<Aside type="danger">Gib dein Passwort nie an Dritte weiter!</Aside>
```
<!-- tab: Markdoc -->

```javascript
{% aside %}Einige Inhalte am Rande.{% /aside %}
{% aside type="caution" %}Einige warnende Inhalte.{% /aside %}
{% aside type="tip" %}Auch andere Inhalte werden durch Nebenbemerkungen unterstützt.
``` js// Ein Codeschnipsel zum Beispiel.```{% /aside %}
{% aside type="danger" %}Gib dein Passwort nie an Dritte weiter!{% /aside %}
```
*Vorschau*

Starlight bietet auch eine benutzerdefinierte Syntax für die Darstellung von Nebenbemerkungen in Markdown und MDX als Alternative zur `<Aside>`-Komponente.
Siehe die Anleitung [„Inhalte in Markdown verfassen“](/de/guides/authoring-content/#nebenbemerkungen) für Details zu dieser Syntax.
### Benutzerdefinierte Titel verwenden <a id="benutzerdefinierte-titel-verwenden"></a>

Überschreibe die voreingestellten Überschriften der Nebenbemerkungen mit dem Attribut [`title`](#title).
<!-- tab: MDX -->

```javascript
import { Aside } from '@astrojs/starlight/components';
<Aside type="caution" title="Aufgepasst!">  Ein Warnhinweis *mit* einem benutzerdefinierten Titel.</Aside>
```
<!-- tab: Markdoc -->

```javascript
{% aside type="caution" title="Aufgepasst!" %}Ein Warnhinweis *mit* einem benutzerdefinierten Titel.{% /aside %}
```
*Vorschau*

### Benutzerdefinierte Symbole verwenden <a id="benutzerdefinierte-symbole-verwenden"></a>

Überschreibe die Standard-Symbole der Nebenbemerkungen, indem du das Attribut [`icon`](#icon) auf den Namen [eines der in Starlight integrierten Symbole](/de/reference/icons/#alle-symbole) setzt.
<!-- tab: MDX -->

```javascript
import { Aside } from '@astrojs/starlight/components';
<Aside type="tip" icon="starlight">  Ein Hinweis *mit* einem benutzerdefinierten Symbol.</Aside>
```
<!-- tab: Markdoc -->

```javascript
{% aside type="tip" icon="starlight" %}Ein Hinweis *mit* einem benutzerdefinierten Symbol.{% /aside %}
```
*Vorschau*

## `<Aside>`-Eigenschaften <a id="aside-eigenschaften"></a>

**Implementation:** [`Aside.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Aside.astro)
Die `<Aside>`-Komponente akzeptiert die folgenden Eigenschaften:
### `type` <a id="type"></a>

**Typ:** `'note' | 'tip' | 'caution' | 'danger'`  

**Standard:** `'note'`
Die Art der Nebenbemerkung, die angezeigt werden soll:
- `note`-Hinweise (die Standardeinstellung) sind blau und zeigen ein Informationssymbol an.
- `tip`-Hinweise sind violett und zeigen ein Raketensymbol an.
- `caution`-Hinweise sind gelb und zeigen ein dreieckiges Warnsymbol an.
- `danger`-Hinweise sind rot und zeigen ein achteckiges Warnsymbol an.

### `title` <a id="title"></a>

**Typ:** `string`
Die Überschrift der anzuzeigenden Nebenbemerkung.
Wenn `title` nicht gesetzt ist, wird der Standardtitel für den aktuellen `type` der Nebenbemerkung verwendet.
### `icon` <a id="icon"></a>

**Typ:** [`StarlightIcon`](/de/reference/icons/#starlighticon-typ)
Eine Nebenbemerkung kann ein `icon`-Attribut enthalten, das auf den Namen [eines der in Starlight integrierten Symbole](/de/reference/icons/#alle-symbole) gesetzt ist.