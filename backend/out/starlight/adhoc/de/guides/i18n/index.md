---
title: Internationalisierung (i18n) | Starlight
source_url: https://starlight.astro.build/de/guides/i18n
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:32.732395Z'
content_hash: 695ae8c564869ad6667a192eeed2b8b7aff933d7f9b1923e10442b86c2c07ad9
breadcrumbs: []
parent: null
order: 67
license: null
---

# Internationalisierung (i18n) <a id="_top"></a>

Starlight bietet eingebaute Unterstützung für mehrsprachige Websites, einschließlich Routing, Fallback-Inhalten und vollständiger Unterstützung für Sprachen mit Schreibrichtung von rechts nach links (RTL).
## Konfiguriere i18n <a id="konfiguriere-i18n"></a>

1. Teile Starlight mit, welche Sprachen du unterstützt, indem du [`locales`](/de/reference/configuration/#locales) und [`defaultLocale`](/de/reference/configuration/#defaultlocale) an die Starlight Integration übergibst:

Dein `defaultLocale` wird für Fallback-Inhalte und UI-Labels verwendet, wähle also die Sprache, in der du am ehesten mit dem Schreiben von Inhalten beginnen wirst oder für die du bereits Inhalte hast.

*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Meine Dokumentation',      // Lege Englisch als Standardsprache für diese Website fest.      defaultLocale: 'en',      locales: {        // Englische Dokumentation in `src/content/docs/en/`        en: {          label: 'English',        },        // Vereinfachte chinesische Dokumentation in `src/content/docs/zh-cn/`        'zh-cn': {          label: '简体中文',          lang: 'zh-CN',        },        // Arabische Dokumentation in `src/content/docs/ar/`        ar: {          label: 'العربية',          dir: 'rtl',        },      },    }),  ],});
```
2. Erstelle ein Verzeichnis für jede Sprache in `src/content/docs/`.
Für die oben gezeigte Konfiguration erstellst du zum Beispiel die folgenden Verzeichnisse:
src/
content/
docs/
ar/…en/…zh-cn/…
3. Du kannst nun Inhaltsdateien in deinen Sprach­verzeichnissen hinzufügen. Verwende den gleichen Dateinamen, um Seiten in verschiedenen Sprachen zuzuordnen und nutze Starlights volle i18n-Funktionen, einschließlich Fallback-Inhalte, Übersetzungs­hinweise und mehr.
Erstelle zum Beispiel `ar/index.md` und `en/index.md`, um die Homepage für Arabisch bzw. Englisch darzustellen.

Für fortgeschrittene i18n-Szenarien unterstützt Starlight auch die Konfiguration der Internationalisierung mit [Astro’s `i18n`-Konfigurations­option](https://docs.astro.build/de/guides/internationalization/#configure-i18n-routing).
### Ein Root-Gebietsschema verwenden <a id="ein-root-gebietsschema-verwenden"></a>

Du kannst ein „Root“-Gebietsschema verwenden, um eine Sprache ohne i18n-Präfix in ihrem Pfad anzubieten. Wenn zum Beispiel Englisch dein Root-Gebietsschema ist, würde ein englischer Seitenpfad unter `/about` anstelle von `/en/about` zu finden sein.
Um ein Root-Gebietsschema festzulegen, verwende den Schlüssel `root` in deiner `locales`-Konfiguration. Wenn das Root-Gebietsschema auch das Standardgebietsschema für deinen Inhalt ist, entferne `defaultLocale` oder setze es auf `'root'`.
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'Meine Dokumentation',      defaultLocale: 'root', // optional      locales: {        root: {          label: 'English',          lang: 'en', // lang ist für Root-Gebietsschemas erforderlich        },        'zh-cn': {          label: '简体中文',          lang: 'zh-CN',        },      },    }),  ],});
```

Wenn du ein `root`-Gebietsschema verwendest, speichere die Seiten für diese Sprache direkt in `src/content/docs/`, anstatt in einem eigenen Sprachordner. Zum Beispiel sind hier die Homepage-Dateien für Englisch und Chinesisch bei Verwendung der obigen Konfiguration:
- 

> **src/**

  - 

> **content/**

    - 

> **docs/**

      - **index.md**
      - 

> **zh-cn/**

        - **index.md**

#### Einsprachige Websites <a id="einsprachige-websites"></a>

Standardmäßig ist Starlight eine einsprachige (englische) Website. Um eine einsprachige Website in einer anderen Sprache zu erstellen, setze diese als `root` in deiner `locales` Konfiguration:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'My Docs',      locales: {        root: {          label: '简体中文',          lang: 'zh-CN',        },      },    }),  ],});
```

Dies ermöglicht es dir, die Standardsprache von Starlight zu überschreiben, ohne andere Internationalisierungs­funktionen für mehrsprachige Websites zu aktivieren, wie z. B. die Sprachauswahl.
## Fallback-Inhalt <a id="fallback-inhalt"></a>

Starlight erwartet, dass du äquivalente Seiten in allen deinen Sprachen erstellst. Wenn du zum Beispiel eine `en/about.md`-Datei hast, erstelle eine `about.md` für jede andere Sprache, die du unterstützt. Dies ermöglicht Starlight, automatisch Fallback-Inhalte für Seiten zu liefern, die noch nicht übersetzt wurden.
Wenn für eine Sprache noch keine Übersetzung verfügbar ist, zeigt Starlight den Lesern den Inhalt dieser Seite in der Standardsprache (eingestellt über `defaultLocale`). Wenn du z. B. noch keine französische Version deiner “About”-Seite erstellt hast und deine Standardsprache Englisch ist, werden Besucher von `/fr/about` den englischen Inhalt von `/en/about` sehen, mit einem Hinweis, dass diese Seite noch nicht übersetzt wurde. Auf diese Weise kannst du Inhalte in deiner Standardsprache hinzufügen und sie dann nach und nach übersetzen, wenn du Lust dazu hast.
## Übersetze den Seitentitel <a id="übersetze-den-seitentitel"></a>

Standardmäßig verwendet Starlight denselben Titel für alle Sprachen.
Wenn du den Titel für jedes Gebietsschema anpassen möchtest, kannst du in den Optionen von Starlight ein Objekt an [`title`](/de/reference/configuration/#title-erforderlich) übergeben:
*astro.config.mjs*

```js
import { defineConfig } from 'astro/config';import starlight from '@astrojs/starlight';
export default defineConfig({  integrations: [    starlight({      title: 'My Docs',      title: {        en: 'My Docs',        'zh-CN': '我的文档',      },      defaultLocale: 'en',      locales: {        en: { label: 'English' },        'zh-cn': { label: '简体中文', lang: 'zh-CN' },      },    }),  ],});
```

## Starlights UI übersetzen <a id="starlights-ui-übersetzen"></a>

Starlight bietet nicht nur übersetzte Inhaltsdateien, sondern auch die Möglichkeit, die Standard-Benutzeroberfläche zu übersetzen (z. B. die Überschrift „Auf dieser Seite“ im Inhaltsverzeichnis), sodass deine Leser deine Website vollständig in der ausgewählten Sprache erleben können.
Arabisch, Chinesisch, Chinesisch (Taiwan), Dänisch, Deutsch, Englisch, Finnisch, Französisch, Galicisch, Griechisch, Hebräisch, Hindi, Indonesisch, Isländisch, Italienisch, Japanisch, Katalanisch, Koreanisch, Lettisch, Mazedonisch, Niederländisch, Norwegisch (Bokmål), Persisch, Polnisch, Portugiesisch, Rumänisch, Russisch, Schwedisch, Slowakisch, Spanisch, Tadschikisch, Thailändisch, Tschechisch, Türkisch, Ukrainisch, Ungarisch und Vietnamesisch werden standardmäßig übersetzt, und wir freuen
uns über [Beiträge zur Aufnahme weiterer
Standardsprachen](https://github.com/withastro/starlight/blob/main/CONTRIBUTING.md).
Du kannst Übersetzungen für zusätzliche Sprachen, die du unterstützt, über die `i18n` Datensammlung zur Verfügung stellen - oder unsere Standard­bezeichnungen überschreiben.
1. Konfiguriere die `i18n` Datensammlung in `src/content.config.ts`, wenn sie nicht bereits konfiguriert ist:

*src/content.config.ts*

```js
import { defineCollection } from 'astro:content';import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';import { docsSchema, i18nSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),  i18n: defineCollection({ loader: i18nLoader(), schema: i18nSchema() }),};
```
2. Erstelle eine JSON-Datei in `src/content/i18n/` für jedes zusätzliche Gebietsschema, für das du UI-Übersetzungsstrings bereitstellen möchtest.
Dies würde zum Beispiel Übersetzungsdateien für Arabisch und vereinfachtes Chinesisch hinzufügen:
src/
content/
i18n/
ar.jsonzh-CN.json
3. Füge Übersetzungen für die Schlüssel hinzu, die in den JSON-Dateien übersetzt werden sollen. Übersetze nur die Werte und belasse die Schlüssel auf Englisch (z. B. `"search.label": "Buscar"`).
Dies sind die englischen Standardwerte der vorhandenen Strings, mit denen Starlight ausgeliefert wird:

Die Codeblöcke von Starlight werden von der [Expressive Code](https://expressive-code.com/) Bibliothek unterstützt.
Du kannst die Übersetzungen für die UI-Strings in derselben JSON-Datei mithilfe von `expressiveCode`-Schlüsseln festlegen:

Die Suchfunktion von Starlight wird von der [Pagefind-Bibliothek](https://pagefind.app/) unterstützt.
Du kannst die Übersetzungen für Pagefinds UI in der gleichen JSON Datei mit `pagefind`-Schlüsseln setzen:

```json
{  "skipLink.label": "Skip to content",  "search.label": "Search",  "search.ctrlKey": "Ctrl",  "search.cancelLabel": "Cancel",  "search.devWarning": "Search is only available in production builds. \nTry building and previewing the site to test it out locally.",  "themeSelect.accessibleLabel": "Select theme",  "themeSelect.dark": "Dark",  "themeSelect.light": "Light",  "themeSelect.auto": "Auto",  "languageSelect.accessibleLabel": "Select language",  "menuButton.accessibleLabel": "Menu",  "sidebarNav.accessibleLabel": "Main",  "tableOfContents.onThisPage": "On this page",  "tableOfContents.overview": "Overview",  "i18n.untranslatedContent": "This content is not available in your language yet.",  "page.editLink": "Edit page",  "page.lastUpdated": "Last updated:",  "page.previousLink": "Previous",  "page.nextLink": "Next",  "page.draft": "This content is a draft and will not be included in production builds.",  "404.text": "Page not found. Check the URL or try using the search bar.",  "aside.note": "Note",  "aside.tip": "Tip",  "aside.caution": "Caution",  "aside.danger": "Danger",  "fileTree.directory": "Directory",  "builtWithStarlight.label": "Built with Starlight",  "heading.anchorLabel": "Section titled “{{title}}”"}
```

```json
{  "expressiveCode.copyButtonCopied": "Copied!",  "expressiveCode.copyButtonTooltip": "Copy to clipboard",  "expressiveCode.terminalWindowFallbackTitle": "Terminal window"}
```

```json
{  "pagefind.clear_search": "Clear",  "pagefind.load_more": "Load more results",  "pagefind.search_label": "Search this site",  "pagefind.filters_label": "Filters",  "pagefind.zero_results": "No results for [SEARCH_TERM]",  "pagefind.many_results": "[COUNT] results for [SEARCH_TERM]",  "pagefind.one_result": "[COUNT] result for [SEARCH_TERM]",  "pagefind.alt_search": "No results for [SEARCH_TERM]. Showing results for [DIFFERENT_TERM] instead",  "pagefind.search_suggestion": "No results for [SEARCH_TERM]. Try one of the following searches:",  "pagefind.searching": "Searching for [SEARCH_TERM]..."}
```

### Übersetzungsschema erweitern <a id="übersetzungsschema-erweitern"></a>

Füge benutzerdefinierte Schlüssel zu den Übersetzungs­wörterbüchern deiner Website hinzu, indem du die Option `extend` in den `i18nSchema()`-Optionen setzt.
Im folgenden Beispiel wird ein neuer, optionaler Schlüssel `custom.label` zu den Standardschlüsseln hinzugefügt:
*src/content.config.ts*

```js
import { defineCollection } from 'astro:content';import { z } from 'astro/zod';import { docsLoader, i18nLoader } from '@astrojs/starlight/loaders';import { docsSchema, i18nSchema } from '@astrojs/starlight/schema';
export const collections = {  docs: defineCollection({ loader: docsLoader(), schema: docsSchema() }),  i18n: defineCollection({    loader: i18nLoader(),    schema: i18nSchema({      extend: z.object({        'custom.label': z.string().optional(),      }),    }),  }),};
```

Mehr über Content-Collection-Schemas erfährst du in [„Ein Sammelschema definieren“](https://docs.astro.build/de/guides/content-collections/#defining-the-collection-schema) in der Astro-Dokumentation.
## UI-Übersetzungen verwenden <a id="ui-übersetzungen-verwenden"></a>

Du kannst auf Starlights [eingebaute UI-Strings](/de/guides/i18n/#starlights-ui-%C3%BCbersetzen) sowie auf [benutzerdefinierte](/de/guides/i18n/#%C3%BCbersetzungsschema-erweitern) und [von Plugins bereitgestellte](/de/reference/plugins/#injecttranslations) UI-Strings über eine einheitliche API zugreifen, die von [i18next](https://www.i18next.com/) unterstützt wird.
Dazu gehört die Unterstützung von Funktionen wie [Interpolation](https://www.i18next.com/translation-function/interpolation) und [Pluralisierung](https://www.i18next.com/translation-function/plurals).
In Astro-Komponenten ist diese API als Teil des [globalen `Astro`-Objekts](https://docs.astro.build/de/reference/api-reference/#locals) als `Astro.locals.t` verfügbar:
*example.astro*

```text
<p dir={Astro.locals.t.dir()}>{Astro.locals.t('404.text')}</p>
```

Du kannst die API auch bei [Endpunkten](https://docs.astro.build/de/guides/endpoints/) verwenden, wo das Objekt `locals` als Teil des [Endpunkt-Kontextes](https://docs.astro.build/de/reference/api-reference/#locals) verfügbar ist:
*src/pages/404.ts*

```ts
export const GET = (context) => {  return new Response(context.locals.t('404.text'));};
```

Im Kontext eines Starlight-Plugins kannst du den Helfer [`useTranslations()`](/de/reference/plugins/#usetranslations) verwenden, um auf diese API für eine bestimmte Sprache zuzugreifen.
Weitere Informationen findest du in der [Plugins Referenz](/de/reference/plugins/).
### Rendering eines UI-Strings <a id="rendering-eines-ui-strings"></a>

Rendere UI-Strings mit der Funktion `locals.t()`.
Dies ist eine Instanz der i18next-Funktion `t()`, die einen UI-String-Schlüssel als erstes Argument nimmt und die entsprechende Übersetzung für die aktuelle Sprache zurückgibt.
Nehmen wir zum Beispiel eine benutzerdefinierte Übersetzungsdatei mit folgendem Inhalt:
*src/content/i18n/de.json*

```json
{  "link.astro": "Astro Dokumentation",  "link.astro.custom": "Astro-Dokumentation für {{feature}}"}
```

Der erste UI-String kann gerendert werden, indem man `'link.astro'` an die Funktion `t()` übergibt:
*src/components/Example.astro*

```text
<a href="https://docs.astro.build/">{Astro.locals.t('link.astro')}</a><!-- Rendert: <a href="...">Astro Dokumentation</a> -->
```

Der zweite UI-String verwendet die [Interpolations­syntax](https://www.i18next.com/translation-function/interpolation) von i18next für den Platzhalter `{{feature}}`.
Der Wert für `feature` muss in einem Optionsobjekt gesetzt werden, das als zweites Argument an `t()` übergeben wird:
*src/components/Example.astro*

```text
<a href="https://docs.astro.build/en/guides/actions/">  {Astro.locals.t('link.astro.custom', { feature: 'Astro Actions' })}</a><!-- Rendert: <a href="...">Astro-Dokumentation für Astro Actions</a> -->
```

In der [i18next-Dokumentation](https://www.i18next.com/overview/api#t) findest du weitere Informationen darüber, wie du die Funktion `t()` mit Interpolation, Formatierung und mehr verwenden kannst.
### Fortgeschrittene APIs <a id="fortgeschrittene-apis"></a>

#### `t.all()` <a id="tall"></a>

Die Funktion `locals.t.all()` gibt ein Objekt zurück, das alle für das aktuelle Gebietsschema verfügbaren UI-Strings enthält.
*src/components/Example.astro*

```text
---const allStrings = Astro.locals.t.all();//    ^//    {//      "skipLink.label": "Zum Inhalt springen",//      "search.label": "Suche",//      …//    }---
```

#### `t.exists()` <a id="texists"></a>

Um zu überprüfen, ob ein Übersetzungs­schlüssel existiert, verwende die Funktion `locals.t.exists()` mit dem Übersetzungs­schlüssel als erstem Argument.
Gib ein optionales zweites Argument an, wenn du überprüfen möchtest, ob eine Übersetzung für eine bestimmte Sprache vorhanden ist.
*src/components/Example.astro*

```text
---const keyExists = Astro.locals.t.exists('a.key');//    ^ trueconst keyExistsInFrench = Astro.locals.t.exists('other.key', { lngs: ['fr'] });//    ^ false---
```

Siehe [Verweis auf `exists()` in der i18next-Dokumentation](https://www.i18next.com/overview/api#exists) für weitere Informationen.
#### `t.dir()` <a id="tdir"></a>

Die Funktion `locals.t.dir()` gibt die Textrichtung des aktuellen oder eines bestimmten Gebietsschemas zurück.
*src/components/Example.astro*

```text
---const currentDirection = Astro.locals.t.dir();//    ^//    'ltr'const arabicDirection = Astro.locals.t.dir('ar');//    ^//    'rtl'---
```

Weitere Informationen findest du in der [`dir()`-Referenz in der i18next-Dokumentation](https://www.i18next.com/overview/api#dir).
## Zugriff auf das aktuelle Gebietsschema <a id="zugriff-auf-das-aktuelle-gebietsschema"></a>

Du kannst [`Astro.currentLocale`](https://docs.astro.build/de/reference/api-reference/#currentlocale) verwenden, um das aktuelle Gebietsschema in `.astro`-Komponenten zu lesen.
Das folgende Beispiel liest das aktuelle Gebietsschema aus und verwendet es mithilfe der [`getRelativeLocaleUrl()`](https://docs.astro.build/de/reference/modules/astro-i18n/#getrelativelocaleurl)-Methode, um einen Link zu einer Informationsseite in der aktuellen Sprache zu erzeugen:
*src/components/AboutLink.astro*

```text
---import { getRelativeLocaleUrl } from 'astro:i18n';---
<a href={getRelativeLocaleUrl(Astro.currentLocale ?? 'en', 'about')}>  Über uns</a>
```