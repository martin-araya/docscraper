---
title: Code | Starlight
source_url: https://starlight.astro.build/de/components/code
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:02.164690Z'
content_hash: a551a4ca6075ec93a505d27ddc98aff213544fe273ba57c2181a3441804ccb23
breadcrumbs: []
parent: null
order: 54
license: null
---

# Code <a id="_top"></a>

Die `<Code>`-Komponente gibt syntaktisch hervorgehobenen Code wieder.
Sie ist nützlich, wenn die Verwendung eines [Markdown-Codeblocks](/de/guides/authoring-content/#codebl%C3%B6cke) nicht möglich ist, zum Beispiel, um Daten aus externen Quellen wie Dateien, Datenbanken oder APIs darzustellen.
*Vorschau*

*example.md*

```md
## Willkommen
Hallo aus dem **Weltraum**!
```

## Import <a id="import"></a>

```tsx
import { Code } from '@astrojs/starlight/components';
```

## Verwendung <a id="verwendung"></a>

Verwende die `<Code>`-Komponente, um Code mit hervorgehobener Syntax darzustellen, z. B. bei der Anzeige von Code aus externen Quellen.
Siehe die [Dokumentation zur „Code Komponente“ von Expressive Code (EN)](https://expressive-code.com/key-features/code-component/) für alle Details zur Verwendung der `<Code>`-Komponente und die Liste der verfügbaren Eigenschaften.
<!-- tab: MDX -->

```javascript
import { Code } from '@astrojs/starlight/components';
export const exampleCode = `console.log('Dies könnte aus einer Datei oder einem CMS stammen!');`;export const fileName = 'example.js';export const highlights = ['Datei', 'CMS'];
<Code code={exampleCode} lang="js" title={fileName} mark={highlights} />
```
<!-- tab: Markdoc -->

```javascript
{% code   code="console.log('Dies könnte aus einer Datei oder einem CMS stammen!');"   lang="js"   title="example.js"   meta="'Datei' 'CMS'" /%}
```
*Vorschau*

*example.js*

```js
console.log('Dies könnte aus einer Datei oder einem CMS stammen!');
```

### Importierten Code anzeigen <a id="importierten-code-anzeigen"></a>

Verwende in MDX-Dateien und Astro-Komponenten [Vites Importsuffix `?raw`](https://de.vite.dev/guide/assets#importieren-von-assets-als-zeichenfolge), um jede Codedatei als Zeichenfolge zu importieren.
Du kannst diese importierte Zeichenfolge dann an die `<Code>`-Komponente übergeben, um sie auf deiner Seite einzubinden.
*src/content/docs/example.mdx*

```javascript
import { Code } from '@astrojs/starlight/components';import importedCode from '/tsconfig.json?raw';
<Code code={importedCode} lang="json" title="tsconfig.json" />
```
*Vorschau*

*tsconfig.json*

```json
{  "extends": "astro/tsconfigs/strict",  "include": [".astro/types.d.ts", "**/*"],  "exclude": ["dist"]}
```

## `<Code>`-Eigenschaften <a id="code-eigenschaften"></a>

**Implementation:** [`Code.astro`](https://github.com/expressive-code/expressive-code/blob/main/packages/astro-expressive-code/components/Code.astro)
Die `<Code>`-Komponente akzeptiert alle in der [Dokumentation zur „Code Komponente“ von Expressive Code (EN)](https://expressive-code.com/key-features/code-component/#available-props) dokumentierten Eigenschaften.