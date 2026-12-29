---
title: Manuelle Einrichtung | Starlight
source_url: https://starlight.astro.build/de/manual-setup
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:06.115475Z'
content_hash: 2749eeafe356abe9beb73f10667005c888624fb88d038c48403854bacaae2966
breadcrumbs: []
parent: null
order: 74
license: null
---

# Manuelle Einrichtung <a id="_top"></a>

Der schnellste Weg, eine neue Starlight-Website zu erstellen, ist die Verwendung von `create astro`, wie auf der Seite [Erste Schritte](/de/getting-started/#erstelle-ein-neues-projekt) beschrieben.
Wie du Starlight zu einem bestehenden Astro-Projekt hinzufügst, wird in dieser Anleitung erklärt.
## Starlight einrichten <a id="starlight-einrichten"></a>

Um dieser Anleitung folgen zu können, benötigst du ein [bestehendes Astro-Projekt](https://docs.astro.build/de/install-and-setup/).
### Hinzufügen der Starlight-Integration <a id="hinzufügen-der-starlight-integration"></a>

Starlight ist eine [Astro-Integration](https://docs.astro.build/de/guides/integrations-guide/). Füge sie zu deiner Website hinzu, indem du den Befehl `astro add` im Projektstamm­verzeichnis deines Projekts ausführst:
<!-- tab: npm -->

```sh
npx astro add starlight
```
<!-- tab: pnpm -->

```sh
pnpm astro add starlight
```
<!-- tab: Yarn -->

```sh
yarn astro add starlight
```

Dies installiert die erforderlichen Abhängigkeiten und fügt Starlight zum Array `integrations` in deiner Astro-Konfigurationsdatei hinzu.
### Konfiguriere die Integration <a id="konfiguriere-die-integration"></a>

Die Starlight-Integration wird in der Datei `astro.config.mjs` konfiguriert.
Füge zunächst einen Titel mit der Eigenschaft `title` hinzu:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Meine Dokumentation',    }),  ],});
```

Alle verfügbaren Optionen findest du in der [Starlight-Konfigurations­referenz](/de/reference/configuration/).
### Konfigurieren von Content-Collections <a id="konfigurieren-von-content-collections"></a>

Starlight baut auf Astros [Content-Collections](https://docs.astro.build/de/guides/content-collections/) auf, die in der Datei `src/content.config.ts` konfiguriert werden.
Erstelle oder aktualisiere die Inhalts­konfigurationsdatei und füge eine `docs`-Sammlung hinzu, die Starlights [`docsLoader`](/de/reference/configuration/#docsloader) und [`docsSchema`](/de/reference/configuration/#docsschema) verwendet:
*src/content.config.ts*

```js
import { defineCollection } from 'astro:content';import { docsLoader } from '@astrojs/starlight/loaders';import { docsSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),};
```

Starlight unterstützt auch die Option [`legacy.collectionsBackwardsCompat`](https://docs.astro.build/de/reference/legacy-flags/#collectionsbackwardscompat), die einige ältere Funktionen zu Content-Collections aus Version 4 beibehält.
Dies ist nützlich, wenn du ein bestehendes Astro-Projekt hast und zum jetzigen Zeitpunkt keine Änderungen an den Sammlungen vornehmen kannst, um auf die in v5.0 eingeführte Content-Layer-API umzusteigen.
### Inhalte hinzufügen <a id="inhalte-hinzufügen"></a>

Starlight ist jetzt konfiguriert und du kannst Inhalte hinzufügen.
Erstelle ein Verzeichnis `src/content/docs/` und füge zunächst eine `index.md`-Datei hinzu.
Dies wird die Startseite deiner neuen Website sein:
*src/content/docs/index.md*

```md
---title: Meine Dokumentationdescription: Erfahre mehr über mein Projekt auf dieser mit Starlight erstellten Dokumentationswebsite.---
Willkommen bei meinem Projekt!
```

Starlight verwendet dateibasiertes Routing, was bedeutet, dass jede Markdown-, MDX- oder Markdoc-Datei in `src/content/docs/` zu einer Seite auf deiner Website wird. Frontmatter-Metadaten (die Felder `title` und `description` im obigen Beispiel) können ändern, wie jede Seite angezeigt wird.
Alle verfügbaren Optionen findest du in der [Frontmatter-Referenz](/de/reference/frontmatter/).
## Tipps für bestehende Websites <a id="tipps-für-bestehende-websites"></a>

Wenn du ein bestehendes Astro-Projekt hast, kannst du mit Starlight schnell eine Dokumentation zu deiner Website hinzufügen.
### Starlight mit einem anderen Pfad verwenden <a id="starlight-mit-einem-anderen-pfad-verwenden"></a>

Um alle Starlight-Seiten mit einem anderen Pfad aufrufen zu können, lege den gesamten Inhalt in einem Unterverzeichnis von `src/content/docs/` ab.
Wenn zum Beispiel die URLs aller Starlight-Seiten mit `/guides/` beginnen sollen, füge deine Inhalte in das Verzeichnis `src/content/docs/guides/` ein:
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - 

> ****guides/****

        - guide.md
        - index.md
  - 

> **pages/**

    - …
- astro.config.mjs

Für die Zukunft planen wir, diesen Anwendungsfall besser zu unterstützen, um die Notwendigkeit eines zusätzlichen verschachtelten Verzeichnisses in `src/content/docs/` zu vermeiden.
### Starlight mit SSR verwenden <a id="starlight-mit-ssr-verwenden"></a>

Um SSR zu aktivieren, folge der Anleitung [„Serverseitiges Rendern (SSR)“](https://docs.astro.build/de/guides/on-demand-rendering/) in der Astro-Dokumentation, um einen Server-Adapter zu deinem Starlight-Projekt hinzuzufügen.
Die von Starlight erzeugten Dokumentations­seiten werden standardmäßig vorgerendert, unabhängig vom Ausgabemodus deines Projekts. Wenn du nicht möchtest, dass deine Starlight-Seiten vorgerendert werden, setze die [Konfigurations­option `prerender`](/de/reference/configuration/#prerender) auf `false`.