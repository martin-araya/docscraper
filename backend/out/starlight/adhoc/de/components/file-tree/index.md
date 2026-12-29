---
title: Verzeichnisbaum | Starlight
source_url: https://starlight.astro.build/de/components/file-tree
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:05.578627Z'
content_hash: b0a0f4f9dd1a814946443b21fc12409efcfc699a399f5e10c92bf083bcd4ea29
breadcrumbs: []
parent: null
order: 55
license: null
---

# Verzeichnisbaum <a id="_top"></a>

Um die Struktur eines Verzeichnisses mit Dateisymbolen und einklappbaren Unterverzeichnissen anzuzeigen, verwende die `<FileTree>`-Komponente.
*Vorschau*

- astro.config.mjs eine **wichtige** Datei
- package.json
- README.md
- 

> **src**

  - 

> **components**

    - **Header.astro**
  - …
- 

> **pages/**

  - …

## Import <a id="import"></a>

```tsx
import { FileTree } from '@astrojs/starlight/components';
```

## Verwendung <a id="verwendung"></a>

Zeige einen Dateibaum mit Dateisymbolen und zusammenklappbaren Unterverzeichnissen unter Verwendung der `<FileTree>`-Komponente an.
Gib die Struktur deiner Dateien und Verzeichnisse mit einer [ungeordneten Markdown-Liste](https://www.markdownguide.org/basic-syntax/#unordered-lists) innerhalb von `<FileTree>` an.
Erstelle ein Unterverzeichnis mit einer verschachtelten Liste oder füge ein `/` am Ende eines Listenelements hinzu, um es als Verzeichnis ohne spezifischen Inhalt darzustellen.
<!-- tab: MDX -->

```javascript
import { FileTree } from '@astrojs/starlight/components';
<FileTree>
- astro.config.mjs- package.json- src  - components    - Header.astro    - Title.astro  - pages/
</FileTree>
```
<!-- tab: Markdoc -->

```javascript
{% filetree %}- astro.config.mjs- package.json- src  - components    - Header.astro    - Title.astro  - pages/{% /filetree %}
```
*Vorschau*

- astro.config.mjs
- package.json
- 

> **src**

  - 

> **components**

    - Header.astro
    - Title.astro
  - 

> **pages/**

    - …

### Einträge hervorheben <a id="einträge-hervorheben"></a>

Hebe eine Datei oder ein Verzeichnis hervor, indem du seinen Namen fett druckst, z. B. `**README.md**`.
<!-- tab: MDX -->

```javascript
import { FileTree } from '@astrojs/starlight/components';
<FileTree>
- src  - components    - **Header.astro**    - Title.astro
</FileTree>
```
<!-- tab: Markdoc -->

```javascript
{% filetree %}- src  - components    - **Header.astro**    - Title.astro{% /filetree %}
```
*Vorschau*

- 

> **src**

  - 

> **components**

    - **Header.astro**
    - Title.astro

### Kommentare hinzufügen <a id="kommentare-hinzufügen"></a>

Füge einen Kommentar zu einer Datei oder einem Verzeichnis hinzu, indem du nach dem Namen weiteren Text hinzufügst.
Inline-Markdown-Formatierung wie Fett- und Kursivdruck wird in Kommentaren unterstützt.
<!-- tab: MDX -->

```javascript
import { FileTree } from '@astrojs/starlight/components';
<FileTree>
- src  - components    - Header.astro eine **wichtige** Datei    - Title.astro
</FileTree>
```
<!-- tab: Markdoc -->

```javascript
{% filetree %}- src  - components    - Header.astro eine **wichtige** Datei    - Title.astro{% /filetree %}
```
*Vorschau*

- 

> **src**

  - 

> **components**

    - Header.astro eine **wichtige** Datei
    - Title.astro

### Platzhalter hinzufügen <a id="platzhalter-hinzufügen"></a>

Füge Platzhalterdateien und Verzeichnisse hinzu, indem du entweder `...` oder `…` als Namen verwendest.
Dies kann nützlich sein, um einem Leser zu zeigen, dass ein Ordner mehr Elemente enthalten soll, ohne sie alle explizit anzugeben.
<!-- tab: MDX -->

```javascript
import { FileTree } from '@astrojs/starlight/components';
<FileTree>
- src  - components    - Header.astro    - …
</FileTree>
```
<!-- tab: Markdoc -->

```javascript
{% filetree %}- src  - components    - Header.astro    - …{% /filetree %}
```
*Vorschau*

- 

> **src**

  - 

> **components**

    - Header.astro
    - …

### Sonderzeichen umgehen <a id="sonderzeichen-umgehen"></a>

Sichere Sonderzeichen wie Unterstriche oder Leerzeichen in Dateinamen, indem du den Dateinamen in Code-Backticks einschließt.
<!-- tab: MDX -->

```javascript
import { FileTree } from '@astrojs/starlight/components';
<FileTree>
- `__init__.py`- `Hallo Welt.txt`- **`LIES MICH ZUERST.md`**
</FileTree>
```
<!-- tab: Markdoc -->

```javascript
{% filetree %}- `__init__.py`- `Hallo Welt.txt`- **`LIES MICH ZUERST.md`**{% /filetree %}
```
*Vorschau*

- `__init__.py`
- `Hallo Welt.txt`
- **`LIES MICH ZUERST.md`**

## `<FileTree>`-Eigenschaften <a id="filetree-eigenschaften"></a>

**Implementation:** [`FileTree.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/FileTree.astro)
Die `<FileTree>`-Komponente akzeptiert keine Eigenschaften.