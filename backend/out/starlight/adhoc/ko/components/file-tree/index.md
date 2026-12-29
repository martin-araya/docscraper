---
title: 파일 트리 | Starlight
source_url: https://starlight.astro.build/ko/components/file-tree
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:48.137214Z'
content_hash: bd6b9bb8f656520d4d3e9e90a90b16c8f6185e74e8ebf9b69ee7ec3c308931c4
breadcrumbs: []
parent: null
order: 355
license: null
---

# 파일 트리 <a id="_top"></a>

파일 아이콘과 접을 수 있는 하위 디렉터리가 있는 디렉터리의 구조를 표시하려면 `<FileTree>` 컴포넌트를 사용하세요.
*미리보기*

- astro.config.mjs **중요** 파일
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

## 가져오기 <a id="가져오기"></a>

```tsx
import { FileTree } from '@astrojs/starlight/components';
```

## 사용 <a id="사용"></a>

`<FileTree>` 컴포넌트를 사용하여 파일 아이콘과 접을 수 있는 하위 디렉터리가 있는 파일 트리를 표시합니다.
`<FileTree>`에서 [순서가 지정되지 않은 Markdown 목록](https://www.markdownguide.org/basic-syntax/#unordered-lists)을 사용하여 파일 및 디렉터리의 구조를 지정하세요.
중첩된 목록을 사용하여 하위 디렉터리를 생성하거나 목록 항목 끝에 `/`를 추가하여 특정 내용이 없는 디렉터리로 렌더링합니다.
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
*미리보기*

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

### 항목 강조 표시 <a id="항목-강조-표시"></a>

파일이나 디렉터리의 이름을 굵은 글씨로 만들어 눈에 띄게 만드세요 (예: `**README.md**`).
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
*미리보기*

- 

> **src**

  - 

> **components**

    - **Header.astro**
    - Title.astro

### 주석 추가 <a id="주석-추가"></a>

이름 뒤에 텍스트를 더 추가하여 파일이나 디렉터리에 주석을 추가합니다.
주석에서 굵게 및 기울임꼴과 같은 인라인 Markdown 서식이 지원됩니다.
<!-- tab: MDX -->

```javascript
import { FileTree } from '@astrojs/starlight/components';
<FileTree>
- src  - components    - Header.astro **중요** 파일    - Title.astro
</FileTree>
```
<!-- tab: Markdoc -->

```javascript
{% filetree %}- src  - components    - Header.astro **중요** 파일    - Title.astro{% /filetree %}
```
*미리보기*

- 

> **src**

  - 

> **components**

    - Header.astro **중요** 파일
    - Title.astro

### 자리 표시자 추가 <a id="자리-표시자-추가"></a>

`...` 또는 `…`을 이름으로 사용하여 자리 표시자 파일과 디렉터리를 추가합니다.
이는 폴더에 더 많은 항목이 포함될 수 있음을 모든 항목을 일일이 명시하지 않고도 독자에게 알려주는 데 유용할 수 있습니다.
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
*미리보기*

- 

> **src**

  - 

> **components**

    - Header.astro
    - …

### 특수 문자 이스케이프 <a id="특수-문자-이스케이프"></a>

파일 이름에 밑줄 또는 공백과 같은 특수 문자가 포함된 경우, 파일 이름을 코드 백틱으로 감싸서 이스케이프하세요.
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
*미리보기*

- `__init__.py`
- `Hello world.txt`
- **`READ ME FIRST.md`**

## `<FileTree>` 속성 <a id="filetree-속성"></a>

**구현:** [`FileTree.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/FileTree.astro)
`<FileTree>` 컴포넌트는 어떤 속성도 허용하지 않습니다.