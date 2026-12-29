---
title: Seiten | Starlight
source_url: https://starlight.astro.build/de/guides/pages
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:56.892307Z'
content_hash: 08244870e0442f5a4b3edf1b2bffc4b224f1dd32d76b8b9ac52fffbdc3bf49ef
breadcrumbs: []
parent: null
order: 69
license: null
---

# Seiten <a id="_top"></a>

Starlight generiert die HTML-Seiten deiner Website auf der Grundlage deines Inhalts, wobei flexible Optionen über das Markdown-Frontmatter bereitgestellt werden.
Außerdem haben Starlight-Projekte vollen Zugriff auf [Astros leistungsstarke Werkzeuge zur Seitengenerierung](https://docs.astro.build/de/basics/astro-pages/).
Diese Anleitung zeigt, wie die Seitenerstellung in Starlight funktioniert.
## Seiten mit Inhalten <a id="seiten-mit-inhalten"></a>

### Dateiformate <a id="dateiformate"></a>

Starlight unterstützt das Verfassen von Inhalten in Markdown und MDX, ohne dass eine Konfiguration erforderlich ist.
Du kannst die Unterstützung für Markdoc hinzufügen, indem du der Anleitung [„Markdoc“](/de/guides/authoring-content/#markdoc) folgst.
### Seiten hinzufügen <a id="seiten-hinzufügen"></a>

Füge neue Seiten zu deiner Website hinzu, indem du `.md`- oder `.mdx`-Dateien in `src/content/docs/` erstellst.
Verwende Unterordner, um deine Dateien zu organisieren und um mehrere Pfadsegmente zu erstellen.
Die folgende Dateistruktur erzeugt zum Beispiel Seiten unter `example.com/hello-world` und `example.com/reference/faq`:
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - hello-world.md
      - 

> **reference/**

        - faq.md

### Typsicheres Frontmatter <a id="typsicheres-frontmatter"></a>

Alle Starlight-Seiten haben ein anpassbares [gemeinsames Set von Frontmatter-Eigenschaften](/de/reference/frontmatter/), um zu steuern, wie die Seite aussieht:
```md
---title: Hallo, Welt!description: Dies ist eine Seite in meiner Starlight-Website---
```

Wenn du etwas Wichtiges vergisst, wird dich Starlight darauf aufmerksam machen.
## Benutzerdefinierte Seiten <a id="benutzerdefinierte-seiten"></a>

Für fortgeschrittene Anwendungsfälle kannst du benutzerdefinierte Seiten hinzufügen, indem du ein Verzeichnis `src/pages/` erstellst.
Das Verzeichnis `src/pages/` verwendet [Astros dateibasiertes Routing](https://docs.astro.build/de/basics/astro-pages/#dateibasiertes-routing) und unterstützt neben anderen Seitenformaten auch `.astro`-Dateien.
Das ist hilfreich, wenn du Seiten mit einem völlig eigenen Layout erstellen oder eine Seite aus einer anderen Datenquelle generieren willst.
In diesem Projekt werden zum Beispiel Markdown-Inhalte in `src/content/docs/` mit Astro- und HTML-Routen in `src/pages/` gemischt:
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - hello-world.md
  - 

> **pages/**

    - custom.astro
    - archived.html

Mehr dazu findest du in der [„Seiten“-Anleitung in der Astro-Dokumentation](https://docs.astro.build/de/basics/astro-pages/).
### Das Starlight-Design in eigenen Seiten verwenden <a id="das-starlight-design-in-eigenen-seiten-verwenden"></a>

Um das Starlight-Layout in benutzerdefinierten Seiten zu verwenden, umhüllst du deinen Seiteninhalt mit der [`<StarlightPage />`-Komponente](#starlightpage-komponente).
Das kann hilfreich sein, wenn du Inhalte dynamisch generierst, aber trotzdem das Starlight-Design verwenden willst.
Um Ankerlinks zu Überschriften hinzuzufügen, die den Markdown-Ankerlinkstilen von Starlight entsprechen, kannst du die [`<AnchorHeading>`-Komponente](#anchorheading-komponente) in deinen eigenen Seiten verwenden.
*src/pages/custom-page/example.astro*

```text
---import StarlightPage from '@astrojs/starlight/components/StarlightPage.astro';import AnchorHeading from '@astrojs/starlight/components/AnchorHeading.astro';import CustomComponent from './CustomComponent.astro';---
<StarlightPage frontmatter={{ title: 'Meine eigene Seite' }}>  <p>    Dies ist eine benutzerdefinierte Seite mit einer benutzerdefinierten    Komponente:  </p>  <CustomComponent />
  <AnchorHeading level="2" id="erfahre-mehr">Erfahre mehr</AnchorHeading>  <p>    <a href="https://starlight.astro.build/">      Lies mehr in der Starlight-Dokumentation    </a>  </p></StarlightPage>
```

#### `<StarlightPage>`-Komponente <a id="starlightpage-komponente"></a>

Die `<StarlightPage />`-Komponente rendert eine ganze Seite mit dem Layout und den Styles von Starlight.
```text
---import StarlightPage from '@astrojs/starlight/components/StarlightPage.astro';---
<StarlightPage frontmatter={{ title: 'Meine eigene Seite' }}>  <!-- Benutzerdefinierter Seiteninhalt --></StarlightPage>
```

Die `<StarlightPage />`-Komponente akzeptiert die folgenden Eigenschaften.
##### `frontmatter` <a id="frontmatter"></a>

**erforderlich**  

**Typ:** `StarlightPageFrontmatter`
Setzt die [Frontmatter-Eigenschaften](/de/reference/frontmatter/) für diese Seite, ähnlich wie Frontmatter in Markdown-Seiten.
Die Eigenschaft [`title`](/de/reference/frontmatter/#title-erforderlich) ist erforderlich und alle anderen Eigenschaften sind optional.
Die folgenden Eigenschaften unterscheiden sich vom Markdown-Frontmatter:
- Die Eigenschaft [`slug`](/de/reference/frontmatter/#slug) wird nicht unterstützt und wird automatisch anhand der URL der benutzerdefinierten Seite gesetzt.
- Die Option  erfordert eine URL, um einen Bearbeitungslink anzuzeigen.
- Die Frontmatter-Eigenschaft [`sidebar`](/de/reference/frontmatter/#sidebar), mit der du festlegen kannst, wie die Seite in [autogenerierten Linkgruppen](/de/reference/configuration/#sidebar) erscheint, ist nicht verfügbar. Seiten, die die `<StarlightPage />`-Komponente verwenden, sind nicht Teil einer Sammlung und können nicht zu einer automatisch generierten Seitenleistengruppe hinzugefügt werden.
- Die Option [`draft`](/de/reference/frontmatter/#draft) zeigt nur einen [Hinweis](/de/reference/overrides/#draftcontentnotice) an, dass die Seite ein Entwurf ist, schließt sie aber nicht automatisch von Produktions-Builds aus.

##### `sidebar` <a id="sidebar"></a>

**Typ:** [`SidebarItem[]`](/de/reference/configuration/#sidebaritem)  

**Standard:** die Seitenleiste, die auf der Grundlage der [globalen `sidebar`-Konfiguration](/de/reference/configuration/#sidebar) erzeugt wird
Legt eine benutzerdefinierte Navigationsleiste für diese Seite fest.
Wenn sie nicht gesetzt wird, verwendet die Seite die globale Standard-Seitenleiste.
Die folgende Seite ersetzt zum Beispiel die Standard-Seitenleiste durch einen Link zur Homepage und eine Gruppe von Links zu verschiedenen anderen benutzerdefinierten Seiten.
```text
<StarlightPage  frontmatter={{ title: 'Orion' }}  sidebar={[    { label: 'Home', link: '/' },    {      label: 'Constellations',      items: [        { label: 'Andromeda', link: '/andromeda/' },        { label: 'Orion', link: '/orion/' },        { label: 'Ursa Minor', link: '/ursa-minor/', badge: 'Platzhalter' },      ],    },  ]}  >Beispiel-Inhalt.</StarlightPage>
```

In der Anleitung [„Seitenleisten-Navigation“](/de/guides/sidebar/) erfährst du mehr über die verfügbaren Optionen zum Anpassen der Seitenleiste.
##### `hasSidebar` <a id="hassidebar"></a>

**Typ:** `boolean`  

**Standard:** `false` wenn [`frontmatter.template`](/de/reference/frontmatter/#template) `'splash'` ist, sonst `true`
Legt fest, ob die Seitenleiste auf dieser Seite angezeigt werden soll oder nicht.
##### `headings` <a id="headings"></a>

**Typ:** `{ depth: number; slug: string; text: string }[]`  

**Standard:** `[]`
Gib ein Array mit allen Überschriften auf dieser Seite an.
Starlight wird das Inhaltsverzeichnis der Seite aus diesen Überschriften generieren, wenn sie angegeben sind.
##### `dir` <a id="dir"></a>

**Typ:** `'ltr' | 'rtl'`  

**Standard:** die Schreibrichtung für das aktuelle Gebietsschema
Legt die Schreibrichtung für den Inhalt dieser Seite fest.
##### `lang` <a id="lang"></a>

**Typ:** `string`  

**Standard:** die Sprache des aktuellen Gebietsschemas
Setzt das BCP-47 Sprach-Tag für den Inhalt dieser Seite, z. B. `en`, `zh-CN` oder `pt-BR`.
##### `isFallback` <a id="isfallback"></a>

**Typ:** `boolean`  

**Standard:** `false`
Gibt an, ob diese Seite [Fallback-Inhalt](/de/guides/i18n/#fallback-inhalt) verwendet, weil es für die aktuelle Sprache keine Übersetzung gibt.
#### `<AnchorHeading>`-Komponente <a id="anchorheading-komponente"></a>

Die `<AnchorHeading />`-Komponente rendert ein HTML-Überschriftenelement mit einem klickbaren Anker-Link, der den Markdown-Styles von Starlight entspricht.
```text
---import AnchorHeading from '@astrojs/starlight/components/AnchorHeading.astro';---
<AnchorHeading level="2" id="unterüberschrift">  Unterüberschrift</AnchorHeading>
```

Sie akzeptiert die folgenden Eigenschaften sowie alle anderen gültigen [globalen HTML-Attribute](https://developer.mozilla.org/en-US/docs/Web/HTML/Global_attributes).
##### `level` <a id="level"></a>

**erforderlich**  

**Typ:** `1 | 2 | 3 | 4 | 5 | 6`
Die zu rendernde Überschriftenebene.
Zum Beispiel würde `level="1"` ein `<h1>`-Element darstellen.
##### `id` <a id="id"></a>

**erforderlich**  

**Typ:** `string`
Die eindeutige ID für diese Überschrift.
Sie wird als `id`-Attribut der gerenderten Überschrift verwendet und das Ankersymbol verlinkt darauf.