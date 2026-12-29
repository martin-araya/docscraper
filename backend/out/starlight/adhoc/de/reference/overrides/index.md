---
title: Ersetzung von Komponenten Referenz | Starlight
source_url: https://starlight.astro.build/de/reference/overrides
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:52.689984Z'
content_hash: 5b4c666a49054cd8f0a0b9df87daca1053bd75ce9b612e778244ff67c1054a2b
breadcrumbs: []
parent: null
order: 78
license: null
---

# Ersetzung von Komponenten Referenz <a id="_top"></a>

Du kannst Starlights eingebaute Komponenten überschreiben, indem du Pfade zu Ersatzkomponenten in Starlights [`components`](/de/reference/configuration/#components)-Konfigurations­option angibst.
Diese Seite listet alle Komponenten auf, die überschrieben werden können, und verweist auf ihre Standard­implementierungen auf GitHub.
Erfahre mehr in der [Anleitung zum Überschreiben von Komponenten](/de/guides/overriding-components/).
---

## Komponenten <a id="komponenten"></a>

### Head <a id="head"></a>

Diese Komponenten werden innerhalb des `<head>`-Elements jeder Seite gerendert.
Sie sollten nur [innerhalb von `<head>` erlaubte Elemente](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/head#see_also) enthalten.
#### `Head` <a id="head-1"></a>

**Standardkomponente:** [`Head.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/Head.astro)
Diese Komponente wird innerhalb des `<head>` einer jeden Seite gerendert.
Überschreibe diese Komponente nur, wenn es unbedingt notwendig ist.
Bevorzuge die [Konfigurationsoption `head`](/de/reference/configuration/#head), das [Frontmatter-Feld `head`](/de/reference/frontmatter/#head) oder eine [Routendaten-Middleware](/de/guides/route-data/#anpassen-der-routendaten), um die von der Standardkomponente dargestellten Routendaten nach Möglichkeit anzupassen.
#### `ThemeProvider` <a id="themeprovider"></a>

**Standardkomponente:** [`ThemeProvider.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/ThemeProvider.astro)
Diese Komponente wird innerhalb von `<head>` gerendert und richtet die Unterstützung für dunkle/helle Themen ein.
Die Standard-Implementierung enthält ein Inline-Skript, das beim Laden der Seite das Theme festlegt.
---

### Barrierefreiheit <a id="barrierefreiheit"></a>

#### `SkipLink` <a id="skiplink"></a>

**Standardkomponente:** [`SkipLink.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/SkipLink.astro)
Diese Komponente wird als erstes Element innerhalb von `<body>` dargestellt und verweist aus Gründen der Barrierefreiheit auf den Hauptinhalt der Seite.
Die Standard­implementierung ist ausgeblendet, bis ein Benutzer sie durch Tabulatorbewegungen mit der Tastatur aktiviert.
---

### Layout <a id="layout"></a>

Diese Komponenten sind für das Layout der Starlight-Komponenten und die Verwaltung von Ansichten über verschiedene Haltepunkte hinweg verantwortlich.
Das Überschreiben dieser Komponenten ist mit erheblicher Komplexität verbunden.
Wenn möglich, bevorzuge das Überschreiben einer Komponente auf einer niedrigeren Ebene.
#### `PageFrame` <a id="pageframe"></a>

**Standardkomponente:** [`PageFrame.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/PageFrame.astro)  

**Benannte Slots:** `header`, `sidebar`
Diese Layout-Komponente beinhaltet den größten Teil des Seiteninhalts.
Die Standard­implementierung richtet das Layout aus Kopfzeile, Seitenleiste und Hauptbereich ein und beinhaltet die benannten Slots `header` und `sidebar` zusammen mit einem Standard-Slot für den Hauptinhalt.
Sie rendert auch [`<MobileMenuToggle />`](#mobilemenutoggle), um das Umschalten der Seitenleisten­navigation auf kleinen (mobilen) Viewports zu unterstützen.
#### `MobileMenuToggle` <a id="mobilemenutoggle"></a>

**Standardkomponente:** [`MobileMenuToggle.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/MobileMenuToggle.astro)
Diese Komponente wird innerhalb von [`<PageFrame>`](#pageframe) gerendert und ist für das Umschalten der Seitenleisten­navigation auf kleinen (mobilen) Viewports verantwortlich.
#### `TwoColumnContent` <a id="twocolumncontent"></a>

**Standardkomponente:** [`TwoColumnContent.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/TwoColumnContent.astro)  

**Benannter Slot:** `right-sidebar`
Dies ist die Layout-Komponente, welche die Hauptinhaltsspalte und die rechte Seitenleiste (Inhaltsverzeichnis) beinhaltet.
Die Standard­implementierung behandelt den Wechsel zwischen einem einspaltigen Layout mit kleinem Sichtfeld und einem zweispaltigen Layout mit größerem Sichtfeld.
---

### Kopfzeile <a id="kopfzeile"></a>

Diese Komponenten stellen die obere Navigationsleiste von Starlight dar.
#### `Header` <a id="header"></a>

**Standardkomponente:** [`Header.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/Header.astro)
Diese Kopfzeilen-Komponente wird oben auf jeder Seite angezeigt.
Die Standard­implementierung zeigt [`<SiteTitle />`](#sitetitle), [`<Search />`](#search), [`<SocialIcons />`](#socialicons), [`<ThemeSelect />`](#themeselect), und [`<LanguageSelect />`](#languageselect).
#### `SiteTitle` <a id="sitetitle"></a>

**Standardkomponente:** [`SiteTitle.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/SiteTitle.astro)
Diese Komponente wird am Anfang der Kopfzeile der Website gerendert, um den Titel der Website darzustellen.
Die Standard­implementierung enthält die Logik für die Darstellung von Logos, die in der Starlight-Konfiguration definiert sind.
#### `Search` <a id="search"></a>

**Standardkomponente:** [`Search.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/Search.astro)
Diese Komponente wird verwendet, um Starlights Suchoberfläche darzustellen.
Die Standard­implementierung enthält die Schaltfläche in der Kopfzeile und den Code für die Anzeige eines Suchmodals, wenn darauf geklickt wird, und das Laden von [Pagefinds UI](https://pagefind.app/).
Wenn [`pagefind`](/de/reference/configuration/#pagefind) deaktiviert ist, wird die Standard-Suchkomponente nicht angezeigt.
Wenn du jedoch `Search` überschreibst, wird deine benutzerdefinierte Komponente immer angezeigt, auch wenn die Konfigurations­option `pagefind` auf `false` gesetzt ist.
So kannst du eine Benutzeroberfläche für alternative Suchanbieter hinzufügen, wenn du Pagefind deaktivierst.
#### `SocialIcons` <a id="socialicons"></a>

**Standardkomponente:** [`SocialIcons.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/SocialIcons.astro)
Diese Komponente wird in der Kopfzeile der Website gerendert und enthält Symbol-Links zu sozialen Netzwerken.
Die Standard­implementierung verwendet die Option [`social`](/de/reference/configuration/#social) in der Starlight-Konfiguration, um Symbole und Links darzustellen.
#### `ThemeSelect` <a id="themeselect"></a>

**Standardkomponente:** [`ThemeSelect.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/ThemeSelect.astro)
Diese Komponente wird in der Kopfzeile der Website gerendert und ermöglicht es den Benutzern, ihr bevorzugtes Farbschema auszuwählen.
#### `LanguageSelect` <a id="languageselect"></a>

**Standardkomponente:** [`LanguageSelect.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/LanguageSelect.astro)
Die Komponente wird in der Kopfzeile der Website angezeigt und ermöglicht es den Nutzern, die Sprache auszuwählen.
---

### Globale Seitenleiste <a id="globale-seitenleiste"></a>

Die globale Seitenleiste von Starlight enthält die Hauptnavigation der Website.
Bei schmalen Ansichtsfenstern ist diese hinter einem Dropdown-Menü versteckt.
#### `Sidebar` <a id="sidebar"></a>

**Standardkomponente:** [`Sidebar.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/Sidebar.astro)
Diese Komponente wird vor dem Seiteninhalt gerendert und enthält die globale Navigation.
Die Standard­implementierung wird als Seitenleiste in ausreichend breiten Ansichtsfenstern und innerhalb eines Dropdown-Menüs in kleinen (mobilen) Ansichtsfenstern angezeigt.
Sie rendert auch [`<MobileMenuFooter />`](#mobilemenufooter), um zusätzliche Elemente innerhalb des mobilen Menüs anzuzeigen.
#### `MobileMenuFooter` <a id="mobilemenufooter"></a>

**Standardkomponente:** [`MobileMenuFooter.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/MobileMenuFooter.astro)
Diese Komponente wird am unteren Ende des mobilen Dropdown-Menüs gerendert.
Die Standard­implementierung rendert [`<ThemeSelect />`](#themeselect) und [`<LanguageSelect />`](#languageselect).
---

### Seitenleiste des Inhalts <a id="seitenleiste-des-inhalts"></a>

Die Seitenleiste von Starlight ist für die Anzeige eines Inhalts­verzeichnisses verantwortlich, welches die Untertitel der aktuellen Seite anzeigt.
Bei schmalen Ansichtsfenstern wird diese Leiste zu einem Dropdown-Menü.
#### `PageSidebar` <a id="pagesidebar"></a>

**Standardkomponente:** [`PageSidebar.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/PageSidebar.astro)
Diese Komponente wird vor dem Inhalt der Hauptseite gerendert, um ein Inhaltsverzeichnis anzuzeigen.
Die Standard­implementierung rendert [`<TableOfContents />`](#tableofcontents) und [`<MobileTableOfContents />`](#mobiletableofcontents).
#### `TableOfContents` <a id="tableofcontents"></a>

**Standardkomponente:** [`TableOfContents.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/TableOfContents.astro)
Eine Komponente zur Darstellung des Inhalts­verzeichnisses der aktuellen Seite in breiteren Ansichtsfenstern.
#### `MobileTableOfContents` <a id="mobiletableofcontents"></a>

**Standardkomponente:** [`MobileTableOfContents.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/MobileTableOfContents.astro)
Diese Komponente zeigt das Inhaltsverzeichnis der aktuellen Seite auf kleinen (mobilen) Viewports an.
---

### Inhalt <a id="inhalt"></a>

Folgende Komponenten werden in der Hauptspalte des Seiteninhalts wiedergegeben.
#### `Banner` <a id="banner"></a>

**Standardkomponente:** [`Banner.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/Banner.astro)
Diese Bannerkomponente wird oben auf jeder Seite angezeigt.
Die Standard-Implementierung verwendet den [`banner`](/de/reference/frontmatter/#banner)-Frontmatter-Wert der Seite, um zu entscheiden, ob sie gerendert wird oder nicht.
#### `ContentPanel` <a id="contentpanel"></a>

**Standardkomponente:** [`ContentPanel.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/ContentPanel.astro)
Diese Layout-Komponente beinhaltet Abschnitte der Hauptinhaltsspalte.
#### `PageTitle` <a id="pagetitle"></a>

**Standardkomponente:** [`PageTitle.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/PageTitle.astro)
Eine Komponente, welche das `<h1>`-Element für die aktuelle Seite enthält.
Implementierungen sollten sicherstellen, dass sie `id="_top"` auf dem `<h1>`-Element wie in der Standard­implementierung setzen.
#### `DraftContentNotice` <a id="draftcontentnotice"></a>

**Standardkomponente:** [`DraftContentNotice.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/DraftContentNotice.astro)
Hinweis, der den Nutzern während der Entwicklung angezeigt wird, wenn die aktuelle Seite als Entwurf markiert ist.
#### `FallbackContentNotice` <a id="fallbackcontentnotice"></a>

**Standardkomponente:** [`FallbackContentNotice.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/FallbackContentNotice.astro)
Ein Hinweis, welcher den Benutzern auf der Seite angezeigt wird, für die keine Übersetzung in der aktuellen Sprache verfügbar ist.
Wird nur auf mehrsprachigen Websites verwendet.
#### `Hero` <a id="hero"></a>

**Standardkomponente:** [`Hero.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/Hero.astro)
Diese Komponente wird am oberen Rand der Seite angezeigt, wenn [`hero`](/de/reference/frontmatter/#hero) im Frontmatter festgelegt ist.
Die Standard­implementierung zeigt einen großen Titel, eine Tagline und Call-to-Action-Links neben einem optionalen Bild.
#### `MarkdownContent` <a id="markdowncontent"></a>

**Standardkomponente:** [`MarkdownContent.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/MarkdownContent.astro)
Diese Komponente wird um den Hauptinhalt jeder Seite herum gerendert.
Die Standard­implementierung richtet grundlegende Styles ein, die auf Markdown-Inhalte angewendet werden.
Die Markdown-Inhaltsstile werden auch in der Datei `@astrojs/starlight/style/markdown.css` veröffentlicht und auf die CSS-Klasse `.sl-markdown-content` bezogen.
---

### Fußzeile <a id="fußzeile"></a>

Diese Komponenten werden am unteren Ende der Hauptspalte des Seiteninhalts dargestellt.
#### `Footer` <a id="footer"></a>

**Standardkomponente:** [`Footer.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/Footer.astro)
Diese Fußzeile-Komponente wird am unteren Rand jeder Seite angezeigt.
Die Standard­implementierung zeigt [`<LastUpdated />`](#lastupdated), [`<Pagination />`](#pagination), und .
#### `LastUpdated` <a id="lastupdated"></a>

**Standardkomponente:** [`LastUpdated.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/LastUpdated.astro)
Eine Komponente, die in der Fußzeile der Seite gerendert wird, um das zuletzt aktualisierte Datum anzuzeigen.
#### `EditLink` <a id="editlink"></a>

**Standardkomponente:** [`EditLink.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/EditLink.astro)
Die Komponente wird in der Fußzeile der Seite gerendert, um einen Link anzuzeigen, über den die Seite bearbeitet werden kann.
#### `Pagination` <a id="pagination"></a>

**Standardkomponente:** [`Pagination.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/components/Pagination.astro)
Diese Komponente wird in der Fußzeile der Seite gerendert, um Navigationspfeile zwischen vorherigen/nächsten Seiten anzuzeigen.