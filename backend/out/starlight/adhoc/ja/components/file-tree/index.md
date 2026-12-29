---
title: ファイルツリー | Starlight
source_url: https://starlight.astro.build/ja/components/file-tree
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:01.407383Z'
content_hash: a6a4af793a067d7caa50b37ae80c12b2e746fb734d5dac5b670b598f41f992cb
breadcrumbs: []
parent: null
order: 319
license: null
---

# ファイルツリー <a id="_top"></a>

ファイルアイコンや折りたたみ可能なサブディレクトリを使ってディレクトリ構造を表示するには、`<FileTree>`コンポーネントを使用します。
*プレビュー*

- astro.config.mjs **重要な**ファイル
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

## インポート <a id="インポート"></a>

```tsx
import { FileTree } from '@astrojs/starlight/components';
```

## 使用方法 <a id="使用方法"></a>

`<FileTree>`コンポーネントを使用して、ファイルアイコンや折りたたみ可能なサブディレクトリを含むファイルツリーを表示します。
ファイルやディレクトリの構造を指定するには、[Markdownの箇条書きリスト](https://www.markdownguide.org/basic-syntax/#unordered-lists)を`<FileTree>`の内部で使用します。サブディレクトリを作成するには、ネストしたリストを作成するか、リスト項目の末尾に `/` を追加して、特定の内容を持たないディレクトリとして表示します。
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
*プレビュー*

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

### エントリを強調表示する <a id="エントリを強調表示する"></a>

ファイルやディレクトリの名前を太字にして目立たせることができます。例: `**README.md**`。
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
*プレビュー*

- 

> **src**

  - 

> **components**

    - **Header.astro**
    - Title.astro

### コメントを追加する <a id="コメントを追加する"></a>

ファイルやディレクトリにコメントを追加するには、名前の後にテキストを追加します。コメントには、太字や斜体などのMarkdownのインライン形式がサポートされています。
<!-- tab: MDX -->

```javascript
import { FileTree } from '@astrojs/starlight/components';
<FileTree>
- src  - components    - Header.astro **重要な**ファイル    - Title.astro
</FileTree>
```
<!-- tab: Markdoc -->

```javascript
{% filetree %}- src  - components    - Header.astro **重要な**ファイル    - Title.astro{% /filetree %}
```
*プレビュー*

- 

> **src**

  - 

> **components**

    - Header.astro **重要な**ファイル
    - Title.astro

### プレースホルダーを追加する <a id="プレースホルダーを追加する"></a>

`...`または`…`を名前として使用することで、プレースホルダーファイルやディレクトリを追加できます。これは、フォルダがさらに多くのアイテムを含むことが期待されていることを読者に示しながら、それらをすべて明示的に指定する必要がない場合に便利です。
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
*プレビュー*

- 

> **src**

  - 

> **components**

    - Header.astro
    - …

### 特殊文字をエスケープする <a id="特殊文字をエスケープする"></a>

ファイル名にアンダースコアやスペースなどの特殊文字が含まれる場合は、ファイル名をバッククォートで囲んでエスケープしてください。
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
*プレビュー*

- `__init__.py`
- `Hello world.txt`
- **`READ ME FIRST.md`**

## `<FileTree>` プロパティ <a id="filetree-プロパティ"></a>

**実装:** [`FileTree.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/FileTree.astro)
`<FileTree>`コンポーネントはプロパティを受け付けません。