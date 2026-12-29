---
title: Routendaten Referenz | Starlight
source_url: https://starlight.astro.build/de/reference/route-data
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:45.730995Z'
content_hash: cf4ab9cb9bbce1f5d8429c5ca65a3f0e69f2f4ca88b2f72d9fb06a33901e505c
breadcrumbs: []
parent: null
order: 80
license: null
---

# Routendaten Referenz <a id="_top"></a>

Das Routendatenobjekt von Starlight enthält Informationen über die aktuelle Seite.
Erfahre mehr darüber, wie das Datenmodell von Starlight funktioniert, in der [„Routendaten“-Anleitung](/de/guides/route-data/).
In Astro-Komponenten greifst du auf die Routendaten von `Astro.locals.starlightRoute` zu:
*src/components/Custom.astro*

```text
---const { hasSidebar } = Astro.locals.starlightRoute;---
```

In der [Routen-Middleware](/de/guides/route-data/#anpassen-der-routendaten) greifst du auf die Routendaten aus dem Kontextobjekt zu, das an deine Middleware-Funktion übergeben wird:
*src/routeData.ts*

```ts
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';
export const onRequest = defineRouteMiddleware((context) => {  const { hasSidebar } = context.locals.starlightRoute;});
```

## `starlightRoute` <a id="starlightroute"></a>

Das Objekt `starlightRoute` hat die folgenden Eigenschaften:
### `dir` <a id="dir"></a>

**Typ:** `'ltr' | 'rtl'`
Schreibrichtung der Seite.
### `lang` <a id="lang"></a>

**Typ:** `string`
BCP-47-Sprachkennzeichen für das Gebietsschema dieser Seite, z. B. `de`, `zh-CN` oder `pt-BR`.
### `locale` <a id="locale"></a>

**Typ:** `string | undefined`
Der Basispfad, unter dem eine Sprache angeboten wird. `undefined` für Root-Locale-Slugs.
### `siteTitle` <a id="sitetitle"></a>

**Typ:** `string`
Der Seitentitel für das Gebietsschema dieser Seite.
### `siteTitleHref` <a id="sitetitlehref"></a>

**Typ:** `string`
Der Wert für das Attribut `href` des Seitentitels, der auf die Homepage zurückverweist, z. B. `/`.
Bei mehrsprachigen Websites wird hier das aktuelle Gebietsschema angegeben, z. B. `/en/` oder `/zh-cn/`.
### `id` <a id="id"></a>

**Typ:** `string`
Der Slug für diese Seite.
### `isFallback` <a id="isfallback"></a>

**Typ:** `boolean | undefined`
`true`, wenn diese Seite in der aktuellen Sprache unübersetzt ist und Fallback-Inhalte aus dem Standardgebiets­schema verwendet.
Wird nur in mehrsprachigen Websites verwendet.
### `entryMeta` <a id="entrymeta"></a>

**Typ:** `{ dir: 'ltr' | 'rtl'; lang: string }`
Gebietsschema-Metadaten für den Seiteninhalt. Kann sich von den Werten des Gebietsschemas auf oberster Ebene unterscheiden, wenn eine Seite Fallback-Inhalte verwendet.
### `entry` <a id="entry"></a>

Der Astro-Content-Collection-Eintrag für die aktuelle Seite.
Beinhaltet Frontmatter-Werte für die aktuelle Seite in `entry.data`.
```ts
entry: {  data: {    title: string;    description: string | undefined;    // usw.  }}
```

Erfahre mehr über die Form dieses Objekts in der Referenz zum [Astro-Typ `CollectionEntry`](https://docs.astro.build/de/reference/modules/astro-content/#collectionentry).
### `sidebar` <a id="sidebar"></a>

**Typ:** `Array<SidebarLink | SidebarGroup>`
Seitennavigations­einträge für diese Seite.
Jeder Eintrag ist entweder ein Seitenleisten-Link oder eine Seitenleisten-Gruppe.
#### `SidebarLink`-Typ <a id="sidebarlink-typ"></a>

Einträge für Seitenleisten-Links sind Links, die in der Seitenleiste angezeigt werden, und weisen folgende Eigenschaften auf:
##### `type` <a id="type"></a>

**Typ:** `'link'`
Der Typ, der diesen Eintrag als Seitenleisten-Link kennzeichnet.
##### `label` <a id="label"></a>

**Typ:** `string`
Die Bezeichnung des Links.
##### `href` <a id="href"></a>

**Typ:** `string`
Die URL, auf die der Link verweist.
##### `isCurrent` <a id="iscurrent"></a>

**Typ:** `boolean`
`true`, wenn der Link auf die aktuelle Seite verweist.
##### `attrs` <a id="attrs"></a>

**Typ:** `Record<string, string | number | boolean | undefined>`
HTML-Attribute, die dem gerenderten `<a>`-Element hinzugefügt wurden.
##### `badge` <a id="badge"></a>

**Typ:** `{ text: string; variant: 'note' | 'danger' | 'success' | 'caution' | 'tip' | 'default'; class?: string } | undefined`
Konfiguration des Abzeichens, das gegebenenfalls neben der Link-Bezeichnung angezeigt wird.
Weitere Informationen findest du in der [Referenz zu den Eigenschaften der `<Badge>`-Komponente](/de/components/badges/#badge-eigenschaften).
##### `autogenerate` <a id="autogenerate"></a>

**Typ:** `{ directory: string } | undefined`
Bei Links, die aus einem [automatisch generierten Seitenleisten-Eintrag](/de/guides/sidebar/#automatisch-generierte-links) erstellt wurden, entspricht `directory` dem unter [`autogenerate.directory`](/de/reference/configuration/#sidebar) konfigurierten Wert.
Wenn die [`sidebar`](/de/reference/configuration/#sidebar) nicht konfiguriert ist, generiert Starlight Einträge für alle Dokumentations­seiten und verwendet eine leere Zeichenfolge (`''`) als Wert für `directory`.
#### `SidebarGroup`-Typ <a id="sidebargroup-typ"></a>

Einträge in der Seitenleistengruppe stellen eine Gruppe von Links dar, die in der Seitenleiste angezeigt werden, und weisen folgende Eigenschaften auf:
##### `type` <a id="type-1"></a>

**Typ:** `'group'`
Der Typ, der diesen Eintrag als Seitenleistengruppe kennzeichnet.
##### `label` <a id="label-1"></a>

**Typ:** `string`
Die Bezeichnung der Gruppe.
##### `entries` <a id="entries"></a>

**Typ:** `Array<SidebarLink | SidebarGroup>`
Die verschachtelten Einträge in der Seitenleiste innerhalb dieser Gruppe, bei denen es sich entweder um Links oder um Gruppen handeln kann.
##### `collapsed` <a id="collapsed"></a>

**Typ:** `boolean`
Ob die Gruppe standardmäßig eingeklappt ist.
##### `badge` <a id="badge-1"></a>

**Typ:** `{ text: string; variant: 'note' | 'danger' | 'success' | 'caution' | 'tip' | 'default'; class?: string } | undefined`
Konfiguration des Abzeichens, das gegebenenfalls neben der Gruppenbezeichnung angezeigt wird.
Weitere Informationen findest du in der [Referenz zu den Eigenschaften der `<Badge>`-Komponente](/de/components/badges/#badge-eigenschaften).
##### `autogenerate` <a id="autogenerate-1"></a>

**Typ:** `{ directory: string } | undefined`
Bei Gruppen, die aus einem [automatisch generierten Seitenleisten-Eintrag](/de/guides/sidebar/#automatisch-generierte-links) erstellt wurden, entspricht `directory` dem konfigurierten Wert für [`autogenerate.directory`](/de/reference/configuration/#sidebar).
Wenn die [`sidebar`](/de/reference/configuration/#sidebar) nicht konfiguriert ist, generiert Starlight Einträge für alle Dokumentations­seiten und verwendet eine leere Zeichenfolge (`''`) als Wert für `directory`.
### `hasSidebar` <a id="hassidebar"></a>

**Typ:** `boolean`
Ob die Seitenleiste auf dieser Seite angezeigt werden soll oder nicht.
### `pagination` <a id="pagination"></a>

**Typ:** `{ prev: SidebarLink | undefined; next: SidebarLink | undefined }`
Links zur vorherigen und nächsten Seite in der Seitenleiste, falls aktiviert.
### `toc` <a id="toc"></a>

**Typ:** `{ minHeadingLevel: number; maxHeadingLevel: number; items: TocItem[] } | undefined`
Inhaltsverzeichnis für diese Seite, falls aktiviert.
### `headings` <a id="headings"></a>

**Typ:** `{ depth: number; slug: string; text: string }[]`
Array aller Markdown-Überschriften, die aus der aktuellen Seite extrahiert wurden.
Verwende stattdessen [`toc`](#toc), wenn du eine Inhaltsverzeichnis-Komponente erstellen willst, die die Konfigurations­optionen von Starlight berücksichtigt.
### `lastUpdated` <a id="lastupdated"></a>

**Typ:** `Date | undefined`
JavaScript `Date` Objekt, welches angibt, wann diese Seite zuletzt aktualisiert wurde, falls aktiviert.
### `editUrl` <a id="editurl"></a>

**Typ:** `URL | undefined`
`URL`-Objekt für die Adresse, unter der diese Seite bearbeitet werden kann, falls aktiviert.
### `head` <a id="head"></a>

**Typ:** [`HeadConfig[]`](/de/reference/configuration/#headconfig)
Array mit allen Tags, die in den `<head>` der aktuellen Seite aufgenommen werden sollen.
Enthält wichtige Tags wie `<title>` und `<meta charset="utf-8">`.
## Hilfsmittel <a id="hilfsmittel"></a>

### `defineRouteMiddleware()` <a id="defineroutemiddleware"></a>

Verwende die Hilfsfunktion `defineRouteMiddleware()`, um dein Route-Middleware-Modul zu typisieren:
*src/routeData.ts*

```ts
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';
export const onRequest = defineRouteMiddleware((context) => {  // ...});
```

### `StarlightRouteData`-Typ <a id="starlightroutedata-typ"></a>

Wenn du Code schreibst, der mit den Routendaten von Starlight arbeiten muss, kannst du den Typ `StarlightRouteData` importieren, damit er der Form von `Astro.locals.starlightRoute` entspricht.
Im folgenden Beispiel aktualisiert die Funktion `usePageTitleInTOC()` die Routedaten so, dass der Titel der aktuellen Seite als Beschriftung für den ersten Eintrag im Inhaltsverzeichnis verwendet wird und die Standard­beschriftung „Überblick“ ersetzt.
Mit dem Typ `StarlightRouteData` kannst du prüfen, ob die Änderungen der Routendaten gültig sind.
*src/route-utils.ts*

```ts
import type { StarlightRouteData } from '@astrojs/starlight/route-data';
export function usePageTitleInTOC(starlightRoute: StarlightRouteData) {  const overviewLink = starlightRoute.toc?.items[0];  if (overviewLink) {    overviewLink.text = starlightRoute.entry.data.title;  }}
```

Diese Funktion kann dann von einer Route Middleware aufgerufen werden:
*src/route-middleware.ts*

```ts
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';import { usePageTitleInTOC } from './route-utils';
export const onRequest = defineRouteMiddleware((context) => {  usePageTitleInTOC(context.locals.starlightRoute);});
```