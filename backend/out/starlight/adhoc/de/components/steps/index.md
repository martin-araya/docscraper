---
title: Schritte | Starlight
source_url: https://starlight.astro.build/de/components/steps
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:39.557470Z'
content_hash: ba0a55a9302c3e074a059eea967d71d4bab002ddc07cc8469a59b5d1edcd2dbe
breadcrumbs: []
parent: null
order: 59
license: null
---

# Schritte <a id="_top"></a>

Um eine nummerierte Liste von Aufgaben zu gestalten und Schritt-für-Schritt-Anleitungen zu erstellen, verwendest du die `<Steps>`-Komponente.
*Vorschau*

1. Erstelle ein neues Starlight-Projekt:
[npm](#tab-panel-0-0)[pnpm](#tab-panel-0-1)[Yarn](#tab-panel-0-2)`npm create astro@latest -- --template starlight``pnpm create astro --template starlight``yarn create astro --template starlight`
2. Schreibe deine erste Dokumentationsseite.

## Import <a id="import"></a>

```tsx
import { Steps } from '@astrojs/starlight/components';
```

## Verwendung <a id="verwendung"></a>

Verwende die `<Steps>`-Komponente, um nummerierte Listen von Aufgaben zu gestalten.
Dies ist nützlich für komplexere Schritt-für-Schritt-Anleitungen, bei denen jeder Schritt deutlich hervorgehoben werden muss.
Wickle `<Steps>` um eine geordnete Standard-Markdown-Liste.
Die übliche Markdown-Syntax ist innerhalb von `<Steps>` anwendbar.
<!-- tab: MDX -->

```javascript
import { Steps } from '@astrojs/starlight/components';
<Steps>
1. Importiere die Komponente in deine MDX-Datei:
   ``` js   import { Steps } from '@astrojs/starlight/components';   ```
2. Wickle `<Steps>` um deine geordneten Listenelemente.
</Steps>
```
<!-- tab: Markdoc -->

```javascript
{% steps %}
1. Importiere die Komponente in deine MDX-Datei:
   ``` js   import { Steps } from '@astrojs/starlight/components';   ```
2. Wickle `<Steps>` um deine geordneten Listenelemente.
{% /steps %}
```
*Vorschau*

1. Importiere die Komponente in deine MDX-Datei:

```js
import { Steps } from '@astrojs/starlight/components';
```
2. Wickle `<Steps>` um deine geordneten Listenelemente.

## `<Steps>`-Eigenschaften <a id="steps-eigenschaften"></a>

**Implementation:** [`Steps.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Steps.astro)
Die `<Steps>`-Komponente akzeptiert keine Eigenschaften.