---
title: Дерево файлов | Starlight
source_url: https://starlight.astro.build/ru/components/file-tree
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:31.634436Z'
content_hash: 9718cd4796752b720d6e4d5d8e8ce88f5ad7170ff99aa8ef869c808e254e560f
breadcrumbs: []
parent: null
order: 474
license: null
---

# Дерево файлов <a id="_top"></a>

Для отображения структуры каталога с иконками файлов и сворачиваемыми подкаталогами используйте компонент `<FileTree>`.
*Превью*

- astro.config.mjs — **важный** файл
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

## Импорт <a id="импорт"></a>

```tsx
import { FileTree } from '@astrojs/starlight/components';
```

## Использование <a id="использование"></a>

Отображайте дерево файлов с иконками файлов и сворачиваемыми подкаталогами с помощью компонента `<FileTree>`.
Укажите структуру ваших файлов и каталогов с помощью [неупорядоченного списка Markdown](https://www.markdownguide.org/basic-syntax/#unordered-lists) внутри `<FileTree>`.
Создайте подкаталог с помощью вложенного списка или добавьте `/` в конец элемента списка, чтобы отобразить его как каталог без определённого содержимого.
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
*Превью*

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

### Выделение элементов <a id="выделение-элементов"></a>

Выделите файл или каталог, сделав его имя жирным, например: `**README.md**`.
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
*Превью*

- 

> **src**

  - 

> **components**

    - **Header.astro**
    - Title.astro

### Добавление комментариев <a id="добавление-комментариев"></a>

Добавьте комментарий к файлу или каталогу с помощью дополнительного текста после имени.
В комментариях поддерживается встроенное форматирование Markdown, такое как полужирное и курсивное начертание.
<!-- tab: MDX -->

```javascript
import { FileTree } from '@astrojs/starlight/components';
<FileTree>
- src  - components    - Header.astro — **важный** файл    - Title.astro
</FileTree>
```
<!-- tab: Markdoc -->

```javascript
{% filetree %}- src  - components    - Header.astro — **важный** файл    - Title.astro{% /filetree %}
```
*Превью*

- 

> **src**

  - 

> **components**

    - Header.astro — **важный** файл
    - Title.astro

### Добавление заглушек <a id="добавление-заглушек"></a>

Добавьте заглушки файлов и каталогов, используя в качестве имени либо `...`, либо `_`.
Это может быть полезно для указания читателю, что папка должна содержать больше элементов, не указывая их все в явном виде.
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
*Превью*

- 

> **src**

  - 

> **components**

    - Header.astro
    - …

### Экранирование специальных символов <a id="экранирование-специальных-символов"></a>

Экранируйте специальные символы, такие как нижнее подчёркивание или пробелы в именах файлов, заключая имя файла в обратные кавычки.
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
*Превью*

- `__init__.py`
- `Hello world.txt`
- **`READ ME FIRST.md`**

## Параметры `<FileTree>` <a id="параметры-filetree"></a>

**Реализация:** [`FileTree.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/FileTree.astro)
Компонент `<FileTree>` не принимает никаких параметров.