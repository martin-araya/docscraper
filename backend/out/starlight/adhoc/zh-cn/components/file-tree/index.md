---
title: 文件树 | Starlight
source_url: https://starlight.astro.build/zh-cn/components/file-tree
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:13.209436Z'
content_hash: 9b68da541f2c9d77d61bba4523b50261a6074f74185edb1d84a638f78d3857d9
breadcrumbs: []
parent: null
order: 582
license: null
---

# 文件树 <a id="_top"></a>

要显示带有文件图标和可折叠子目录的目录结构，请使用 `<FileTree>` 组件。
*预览*

- astro.config.mjs 一个 **重要** 文件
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

## 导入 <a id="导入"></a>

```tsx
import { FileTree } from '@astrojs/starlight/components';
```

## 用法 <a id="用法"></a>

使用 `<FileTree>` 组件可以显示带有文件图标和可折叠子目录的文件树。
使用 `<FileTree>` 内的 [无序 Markdown 列表](https://www.markdownguide.org/basic-syntax/#unordered-lists) 来指定文件和目录的结构。
使用嵌套列表可以创建子目录，或在列表项末尾添加 `/` 以将其渲染为没有特定内容的目录。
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
*预览*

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

### 高亮显示条目 <a id="高亮显示条目"></a>

通过将文件或目录的名称加粗，来使文件或目录从中脱颖而出，例如 `**README.md**`。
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
*预览*

- 

> **src**

  - 

> **components**

    - **Header.astro**
    - Title.astro

### 添加注释 <a id="添加注释"></a>

通过在名称后添加更多文本来向文件或目录添加注释。
注释中支持内联 Markdown 格式，例如粗体和斜体。
<!-- tab: MDX -->

```javascript
import { FileTree } from '@astrojs/starlight/components';
<FileTree>
- src  - components    - Header.astro 一个 **重要** 文件    - Title.astro
</FileTree>
```
<!-- tab: Markdoc -->

```javascript
{% filetree %}- src  - components    - Header.astro 一个 **重要** 文件    - Title.astro{% /filetree %}
```
*预览*

- 

> **src**

  - 

> **components**

    - Header.astro 一个 **重要** 文件
    - Title.astro

### 添加占位符 <a id="添加占位符"></a>

将 `...` 或 `…` 作为名称来添加占位符文件和目录。
这可用于向读者指示文件夹应包含更多项目，而无需明确指定所有项目。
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
*预览*

- 

> **src**

  - 

> **components**

    - Header.astro
    - …

### 转义特殊字符 <a id="转义特殊字符"></a>

通过用代码反引号包裹文件名，可以转义文件名中的特殊字符，例如下划线或空格。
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
*预览*

- `__init__.py`
- `Hello world.txt`
- **`READ ME FIRST.md`**

## `<FileTree>` 的属性 <a id="filetree-的属性"></a>

**实现：** [`FileTree.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/FileTree.astro)
`<FileTree>` 组件不接受任何 props。