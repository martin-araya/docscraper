---
title: Starlight anpassen | Starlight
source_url: https://starlight.astro.build/de/guides/customization
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:06.774030Z'
content_hash: 5b3530d1448387fddee99e3d84cd06537ad70120e9b4d20b3d52687ec566b6b3
breadcrumbs: []
parent: null
order: 66
license: null
---

# Starlight anpassen <a id="_top"></a>

Starlight bietet ein sinnvolles Standard-Styling und sinnvolle Standardfunktionen, sodass du schnell loslegen kannst, ohne dass eine Konfiguration erforderlich ist.
Wenn du das Aussehen deiner Starlight-Website anpassen willst, findest du in dieser Anleitung alle nötigen Informationen.
## Dein Logo hinzufügen <a id="dein-logo-hinzufügen"></a>

Das Hinzufügen eines eigenen Logos im Header ist ein schneller Weg, um einer Starlight-Website dein individuelles Branding zu geben.
1. Füge deine Logodatei in das Verzeichnis `src/assets/` ein:
src/
assets/
**mein-logo.svg**content/…astro.config.mjs
2. Füge den Pfad zu deinem Logo als Starlights [`logo.src`](/de/reference/configuration/#logo)-Option in `astro.config.mjs` ein:

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Dokumentation mit meinem Logo',      logo: {        src: './src/assets/mein-logo.svg',      },    }),  ],});
```

Standardmäßig wird das Logo neben dem `title` deiner Website angezeigt.
Wenn dein Logobild bereits den Titel der Website enthält, kannst du den Titeltext optisch ausblenden, indem du die Option `replacesTitle` setzt.
Der `title`-Text wird für Bildschirmleser weiterhin angezeigt, sodass die Kopfzeile zugänglich bleibt.
```js
starlight({  title: 'Dokumentation mit meinem Logo',  logo: {    src: './src/assets/mein-logo.svg',    replacesTitle: true,  },}),
```

### Light- und Dark-Mode Logovarianten <a id="light--und-dark-mode-logovarianten"></a>

Du kannst verschiedene Versionen deines Logos im Light- und Dark-Mode anzeigen.
1. Füge eine Bilddatei für jede Variante zu `src/assets/` hinzu:
src/
assets/
**light-logo.svg****dark-logo.svg**content/…astro.config.mjs
2. Füge den Pfad zu deinen Logovarianten als die Optionen `light` und `dark` anstelle von `src` in `astro.config.mjs` ein:

```js
starlight({  title: 'Dokumentation mit meinem Logo',  logo: {    light: './src/assets/light-logo.svg',    dark: './src/assets/dark-logo.svg',  },}),
```

## Sitemap aktivieren <a id="sitemap-aktivieren"></a>

Starlight hat eine eingebaute Unterstützung für die Erstellung einer Sitemap. Aktiviere die Sitemap-Generierung, indem du deine URL als `site` in `astro.config.mjs` angibst:
*astro.config.mjs*

```js
export default defineConfig({  site: 'https://stargazers.club',  integrations: [starlight({ title: 'Website mit Sitemap' })],});
```

Erfahre in den Astro Docs, wie du [einen Sitemap-Link zur `robots.txt` hinzufügst](https://docs.astro.build/de/guides/integrations-guide/sitemap/#sitemap-link-in-robotstxt).
## Seitenlayout <a id="seitenlayout"></a>

Starlight-Seiten verwenden standardmäßig ein Layout mit einer globalen Navigation und einem Inhaltsverzeichnis, das die aktuellen Seitenüberschriften anzeigt.
Du kannst ein breiteres Seitenlayout ohne Navigationen verwenden, indem du [`template: splash`](/de/reference/frontmatter/#template) im Frontmatter einer Seite setzt.
Dies funktioniert besonders gut für Landingpages, und du kannst es in Aktion auf der [Homepage dieser Website](/de/) sehen.
*src/content/docs/index.md*

```md
---title: Meine Landing Pagetemplate: splash---
```

## Inhaltsverzeichnis <a id="inhaltsverzeichnis"></a>

Starlight zeigt auf jeder Seite ein Inhaltsverzeichnis an, um es den Lesern zu erleichtern, zu der gesuchten Überschrift zu springen.
Du kannst das Inhaltsverzeichnis global in der Starlight-Integration oder seitenweise im Frontmatter anpassen - oder sogar deaktivieren.
Standardmäßig werden die Überschriften `<h2>` und `<h3>` in das Inhaltsverzeichnis aufgenommen. Ändere die Überschriftenebenen für die gesamte Website mit den Optionen `minHeadingLevel` und `maxHeadingLevel` in deinem [globalen `tableOfContents`](/de/reference/configuration/#tableofcontents). Überschreibe diese Standardwerte auf einer individuellen Seite, indem du die entsprechenden [Frontmatter-`tableOfContents`](/de/reference/frontmatter/#tableofcontents)-Eigenschaften hinzufügst:
<!-- tab: Frontmatter -->

```md
---title: Seite mit nur H2s im InhaltsverzeichnistableOfContents:  minHeadingLevel: 2  maxHeadingLevel: 2---
```
<!-- tab: Globale Konfiguration -->

```js
defineConfig({  integrations: [    starlight({      title: 'Dokumentation mit benutzerdefinierten Inhaltsverzeichnissen',      tableOfContents: { minHeadingLevel: 2, maxHeadingLevel: 2 },    }),  ],});
```

Deaktiviere das Inhaltsverzeichnis vollständig, indem du die Option `tableOfContents` auf `false` setzt:
<!-- tab: Frontmatter -->

```md
---title: Seite ohne InhaltsverzeichnistableOfContents: false---
```
<!-- tab: Globale Konfiguration -->

```js
defineConfig({  integrations: [    starlight({      title: 'Dokumentation mit global deaktiviertem Inhaltsverzeichnis',      tableOfContents: false,    }),  ],});
```

## Soziale Links <a id="soziale-links"></a>

Starlight bietet integrierte Unterstützung für das Hinzufügen von Links zu deinen Social-Media-Accounts in der Kopfzeile der Website über die Option [`social`](/de/reference/configuration/#social) in der Starlight-Integration.
Jeder Eintrag im Array `social` muss ein Objekt mit drei Eigenschaften sein:
- `icon`: eines der [in Starlight integrierten Symbole](/de/reference/icons/), z. B. `"github"`.
- `label`: eine zugängliche Bezeichnung für den Link, z. B. `"GitHub"`.
- `href`: die URL für den Link, z. B. `"https://github.com/withastro/starlight"`.

Das folgende Beispiel fügt Links zum Astro Discord Chat und zum Starlight GitHub Repository hinzu:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Dokumentation mit sozialen Links',      social: [        { icon: 'discord', label: 'Discord', href: 'https://astro.build/chat' },        {          icon: 'github',          label: 'GitHub',          href: 'https://github.com/withastro/starlight',        },      ],    }),  ],});
```

## Bearbeitungslinks <a id="bearbeitungslinks"></a>

Starlight kann einen „Seite bearbeiten“-Link in der Fußzeile jeder Seite anzeigen.
Dies macht es dem Leser leicht, die zu bearbeitende Datei zu finden, um deine Dokumentation zu verbessern.
Insbesondere bei Open-Source-Projekten kann dies dazu beitragen, Beiträge aus deiner Community zu fördern.
Um Edit-Links zu aktivieren, setze  auf die URL, die du zum Bearbeiten deines Repositorys in der Starlight-Integrations­konfiguration verwendest.
Der Wert von `editLink.baseUrl` wird dem Pfad zur aktuellen Seite vorangestellt, um den vollständigen Bearbeitungslink zu bilden.
Übliche Muster sind:
- GitHub: `https://github.com/BENUTZERNAME/REPOSITORY_NAME/edit/BRANCH_NAME/`
- GitLab: `https://gitlab.com/BENUTZERNAME/REPOSITORY_NAME/-/edit/BRANCH_NAME/`

Wenn sich dein Starlight-Projekt nicht im Stammverzeichnis deines Repositorys befindet, füge den Pfad zum Projekt am Ende der Basis-URL ein.
Dieses Beispiel zeigt den Bearbeitungslink, der für die Starlight-Dokumentation konfiguriert ist, die sich im Unterverzeichnis `docs/` im `main`-Branch des `withastro/starlight`-Repositorys auf GitHub befindet:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Dokumentation mit Bearbeitungslinks',      editLink: {        baseUrl: 'https://github.com/withastro/starlight/edit/main/docs/',      },    }),  ],});
```

## Benutzerdefinierte 404-Seite <a id="benutzerdefinierte-404-seite"></a>

Starlight-Websites zeigen standardmäßig eine einfache 404-Seite an.
Du kannst dies anpassen, indem du eine `404.md` (oder `404.mdx`) Datei zu deinem `src/content/docs/` Verzeichnis hinzufügst:
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - **404.md**
      - index.md
- astro.config.mjs

Du kannst alle Seitenlayout- und Anpassungstechniken von Starlight in deiner 404-Seite verwenden. Zum Beispiel verwendet die Standard-404-Seite die [`splash`-Vorlage](#seitenlayout) und [`hero`](/de/reference/frontmatter/#hero)-Komponente in Frontmatter:
*src/content/docs/404.md*

```md
---title: '404'template: splasheditUrl: falsehero:  title: '404'  tagline: Seite nicht gefunden. Überprüfe die URL oder versuche es mit der Suchfunktion.---
```

### Deaktivieren der Standard-404-Seite <a id="deaktivieren-der-standard-404-seite"></a>

Wenn dein Projekt ein komplett angepasstes 404-Layout benötigt, kannst du eine `src/pages/404.astro`-Route erstellen und die [`disable404Route`](/de/reference/configuration/#disable404route) Konfigurations­option setzen, um die Standard-Route von Starlight zu deaktivieren:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Dokumentation mit benutzerdefinierten 404',      disable404Route: true,    }),  ],});
```

## Benutzerdefinierte Schriftarten <a id="benutzerdefinierte-schriftarten"></a>

Standardmäßig verwendet Starlight serifenlose Schriften, die auf dem lokalen Gerät des Benutzers verfügbar sind, für den gesamten Text.
Dadurch wird sichergestellt, dass die Dokumentation schnell in einer Schriftart geladen wird, die jedem Benutzer vertraut ist, ohne dass zusätzliche Bandbreite für das Herunterladen großer Schriftdateien benötigt wird.
Wenn du deiner Starlight-Website eine eigene Schriftart hinzufügen musst, kannst du die Schriftarten in eigenen CSS-Dateien oder mit anderen [Astro-Styling-Techniken](https://docs.astro.build/de/guides/styling/) einrichten.
### Schriftarten einrichten <a id="schriftarten-einrichten"></a>

Wenn du bereits über Schriftartdateien verfügst, folge der [Anleitung zum Einrichten lokaler Schriftartdateien](#lokale-schriftartendateien-einrichten).
Um Google Fonts zu verwenden, folge der [Anleitung Fontsource einrichten](#einrichten-einer-fontsource-schriftart).
#### Lokale Schriftartendateien einrichten <a id="lokale-schriftartendateien-einrichten"></a>

1. Füge deine Schriftdateien in ein `src/fonts/`-Verzeichnis ein und erstelle eine leere `font-face.css`-Datei:
src/
content/…fonts/
**CustomFont.woff2****font-face.css**astro.config.mjs
2. Füge eine [`@font-face`-Deklaration](https://developer.mozilla.org/en-US/docs/Web/CSS/@font-face) für jede deiner Schriftarten in `src/fonts/font-face.css` ein.
Verwende einen relativen Pfad zu der Schriftartdatei in der Funktion `url()`.

*src/fonts/font-face.css*

```css
@font-face {  font-family: 'Custom Font';  /* Verwende einen relativen Pfad zur lokalen Schriftdatei in `url()`. */  src: url('./CustomFont.woff2') format('woff2');  font-weight: normal;  font-style: normal;  font-display: swap;}
```
3. Füge den Pfad zu deiner `font-face.css`-Datei zu Starlights `customCss`-Array in `astro.config.mjs` hinzu:

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Dokumentation mit benutzerdefinierter Schriftart',      customCss: [        // Relativer Pfad zu deiner @font-face CSS-Datei.        './src/fonts/font-face.css',      ],    }),  ],});
```

#### Einrichten einer Fontsource-Schriftart <a id="einrichten-einer-fontsource-schriftart"></a>

Das [Fontsource](https://fontsource.org/) Projekt vereinfacht die Verwendung von Google Fonts und anderen Open-Source-Schriften.
Es bietet npm-Module, die du für die gewünschten Schriftarten installieren kannst, und enthält fertige CSS-Dateien, die du deinem Projekt hinzufügen kannst.
1. Suche die Schriftart, die du verwenden möchtest, im [Fontsource-Katalog](https://fontsource.org/).
In diesem Beispiel wird [IBM Plex Serif](https://fontsource.org/fonts/ibm-plex-serif) verwendet.
2. Installiere das Paket für deine gewählte Schriftart.
Du findest den Namen des Pakets, indem du auf der Fontsource-Website auf `Installieren` klickst.
[npm](#tab-panel-2-0)[pnpm](#tab-panel-2-1)[Yarn](#tab-panel-2-2)`npm install @fontsource/ibm-plex-serif``pnpm add @fontsource/ibm-plex-serif``yarn add @fontsource/ibm-plex-serif`
3. Füge die CSS-Dateien von Fontsource zum Array `customCss` von Starlight in `astro.config.mjs` hinzu:

Fontsource liefert mehrere CSS-Dateien für jede Schriftart. Siehe die [Fontsource-Dokumentation](https://fontsource.org/docs/getting-started/install#4-weights-and-styles) über das Einbinden verschiedener Schriftstärken und Styles, um zu verstehen, welche zu verwenden sind.

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Dokumentation mit benutzerdefinierter Schriftart',      customCss: [        // Schriftquelldateien für normale und halbfette Schriftschnitte.        '@fontsource/ibm-plex-serif/400.css',        '@fontsource/ibm-plex-serif/600.css',      ],    }),  ],});
```

### Schriftarten verwenden <a id="schriftarten-verwenden"></a>

Um deine eingerichtete Schriftart auf deiner Website anzuwenden, verwende den Namen der gewählten Schriftart in einer [benutzerdefinierten CSS-Datei](/de/guides/css-and-tailwind/#benutzerdefinierte-css-styles).
Um zum Beispiel die Standard-Schriftart von Starlight überall zu überschreiben, setze die benutzerdefinierte Eigenschaft `--sl-font`:
*src/styles/custom.css*

```css
:root {  --sl-font: 'IBM Plex Serif', serif;}
```

Du kannst auch spezifischeres CSS schreiben, wenn du deine Schriftart selektiver anwenden willst.
Zum Beispiel, um eine Schriftart nur auf den Hauptinhalt zu setzen, aber nicht auf die Seitennavigation:
*src/styles/custom.css*

```css
main {  font-family: 'IBM Plex Serif', serif;}
```

Folge der [Anleitung für benutzerdefinierte CSS-Styles](/de/guides/css-and-tailwind/#benutzerdefinierte-css-styles), um deine Styles zu deiner Website hinzuzufügen.