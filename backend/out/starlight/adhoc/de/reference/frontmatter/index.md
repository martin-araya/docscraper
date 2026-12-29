---
title: Frontmatter-Referenz | Starlight
source_url: https://starlight.astro.build/de/reference/frontmatter
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:26.824545Z'
content_hash: aaf74d9413dab53b31a7e7b03612145e5ec3f3fd3a636f5ed4092ff559bb3bb8
breadcrumbs: []
parent: null
order: 76
license: null
---

# Frontmatter-Referenz <a id="_top"></a>

Du kannst einzelne Markdown- und MDX-Seiten in Starlight anpassen, indem du Werte in deren Frontmatter setzt. Zum Beispiel könnte eine normale Seite die Felder `title` und `description` setzen:
*src/content/docs/example.md*

```md
---title: Über dieses Projektdescription: Erfahre mehr über das Projekt, an dem ich gerade arbeite.---
Willkommen auf der Info-Seite!
```

## Frontmatter-Felder <a id="frontmatter-felder"></a>

### `title` (erforderlich) <a id="title-erforderlich"></a>

**Typ:** `string`
Du musst für jede Seite einen Titel angeben. Dieser wird oben auf der Seite, in Browser-Tabs und in den Seiten-Metadaten angezeigt.
### `description` <a id="description"></a>

**Typ:** `string`
Die Seitenbeschreibung wird für die Metadaten der Seite verwendet und wird von Suchmaschinen und in der Vorschau von sozialen Medien angezeigt.
### `slug` <a id="slug"></a>

