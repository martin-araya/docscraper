---
title: Inhalte in Markdown verfassen | Starlight
source_url: https://starlight.astro.build/de/guides/authoring-content
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:39.212198Z'
content_hash: a8ef0eb89b90b2b2ee93378956f3372a4cbe2d0dd23fc8bb016f569d8984ca46
breadcrumbs: []
parent: null
order: 64
license: null
---

# Inhalte in Markdown verfassen <a id="_top"></a>

Starlight unterstützt die gesamte Bandbreite der [Markdown](https://daringfireball.net/projects/markdown/)-Syntax in `.md`-Dateien sowie [YAML](https://dev.to/paulasantamaria/introduction-to-yaml-125f) im Frontmatter, um Metadaten wie Titel und Beschreibung zu definieren.
Bitte prüfe die [MDX-Dokumentation](https://mdxjs.com/docs/what-is-mdx/#markdown) oder [Markdoc-Dokumentation](https://markdoc.dev/docs/syntax), wenn du diese Dateiformate verwendest, da die Unterstützung und Verwendung von Markdown unterschiedlich sein kann.
## Frontmatter <a id="frontmatter"></a>

Du kannst einzelne Seiten in Starlight anpassen, indem du Werte in ihrem Frontmatter festlegst.
Frontmatter wird oben in deinen Dateien zwischen `---`-Trennzeichen festgelegt:
*src/content/docs/example.md*

```md
---title: Mein Seitentitel---
Nach dem zweiten `---` folgt der Seiteninhalt.
```

Jede Seite muss mindestens einen `title` enthalten.
Alle verfügbaren Felder und Informationen zum Hinzufügen benutzerdefinierter Felder findest du in der [Frontmatter-Referenz](/de/reference/frontmatter/).
## Inline-Styles <a id="inline-styles"></a>

Text kann **fett**, *kursiv* oder ~~durchgestrichen~~ sein.
```md
Text kann **fett**, _kursiv_ oder ~~durchgestrichen~~ sein.
```

Du kannst [auf eine andere Seite](/de/getting-started/) verlinken.
```md
Du kannst [auf eine andere Seite](/de/getting-started/) verlinken.
```

Du kannst `inline code` mit Backticks hervorheben.
```md
Du kannst `inline code` mit Backticks hervorheben.
```

## Bilder <a id="bilder"></a>

Bilder in Starlight verwenden [Astros eingebaute optimierte Asset-Unterstützung](https://docs.astro.build/de/guides/images/).
Markdown und MDX unterstützen die Markdown-Syntax für die Anzeige von Bildern, einschließlich Alt-Text für Bildschirmleser und unterstützende Technologien.
![Eine Illustration von Planeten und Sternen mit dem Wort „astro“](https://raw.githubusercontent.com/withastro/docs/main/public/default-og-image.png)
```md
![Eine Illustration von Planeten und Sternen mit dem Wort „astro“](https://raw.githubusercontent.com/withastro/docs/main/public/default-og-image.png)
```

Relative Bildpfade werden auch für in deinem Projekt lokal gespeicherte Bilder unterstützt.
*src/content/docs/page-1.md*

```md
![Ein Raketenschiff im Weltraum](../../assets/images/rocket.svg)
```

## Überschriften <a id="überschriften"></a>

Mit einer Überschrift kannst du den Inhalt strukturieren. Überschriften in Markdown werden durch eine Reihe von `#` am Anfang der Zeile gekennzeichnet.
### Wie du Seiteninhalte in Starlight strukturierst <a id="wie-du-seiteninhalte-in-starlight-strukturierst"></a>

Starlight ist so konfiguriert, dass es automatisch den Seitentitel als Überschrift verwendet und eine „Überblick“-Überschrift an den Anfang des Inhalts­verzeichnisses jeder Seite setzt. Wir empfehlen, jede Seite mit normalem Text zu beginnen und die Seitenüberschriften ab `<h2>` zu verwenden:
```md
---title: Markdown-Anleitungdescription: Wie man Markdown in Starlight benutzt---
Diese Seite beschreibt, wie man Markdown in Starlight benutzt.
## Inline-Stile
## Überschriften
```

### Automatische Überschriften-Ankerlinks <a id="automatische-überschriften-ankerlinks"></a>

Wenn du Überschriften in Markdown verwendest, erhaltst du automatisch Ankerlinks, sodass du direkt auf bestimmte Abschnitte deiner Seite verlinken kannst:
```md
---title: Meine Seite mit Inhaltdescription: Wie man Starlights eingebaute Ankerlinks benutzt---
## Einleitung
Ich kann auf [meine Schlussfolgerung](#schlussfolgerung) weiter unten auf derselben Seite verlinken.
## Schlussfolgerung
`https://meine-site.com/seite1/#einleitung` navigiert direkt zu meiner Einleitung.
```

Überschriften der Ebene 2 (`<h2>`) und der Ebene 3 (`<h3>`) werden automatisch im Inhaltsverzeichnis der Seite angezeigt.
Erfahre mehr darüber, wie Astro Kopfzeilen-IDs verarbeitet, in [der Astro-Dokumentation](https://docs.astro.build/de/guides/markdown-content/#%C3%BCberschriften-ids).
## Nebenbemerkungen <a id="nebenbemerkungen"></a>

Nebenbemerkungen (auch bekannt als „Ermahnungen“ oder „Callouts“) sind nützlich, um sekundäre Informationen neben dem Hauptinhalt einer Seite anzuzeigen.
Starlight bietet eine eigene Markdown-Syntax für die Darstellung von Nebenbemerkungen. Nebenbemerkungs­blöcke werden durch ein Paar dreifacher Doppelpunkte `:::` gekennzeichnet, das den Inhalt umschließt, und können vom Typ `note`, `tip`, `caution` oder `danger` sein.
Du kannst alle anderen Markdown-Inhaltstypen innerhalb einer Nebenbemerkung verschachteln, allerdings eignen sich diese am besten für kurze und prägnante Inhaltsstücke.
### Nebenbemerkung `note` <a id="nebenbemerkung-note"></a>

```md
:::noteStarlight ist ein Toolkit für Dokumentations-Websites, das mit [Astro](https://astro.build/) erstellt wurde. Du kannst mit diesem Befehl beginnen:
``` shnpm create astro@latest -- --template starlight```
:::
```

### Benutzerdefinierte Nebenbemerkungs­titel <a id="benutzerdefinierte-nebenbemerkungstitel"></a>

Du kannst einen benutzerdefinierten Titel für die Nebenbemerkung in eckigen Klammern nach dem Typen angeben, z. B. `:::tip[Wusstest du schon?]`.
```md
:::tip[Wusstest du schon?]Astro hilft dir, schnellere Websites mit [„Inselarchitektur“](https://docs.astro.build/de/concepts/islands/) zu erstellen.:::
```

### Benutzerdefinierte Symbole für Nebenbemerkungen <a id="benutzerdefinierte-symbole-für-nebenbemerkungen"></a>

Du kannst ein benutzerdefiniertes Symbol für die Nebenbemerkungen in geschweiften Klammern nach dem Typ der Nebeninformation oder dem [benutzerdefinierten Titel](#benutzerdefinierte-nebenbemerkungstitel) angeben, z. B. `:::tip{icon="heart"}` oder `:::tip[Wusstest du schon?]{icon="heart"}`.
Der Name des Symbols muss dem Namen [eines der in Starlight integrierten Symbole](/de/reference/icons/#alle-symbole) entsprechen.
```md
:::tip{icon="heart"}Astro hilft dir, schnellere Websites mit [„Inselarchitektur“](https://docs.astro.build/de/concepts/islands/) zu erstellen.:::
```

### Weitere Typen <a id="weitere-typen"></a>

Vorsichts- und Gefahrenhinweise sind hilfreich, um die Aufmerksamkeit des Benutzers auf Details zu lenken, über die er stolpern könnte.
Wenn du diese häufig verwendest, kann das auch ein Zeichen dafür sein, dass die Sache, die du dokumentierst, von einem neuen Design profitieren könnte.
```md
:::cautionWenn du nicht sicher bist, ob du eine großartige Dokumentationswebsite willst, überlege es dir zweimal, bevor du [Starlight](/de/) verwendest.:::
:::dangerDeine Benutzer können dank hilfreicher Starlight-Funktionen produktiver sein und dein Produkt einfacher nutzen.
- Übersichtliche Navigation- Benutzer-konfigurierbares Farben-Theme- [i18n-Unterstützung](/de/guides/i18n/)
:::
```

## Blockzitate <a id="blockzitate"></a>

>
> Dies ist ein Blockzitat, das üblicherweise verwendet wird, wenn eine andere Person oder ein Dokument zitiert wird.
> Blockzitate werden durch ein `>` am Anfang jeder Zeile gekennzeichnet.

```md
> Dies ist ein Blockzitat, das üblicherweise verwendet wird, wenn eine andere Person oder ein Dokument zitiert wird.>> Blockzitate werden durch ein `>` am Anfang jeder Zeile gekennzeichnet.
```

## Codeblöcke <a id="codeblöcke"></a>

Ein Codeblock wird durch einen Block mit drei Backticks `` ``` `` am Anfang und Ende gekennzeichnet. Du kannst die verwendete Programmiersprache nach den ersten drei Backticks angeben.
```js
// JavaScript-Code mit Syntaxhervorhebung.var fun = function lang(l) {  dateformat.i18n = require('./lang/' + l);  return true;};
```

```md
``` js// JavaScript-Code mit Syntaxhervorhebung.var fun = function lang(l) {  dateformat.i18n = require('./lang/' + l);  return true;};```
```

### Expressive Code-Merkmale <a id="expressive-code-merkmale"></a>

Starlight verwendet [Expressive Code](https://expressive-code.com/), um die Formatierungs­möglichkeiten für Codeblöcke zu erweitern.
Die Textmarker und Fensterrahmen-Plugins von Expressive Code sind standardmäßig aktiviert.
Die Darstellung von Codeblöcken kann mit Starlights [`expressiveCode`-Konfigurations­option](/de/reference/configuration/#expressivecode) konfiguriert werden.
#### Textmarkierungen <a id="textmarkierungen"></a>

Du kannst bestimmte Zeilen oder Teile deiner Codeblöcke hervorheben, indem du [Expressive Code Textmarkierungen](https://expressive-code.com/key-features/text-markers/) in der ersten Zeile deines Codeblocks verwendest.
Verwende geschweifte Klammern (`{ }`), um ganze Zeilen hervorzuheben, und Anführungszeichen, um Textabschnitte zu markieren.
Es gibt drei Hervorhebungsstile: neutral, um auf den Code aufmerksam zu machen, grün, um eingefügten Code zu kennzeichnen, und rot, um gelöschten Code zu kennzeichnen.
Sowohl Text als auch ganze Zeilen können mit der Standardmarkierung oder in Kombination mit `ins=` und `del=` markiert werden, um die gewünschte Hervorhebung zu erzielen.
Expressive Code bietet mehrere Optionen zur Anpassung des visuellen Erscheinungsbildes deiner Codebeispiele.
Viele dieser Optionen können kombiniert werden, um sehr anschauliche Codebeispiele zu erstellen.
Bitte schaue dir die [Expressive Code Dokumentation](https://expressive-code.com/key-features/text-markers/#configuration) an, um dich über die umfangreichen Optionen zu informieren.
Einige der gebräuchlichsten Beispiele sind unten aufgeführt:
- [Markiere ganze Zeilen und Zeilenbereiche mit dem Marker `{ }`](https://expressive-code.com/key-features/text-markers/#marking-full-lines--line-ranges):

[Markdown/MDX](#tab-panel-0-0)[Markdoc](#tab-panel-0-1)`` ```js {2-3}function demo() {  // Diese Zeile (#2) und die nächste Zeile sind hervorgehoben  return 'Dies ist Zeile #3 dieses Ausschnittes';}``` ```` ```js {% meta="{2-3}" %}function demo() {  // Diese Zeile (#2) und die nächste Zeile sind hervorgehoben  return 'Dies ist Zeile #3 dieses Ausschnittes';}``` ``

```js
function demo() {  // Diese Zeile (#2) und die nächste Zeile sind hervorgehoben  return 'Dies ist Zeile #3 dieses Ausschnittes';}
```
- [Markieren von Textabschnitten mit der Markierung `" "` oder regulären Ausdrücken](https://expressive-code.com/key-features/text-markers/#marking-individual-text-inside-lines):

[Markdown/MDX](#tab-panel-1-0)[Markdoc](#tab-panel-1-1)`` ```js "einzelne Begriffe" /Auch.*unterstützt/// Auch einzelne Begriffe können hervorgehoben werdenfunction demo() {  return 'Auch reguläre Ausdrücke (RegEx) werden unterstützt';}``` ```` ```js {% meta="'einzelne Begriffe' /Auch.*unterstützt/" %}// Auch einzelne Begriffe können hervorgehoben werdenfunction demo() {  return 'Auch reguläre Ausdrücke (RegEx) werden unterstützt';}``` ``

```js
// Auch einzelne Begriffe können hervorgehoben werdenfunction demo() {  return 'Auch reguläre Ausdrücke (RegEx) werden unterstützt';}
```
- [Text oder Zeilen mit `ins` oder `del` als eingefügt oder gelöscht markieren](https://expressive-code.com/key-features/text-markers/#selecting-inline-marker-types-mark-ins-del):

[Markdown/MDX](#tab-panel-2-0)[Markdoc](#tab-panel-2-1)`` ```js "return true;" ins="eingefügte" del="gelöschte"function demo() {  console.log('Dies sind eingefügte und gelöschte Markertypen');  // Die return-Anweisung verwendet den Standard-Markierungstyp  return true;}``` ```` ```js {% meta="'return true;' ins='eingefügte' del='gelöschte'" %}function demo() {  console.log('Dies sind eingefügte und gelöschte Markertypen');  // Die return-Anweisung verwendet den Standard-Markierungstyp  return true;}``` ``

```js
function demo() {  console.log('Dies sind eingefügte und gelöschte Markertypen');  // Die return-Anweisung verwendet den Standard-Markierungstyp  return true;}
```
- [Kombiniere die Syntaxhervorhebung mit einer `diff`-ähnlichen Syntax](https://expressive-code.com/key-features/text-markers/#combining-syntax-highlighting-with-diff-like-syntax):

[Markdown/MDX](#tab-panel-3-0)[Markdoc](#tab-panel-3-1)`` ```diff lang="js"  function thisIsJavaScript() {    // Dieser gesamte Block wird als JavaScript hervorgehoben,    // und wir können ihm immer noch Diff-Markierungen hinzufügen!-   console.log('Zu entfernender alter Code')+   console.log('Neuer, glänzender Code!')  }``` ```` ```diff {% meta="lang='js'" %}  function thisIsJavaScript() {    // Dieser gesamte Block wird als JavaScript hervorgehoben,    // und wir können ihm immer noch Diff-Markierungen hinzufügen!-   console.log('Zu entfernender alter Code')+   console.log('Neuer, glänzender Code!')  }``` ``

```js
function thisIsJavaScript() {  // Dieser gesamte Block wird als JavaScript hervorgehoben,  // und wir können ihm immer noch Diff-Markierungen hinzufügen!  console.log('Zu entfernender alter Code')  console.log('Neuer, glänzender Code!')}
```

#### Rahmen und Titel <a id="rahmen-und-titel"></a>

Codeblöcke können innerhalb eines fensterähnlichen Rahmens dargestellt werden.
Ein Rahmen, der wie ein Terminalfenster aussieht, wird für Shell-Skriptsprachen (z. B. `bash` oder `sh`) verwendet.
Andere Sprachen werden in einem Rahmen im Stil eines Code-Editors angezeigt, wenn sie einen Titel enthalten.
Der optionale Titel eines Code-Blocks kann entweder mit einem `title="..."`-Attribut gesetzt werden, das den öffnenden Backticks und dem Sprachbezeichner des Code-Blocks folgt, oder mit einem Dateinamenkommentar in den ersten Zeilen des Codes.
- [Markdown/MDX](#tab-panel-4-0)[Markdoc](#tab-panel-4-1)`` ```js// meine-test-datei.jsconsole.log('Hallo Welt!');``` ```` ```js// meine-test-datei.jsconsole.log('Hallo Welt!');``` ``

*meine-test-datei.js*

```js
console.log('Hallo Welt!');
```
- [Hinzufügen eines Titels zu einem Terminalfenster](https://expressive-code.com/key-features/frames/#terminal-frames)

[Markdown/MDX](#tab-panel-5-0)[Markdoc](#tab-panel-5-1)`` ```bash title="Installieren von Abhängigkeiten…"npm install``` ```` ```bash {% title="Installieren von Abhängigkeiten…" %}npm install``` ``

*Installieren von Abhängigkeiten…*

```bash
npm install
```
- [Fensterrahmen mit `frame="none"` deaktivieren](https://expressive-code.com/key-features/frames/#overriding-frame-types)

[Markdown/MDX](#tab-panel-6-0)[Markdoc](#tab-panel-6-1)`` ```bash frame="none"echo "Dies wird trotz Verwendung der Bash-Sprache nicht als Terminal dargestellt"``` ```` ```bash {% frame="none" %}echo "Dies wird trotz Verwendung der Bash-Sprache nicht als Terminal dargestellt"``` ``

```bash
echo "Dies wird trotz Verwendung der Bash-Sprache nicht als Terminal dargestellt"
```

## Details <a id="details"></a>

Details (auch bekannt als „Aufklappbereiche“ oder „Akkordeons“) sind nützlich, um Inhalte zu verbergen, die nicht unmittelbar relevant sind.
Die Nutzer können auf eine kurze Zusammenfassung klicken, um den gesamten Inhalt zu sehen.
Verwende die Standard-HTML-Elemente [`<details>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/details) und [`<summary>`](https://developer.mozilla.org/en-US/docs/Web/HTML/Element/summary) in deinem Markdown-Inhalt, um einen Aufklappbereich zu erstellen.
Du kannst jede andere Markdown-Syntax innerhalb eines `<details>`-Elements verschachteln.
> **Wo und wann ist das Sternbild Andromeda am besten zu sehen?**

Das Sternbild [Andromeda](https://de.wikipedia.org/wiki/Andromeda_(Sternbild)) ist am Nachthimmel im Monat November in Breitengraden zwischen `+90°` und `−40°` am besten sichtbar.
```md
<details><summary>Wo und wann ist das Sternbild Andromeda am besten zu sehen?</summary>
Das Sternbild [Andromeda](<https://de.wikipedia.org/wiki/Andromeda_(Sternbild)>) ist am Nachthimmel im Monat November in Breitengraden zwischen `+90°` und `−40°` am besten sichtbar.
</details>
```

## Fußnoten <a id="fußnoten"></a>

[Fußnoten](https://www.markdownguide.org/extended-syntax/#footnotes) sind nützlich, um kurze Hinweise oder Erklärungen hinzuzufügen, ohne den Textfluss zu stören. Sie werden hochgestellt als nummerierte Links im Text angezeigt, die zu den entsprechenden Erläuterungen am Ende der Seite führen.
Erstelle eine Fußnote mit eckigen Klammern, einem Caret (auch bekannt als Zirkumflex oder Dach) und einer Nummer:
```md
Hier ist eine Fußnote[^1] mit nachfolgendem Referenztext.
[^1]: Meine Referenz.
```

## Andere allgemeine Markdown-Funktionen <a id="andere-allgemeine-markdown-funktionen"></a>

Starlight unterstützt alle anderen Markdown-Autorensyntaxen, wie Listen und Tabellen. Einen schnellen Überblick über alle Markdown-Syntaxelemente findest du im [Markdown Cheat Sheet von The Markdown Guide](https://www.markdownguide.org/cheat-sheet/).
## Erweiterte Markdown- und MDX-Konfiguration <a id="erweiterte-markdown--und-mdx-konfiguration"></a>

Starlight nutzt zum Rendern von Markdown- und MDX-Seiten Astros konfigurierbaren [Markdown-Prozessor](https://docs.astro.build/de/reference/configuration-reference/#markdownprocessor). Du kannst eine Unterstützung für eigene Syntax und Verhalten hinzufügen, indem du Plugins und Optionen an den konfigurierten Prozessor weiterreichst. Weitere Informationen findest du unter [„Markdown-Prozessor-Plugins“](https://docs.astro.build/de/guides/markdown-content/#markdown-processor-plugins) in der Astro-Dokumentation.
## Markdoc <a id="markdoc"></a>

Starlight unterstützt die Erstellung von Inhalten in Markdoc mithilfe der experimentellen [Astro Markdoc-Integration](https://docs.astro.build/de/guides/integrations-guide/markdoc/) und der Starlight-Markdoc-Voreinstellung.
### Erstelle ein neues Projekt mit Markdoc <a id="erstelle-ein-neues-projekt-mit-markdoc"></a>

Starte ein neues Starlight-Projekt mit vorkonfiguriertem Markdoc mit `create astro`:
<!-- tab: npm -->

```sh
npm create astro@latest -- --template starlight/markdoc
```
<!-- tab: pnpm -->

```sh
pnpm create astro --template starlight/markdoc
```
<!-- tab: Yarn -->

```sh
yarn create astro --template starlight/markdoc
```

### Markdoc zu einem bestehenden Projekt hinzufügen <a id="markdoc-zu-einem-bestehenden-projekt-hinzufügen"></a>

Wenn du bereits eine Starlight-Website hast und Markdoc hinzufügen möchtest, befolge diese Schritte.
1. Füge Astros Markdoc-Integration hinzu:
[npm](#tab-panel-8-0)[pnpm](#tab-panel-8-1)[Yarn](#tab-panel-8-2)`npx astro add markdoc``pnpm astro add markdoc``yarn astro add markdoc`
2. Installiere die Starlight-Markdoc-Voreinstellung:
[npm](#tab-panel-9-0)[pnpm](#tab-panel-9-1)[Yarn](#tab-panel-9-2)`npm install @astrojs/starlight-markdoc``pnpm add @astrojs/starlight-markdoc``yarn add @astrojs/starlight-markdoc`
3. Erstelle eine Markdoc-Konfigurationsdatei unter `markdoc.config.mjs` und verwende die Starlight-Markdoc-Voreinstellung:

```js
import { defineMarkdocConfig } from '@astrojs/markdoc/config';import starlightMarkdoc from '@astrojs/starlight-markdoc';
export default defineMarkdocConfig({  extends: [starlightMarkdoc()],});
```

Weitere Informationen zur Syntax und den Funktionen von Markdoc findest du in der [Markdoc-Dokumentation](https://markdoc.dev/docs/syntax) oder im [Astro Markdoc-Integrations­handbuch](https://docs.astro.build/de/guides/integrations-guide/markdoc/).
### Konfigurieren der Markdoc-Voreinstellung <a id="konfigurieren-der-markdoc-voreinstellung"></a>

Die Voreinstellung `starlightMarkdoc()` akzeptiert die folgenden Konfigurationsoptionen:
#### `headingLinks` <a id="headinglinks"></a>

**Typ:** `boolean`  

**Standard:** `true`
Legt fest, ob Überschriften mit einem anklickbaren Ankerlink dargestellt werden oder nicht.
Entspricht der Option [`markdown.headingLinks`](/de/reference/configuration/#markdown), die für Markdown- und MDX-Dateien gilt.
```js
export default defineMarkdocConfig({  // Deaktiviere die Standardunterstützung für Überschriften-Ankerlinks  extends: [starlightMarkdoc({ headingLinks: false })],});
```