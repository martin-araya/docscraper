---
title: Verwendung von Komponenten | Starlight
source_url: https://starlight.astro.build/de/components/using-components
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:53.693147Z'
content_hash: 7a02b3460072a24a4fb78abdaf686cc5dde88161920f66480dd4912f671bb93a
breadcrumbs: []
parent: null
order: 61
license: null
---

# Verwendung von Komponenten <a id="_top"></a>

Mit Komponenten kannst du auf einfache Weise einen Teil der Benutzeroberfläche oder ein Styling konsistent wiederverwenden.
Beispiele könnten eine Link-Karte oder eine YouTube-Einbettung sein.
Starlight unterstützt die Verwendung von Komponenten in [MDX](https://mdxjs.com/)- und [Markdoc](https://markdoc.dev/)-Dateien und stellt dir einige gängige Komponenten zur Verfügung, die du verwenden kannst.
[Erfahre mehr über die Erstellung von Komponenten in den Astro Docs](https://docs.astro.build/de/basics/astro-components/).
## Verwendung einer Komponente in MDX <a id="verwendung-einer-komponente-in-mdx"></a>

Du kannst eine Komponente verwenden, indem du sie in deine MDX-Datei importierst und sie dann als JSX-Tag wiedergibst.
Diese sehen wie HTML-Tags aus, beginnen aber mit einem Großbuchstaben, der dem Namen in der `import`-Anweisung entspricht:
*src/content/docs/example.mdx*

```text
---title: Willkommen bei meiner Dokumentation---
import { Icon } from '@astrojs/starlight/components';import CustomCard from '../../components/CustomCard.astro';
<Icon name="open-book" />
<CustomCard>  Komponenten können auch **verschachtelte Inhalte** enthalten.</CustomCard>
```

Da Starlight auf Astro basiert, kannst du in deinen MDX-Dateien Unterstützung für Komponenten hinzufügen, die mit einem beliebigen [unterstützten UI-Framework (React, Preact, Svelte, Vue, Solid und Alpine)](https://docs.astro.build/de/guides/framework-components/) erstellt wurden.
Weitere Informationen über [Verwendung von Komponenten in MDX](https://docs.astro.build/de/guides/integrations-guide/mdx/#using-components-in-mdx) findest du in der Astro-Dokumentation.
## Verwendung einer Komponente in Markdoc <a id="verwendung-einer-komponente-in-markdoc"></a>

Füge Unterstützung für das Verfassen von Inhalten in Markdoc hinzu, indem du unsere [Markdoc-Einrichtungs­anleitung](/de/guides/authoring-content/#markdoc) befolgst.
Mit der Starlight-Markdoc-Voreinstellung kannst du die in Starlight eingebauten Komponenten mit der Markdoc-Tag-Syntax `{% %}` verwenden.
Im Gegensatz zu MDX müssen die Komponenten in Markdoc nicht importiert werden.
Das folgende Beispiel stellt Starlights [Kartenkomponente](/de/components/cards/) in einer Markdoc-Datei dar:
*src/content/docs/example.mdoc*

```text
---title: Willkommen bei meiner Dokumentation---
{% card title="Stars" icon="star" %}Sirius, Wega, Betelgeuse{% /card %}
```

Weitere Informationen zur Verwendung von Komponenten in Markdoc-Dateien findest du in der [Astro Markdoc Integrations­dokumentation](https://docs.astro.build/de/guides/integrations-guide/markdoc/#render-components).
## Integrierte Komponenten <a id="integrierte-komponenten"></a>

Starlight bietet eingebaute Komponenten für gängige Dokumentations­anwendungen.
Diese Komponenten sind aus dem Paket `@astrojs/starlight/components` in MDX-Dateien und aus der [Starlight-Markdoc-Voreinstellung](/de/guides/authoring-content/#markdoc) in Markdoc-Dateien verfügbar.
In der Seitenleiste findest du eine Liste der verfügbaren Komponenten und deren Verwendung.
## Kompatibilität mit den Styles von Starlight <a id="kompatibilität-mit-den-styles-von-starlight"></a>

Starlight wendet Standardstile auf deinen Markdown-Inhalt an, z. B. fügt es einen Rand zwischen den Elementen hinzu.
Wenn diese Styles mit dem Erscheinungsbild deiner Komponente in Konflikt stehen, setze die Klasse `not-content` für deine Komponente, um sie zu deaktivieren.
*src/components/Example.astro*

```text
<div class="not-content">  <p>Die Standard-Inhaltsgestaltung von Starlight wirkt sich nicht aus.</p></div>
```

## Komponenten­eigenschaften <a id="komponenteneigenschaften"></a>

Verwende den Typ [`ComponentProps`](https://docs.astro.build/de/guides/typescript/#componentprops-type) aus `astro/types`, um auf die von einer Komponente akzeptierten `Props` zu verweisen, auch wenn sie nicht von der Komponente selbst exportiert werden.
Dies kann hilfreich sein, wenn man eine existierende Komponente verpackt oder erweitert.
Das folgende Beispiel benutzt `ComponentProps`, um den Typ der Eigenschaften zu ermitteln, die von Starlights eingebauter Komponente `Badge` akzeptiert werden:
*src/components/Example.astro*

```text
---import type { ComponentProps } from 'astro/types';import { Badge } from '@astrojs/starlight/components';
type BadgeProps = ComponentProps<typeof Badge>;---
```