**Typ**: `string`
Setzt den Slug der Seite außer Kraft. Siehe [„Benutzerdefinierte IDs definieren“](https://docs.astro.build/de/guides/content-collections/#defining-custom-ids) in der Astro-Dokumentation für weitere Details.
### `editUrl` <a id="editurl"></a>

**Typ:** `string | boolean`
Überschreibt die . Setze die Konfiguration auf `false`, um den Link „Seite bearbeiten“ für eine bestimmte Seite zu deaktivieren, oder gib eine alternative URL an, unter der der Inhalt dieser Seite bearbeitet werden kann.
### `head` <a id="head"></a>

**Typ:** [`HeadConfig[]`](/de/reference/configuration/#headconfig)
Du kannst zusätzliche Tags zum `<head>` deiner Seite hinzufügen, indem du das Frontmatter-Feld `head` verwendest. Dies bedeutet, dass du benutzerdefinierte Styles, Metadaten oder andere Tags zu einer einzelnen Seite hinzufügen kannst. Ähnlich wie bei der [globalen `head`-Option](/de/reference/configuration/#head).
*src/content/docs/example.md*

```md
---title: Über unshead:  # Benutze einen eigenen <title> Tag  - tag: title    content: Benutzerdefinierter „Über uns“-Titel---
```

### `tableOfContents` <a id="tableofcontents"></a>

**Typ:** `false | { minHeadingLevel?: number; maxHeadingLevel?: number; }`
Überschreibt die [globale `tableOfContents`-Konfiguration](/de/reference/configuration/#tableofcontents).
Passe die einzuschließenden Überschriftenebenen an oder setze sie auf `false`, um das Inhaltsverzeichnis auf dieser Seite auszublenden.
*src/content/docs/example.md*

```md
---title: Seite mit nur H2s im InhaltsverzeichnistableOfContents:  minHeadingLevel: 2  maxHeadingLevel: 2---
```

*src/content/docs/example.md*

```md
---title: Seite ohne InhaltsverzeichnistableOfContents: false---
```

### `template` <a id="template"></a>

**Typ:** `'doc' | 'splash'`  

**Standard:** `'doc'`
Legt die Layoutvorlage für diese Seite fest.
Seiten verwenden standardmäßig das `'doc'`-Layout.
Setze den Typen auf `'splash'`, um ein breiteres Layout ohne Seitenleisten zu verwenden, welches spezifisch für Startseiten entwickelt wurde.
### `hero` <a id="hero"></a>

**Typ:** [`HeroConfig`](#heroconfig)
Fügt eine Hero-Komponente oben auf der Seite ein. Kann sehr gut mit `template: splash` kombiniert werden.
Zum Beispiel zeigt diese Konfiguration einige übliche Optionen, einschließlich des Ladens eines Bildes aus deinem Repository.
*src/content/docs/example.md*

```md
---title: Meine Websitetemplate: splashhero:  title: 'Mein Projekt: Schnell ins All'  tagline: Bringe deine Sachen im Handumdrehen auf den Mond und wieder zurück.  image:    alt: Ein glitzerndes, leuchtend farbiges Logo    file: ~/assets/logo.png  actions:    - text: Erzähl mir mehr      link: /getting-started/      icon: right-arrow    - text: Schau mal auf GitHub vorbei      link: https://github.com/astronaut/mein-projekt      icon: external      variant: minimal      attrs:        rel: me---
```

Du kannst verschiedene Versionen des Hero-Bildes im Hell- und Dunkelmodus anzeigen.
*src/content/docs/example.md*

```md
---hero:  image:    alt: Ein glitzerndes, farbenfrohes Logo    dark: ~/assets/logo-dark.png    light: ~/assets/logo-light.png---
```

#### `HeroConfig` <a id="heroconfig"></a>

```ts
interface HeroConfig {  title?: string;  tagline?: string;  image?:    | {        // Relativer Pfad zu einem Bild in deinem Repository.        file: string;        // Alt-Text, um das Bild für unterstützende Technologien zugänglich zu machen        alt?: string;      }    | {        // Relativer Pfad zu einem Bild in deinem Repository, das für den dunklen Modus verwendet werden soll.        dark: string;        // Relativer Pfad zu einem Bild in deinem Repository, das für den hellen Modus verwendet werden soll.        light: string;        // Alt-Text, um das Bild für unterstützende Technologien zugänglich zu machen        alt?: string;      }    | {        // HTML, welches im Bild-Slot verwendet werden soll.        // Dies kann ein benutzerdefinierter `<img>`-Tag oder ein Inline-`<svg>` sein.        html: string;      };  actions?: Array<{    text: string;    link: string;    variant?: 'primary' | 'secondary' | 'minimal';    icon?: string;    attrs?: Record<string, string | number | boolean>;  }>;}
```

### `banner` <a id="banner"></a>

**Typ:** `{ content: string }`
Zeigt ein Ankündigungsbanner oben auf dieser Seite an.
Der Wert `content` kann HTML für Links oder andere Inhalte enthalten.
Auf dieser Seite wird beispielsweise ein Banner mit einem Link zu `example.com` angezeigt.
*src/content/docs/example.md*

```md
---title: Seite mit Bannerbanner:  content: |    Wir haben gerade etwas Cooles angefangen!    <a href="https://example.com">Jetzt besuchen</a>---
```

### `lastUpdated` <a id="lastupdated"></a>

**Typ:** `Date | boolean`
Überschreibt die [globale Option `lastUpdated`](/de/reference/configuration/#lastupdated). Wenn ein Datum angegeben wird, muss es ein gültiger [YAML-Zeitstempel](https://yaml.org/type/timestamp.html) sein und überschreibt somit das im Git-Verlauf für diese Seite gespeicherte Datum.
*src/content/docs/example.md*

```md
---title: Seite mit einem benutzerdefinierten Datum der letzten AktualisierunglastUpdated: 2022-08-09---
```

### `prev` <a id="prev"></a>

**Typ:** `boolean | string | { link?: string; label?: string }`
Überschreibt die [globale Option `pagination`](/de/reference/configuration/#pagination). Wenn eine Zeichenkette angegeben wird, wird der generierte Linktext ersetzt und wenn ein Objekt angegeben wird, werden sowohl der Link als auch der Text überschrieben.
*src/content/docs/example.md*

```md
---# Versteckt den Link zur vorherigen Seiteprev: false---
```

*src/content/docs/example.md*

```md
---# Überschreibe den Linktext der vorherigen Seiteprev: Fortsetzung des Tutorials---
```

*src/content/docs/example.md*

```md
---# Überschreibe sowohl den Link zur vorherigen Seite als auch den Textprev:  link: /unverwandte-seite/  label: Schau dir diese andere Seite an---
```

### `next` <a id="next"></a>

**Typ:** `boolean | string | { link?: string; label?: string }`
Dasselbe wie [`prev`](#prev), aber für den Link zur nächsten Seite.
*src/content/docs/example.md*

```md
---# Versteckt den Link zur nächsten Seitenext: false---
```

### `pagefind` <a id="pagefind"></a>

**Typ:** `boolean`  

**Standard:** `true`
Legt fest, ob diese Seite in den [Pagefind](https://pagefind.app/)-Suchindex aufgenommen werden soll. Setze das Feld auf `false`, um eine Seite von den Suchergebnissen auszuschließen:
*src/content/docs/example.md*

```md
---# Diese Seite aus dem Suchindex ausblendenpagefind: false---
```

### `draft` <a id="draft"></a>

**Typ:** `boolean`  

**Standard:** `false`
Legt fest, ob diese Seite als Entwurf betrachtet werden soll und nicht in [Produktions-Builds](https://docs.astro.build/de/reference/cli-reference/#astro-build) aufgenommen werden soll. Setze die Eigenschaft auf `true`, um eine Seite als Entwurf zu markieren und sie nur während der Entwicklung sichtbar zu machen.
*src/content/docs/example.md*

```md
---# Diese Seite von den Produktions-Builds ausschließendraft: true---
```

Da Entwurfsseiten nicht in die Build-Ausgabe aufgenommen werden, kannst du keine Entwurfsseiten direkt mit [Slugs](/de/guides/sidebar/#interne-links) zu deiner Seitenleisten­konfiguration hinzufügen.
Entwurfsseiten in Verzeichnissen, die für [autogenerierte Seitenleisten-Links](/de/guides/sidebar/#automatisch-generierte-links) verwendet werden, werden bei Produktions-Builds automatisch ausgeschlossen.
### `sidebar` <a id="sidebar"></a>

**Typ:** [`SidebarConfig`](#sidebarconfig)
Steuert, wie diese Seite in der [Seitenleiste](/de/reference/configuration/#sidebar) angezeigt wird, wenn eine automatisch generierte Linkgruppe verwendet wird.
#### `SidebarConfig` <a id="sidebarconfig"></a>

```ts
interface SidebarConfig {  label?: string;  order?: number;  hidden?: boolean;  badge?: string | BadgeConfig;  attrs?: Record<string, string | number | boolean | undefined>;}
```

#### `label` <a id="label"></a>

**Typ:** `string`  

**Standard:** der Seitentitel ([`title`](#title-erforderlich))
Legt die Bezeichnung für diese Seite in der Seitenleiste fest, wenn sie in einer automatisch generierten Linkgruppe angezeigt wird.
*src/content/docs/example.md*

```md
---title: Über dieses Projektsidebar:  label: Infos---
```

#### `order` <a id="order"></a>

**Typ:** `number`
Steuere die Reihenfolge dieser Seite beim Sortieren einer automatisch erstellten Gruppe von Links.
Niedrigere Nummern werden in der Linkgruppe weiter oben angezeigt.
*src/content/docs/example.md*

```md
---title: Erste Seitesidebar:  order: 1---
```

#### `hidden` <a id="hidden"></a>

**Typ:** `boolean`  

**Standard:** `false`
Verhindert, dass diese Seite in eine automatisch generierte Seitenleistengruppe aufgenommen wird.
*src/content/docs/example.md*

```md
---title: Versteckte Seitesidebar:  hidden: true---
```

#### `badge` <a id="badge"></a>

**Typ:** `string | BadgeConfig`
Füge der Seite in der Seitenleiste ein Abzeichen hinzu, wenn es in einer automatisch generierten Gruppe von Links angezeigt wird.
Bei Verwendung einer Zeichenkette wird das Abzeichen mit einer Standard-Akzentfarbe angezeigt.
Optional kann ein [`BadgeConfig`-Objekt](/de/reference/configuration/#badgeconfig) mit den Feldern `text`, `variant` und `class` übergeben werden, um das Abzeichen anzupassen.
*src/content/docs/example.md*

```md
---title: Seite mit einem Badgesidebar:  # Verwendet die Standardvariante, die der Akzentfarbe deiner Website entspricht  badge: Neu---
```

*src/content/docs/example.md*

```md
---title: Seite mit einem Abzeichensidebar:  badge:    text: Experimentell    variant: caution---
```

#### `attrs` <a id="attrs"></a>

**Typ:** `Record<string, string | number | boolean | undefined>`
HTML-Attribute, die dem Seitenlink in der Seitenleiste hinzugefügt werden, wenn er in einer automatisch generierten Gruppe von Links angezeigt wird.
Wenn [`autogenerate.attrs`](/de/guides/sidebar/#benutzerdefinierte-html-attribute-f%C3%BCr-automatisch-generierte-links) für die automatisch generierte Gruppe, zu welcher diese Seite gehört, festgelegt ist, werden Frontmatter-Attribute mit den Gruppenattributen zusammengeführt.
*src/content/docs/example.md*

```md
---title: Seite im neuen Tab öffnensidebar:  # Dies öffnet den Link in einem neuen Tab  attrs:    target: _blank---
```

## Frontmatter-Schema anpassen <a id="frontmatter-schema-anpassen"></a>

Das Frontmatter-Schema für die Starlight-Content-Collection `docs` wird in `src/content.config.ts` mit dem `docsSchema()`-Helper konfiguriert:
*src/content.config.ts*

```ts
import { defineCollection } from 'astro:content';import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';import { docsSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),};
```

Mehr über Schemata für Content-Collections erfährst du in [„Definieren eines Sammelschemas“](https://docs.astro.build/de/guides/content-collections/#defining-the-collection-schema) in der Astro-Dokumentation.
`docsSchema()` nimmt die folgenden Optionen an:
### `extend` <a id="extend"></a>

**Typ:** Zod-Schema oder Funktion, die ein Zod-Schema zurückgibt  

**Standard:** `z.object({})`
Erweitere das Schema von Starlight um zusätzliche Felder, indem du `extend` in den `docsSchema()`-Optionen setzt.
Der Wert sollte ein [Zod-Schema](https://docs.astro.build/de/guides/content-collections/#datentypen-mit-zod-definieren) sein.
Im folgenden Beispiel geben wir einen strengeren Typ für `description` an, um es zur Pflicht zu machen und fügen ein neues optionales Feld `category` hinzu:
*src/content.config.ts*

```ts
import { defineCollection } from 'astro:content';import { z } from 'astro/zod';import { docsLoader } from '@astrojs/starlight/loaders';import { docsSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({    loader: docsLoader(),    schema: docsSchema({      extend: z.object({        // Mache ein eingebautes Feld erforderlich statt optional.        description: z.string(),        // Füge dem Schema ein neues Feld hinzu.        category: z.enum(['tutorial', 'guide', 'reference']).optional(),      }),    }),  }),};
```

Um die Vorteile der [Astro `image()`-Hilfe](https://docs.astro.build/de/guides/images/#bilder-in-inhaltssammlungen) zu nutzen, verwende eine Funktion, die deine Schemaerweiterung zurückgibt:
*src/content.config.ts*

```ts
import { defineCollection } from 'astro:content';import { z } from 'astro/zod';import { docsLoader } from '@astrojs/starlight/loaders';import { docsSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({    loader: docsLoader(),    schema: docsSchema({      extend: ({ image }) => {        return z.object({          // Füge ein Feld hinzu, das auf ein lokales Bild aufgelöst werden muss.          cover: image(),        });      },    }),  }),};
```