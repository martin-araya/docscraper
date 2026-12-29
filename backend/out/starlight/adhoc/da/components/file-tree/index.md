---
title: File Tree | Starlight
source_url: https://starlight.astro.build/da/components/file-tree
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:20.635934Z'
content_hash: 5bc2bc6677957348e12bd074ddfdf962fa51a361c6feb2e7fbd7224c9b4b1086
breadcrumbs: []
parent: null
order: 19
license: null
---

# File Tree <a id="_top"></a>

Dette indhold er ikke tilgængeligt i dit sprog endnu.
To display the structure of a directory with file icons and collapsible sub-directories, use the `<FileTree>` component.
*Preview*

- astro.config.mjs an **important** file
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

## Usage <a id="usage"></a>

Display a file tree with file icons and collapsible sub-directories using the `<FileTree>` component.
Specify the structure of your files and directories with an [unordered Markdown list](https://www.markdownguide.org/basic-syntax/#unordered-lists) inside `<FileTree>`.
Create a sub-directory using a nested list or add a `/` to the end of a list item to render it as a directory without specific content.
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
*Preview*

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

### Highlight entries <a id="highlight-entries"></a>

Make a file or directory stand out by making its name bold, e.g. `**README.md**`.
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
*Preview*

- 

> **src**

  - 

> **components**

    - **Header.astro**
    - Title.astro

### Add comments <a id="add-comments"></a>

Add a comment to a file or directory by adding more text after the name.
Inline Markdown formatting such as bold and italics is supported in comments.
<!-- tab: MDX -->

```javascript
import { FileTree } from '@astrojs/starlight/components';
<FileTree>
- src  - components    - Header.astro an **important** file    - Title.astro
</FileTree>
```
<!-- tab: Markdoc -->

```javascript
{% filetree %}- src  - components    - Header.astro an **important** file    - Title.astro{% /filetree %}
```
*Preview*

- 

> **src**

  - 

> **components**

    - Header.astro an **important** file
    - Title.astro

### Add placeholders <a id="add-placeholders"></a>

Add placeholder files and directories by using either `...` or `…` as the name.
This can be useful to indicate to a reader that a folder is expected to contain more items without specifying them all explicitly.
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
*Preview*

- 

> **src**

  - 

> **components**

    - Header.astro
    - …

### Escape special characters <a id="escape-special-characters"></a>

Escape special characters such as underscores or spaces in filenames by wrapping the filename in code backticks.
<!-- tab: MDX -->

```javascript
import { FileTree } from '@astrojs/starlight/components';
<FileTree>
- `__init__.py`- `Hello world.txt`- **`READ ME FIRST.md`**
</FileTree>
```
<!-- tab: Markdoc -->

```javascript
{% filetree %}- `__init__.py`- `Hello world.txt`- **`READ ME FIRST.md`**{% /filetree %}
```
*Preview*

- `__init__.py`
- `Hello world.txt`
- **`READ ME FIRST.md`**

## `<FileTree>` Props <a id="filetree-props"></a>

**Implementation:** [`FileTree.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/FileTree.astro)
The `<FileTree>` component does not accept any props.