---
title: 코드 | Starlight
source_url: https://starlight.astro.build/ko/components/code
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:31.356636Z'
content_hash: dea08532566f51794497e62b0213600d5fb048993ae03e4106b0c7c3b92962d7
breadcrumbs: []
parent: null
order: 354
license: null
---

# 코드 <a id="_top"></a>

`<Code>` 컴포넌트는 구문이 강조 표시된 코드를 렌더링합니다.
예를 들어 파일, 데이터베이스, API와 같은 외부 소스에서 가져온 데이터를 렌더링할 때와 같이 [Markdown 코드 블록](/ko/guides/authoring-content/#%EC%BD%94%EB%93%9C-%EB%B8%94%EB%A1%9D)을 사용할 수 없을 때 유용합니다.
*미리보기*

*example.md*

```md
## 환영합니다
**우주에서** 하는 인사!
```

## 가져오기 <a id="가져오기"></a>

```tsx
import { Code } from '@astrojs/starlight/components';
```

## 사용 <a id="사용"></a>

외부 소스에서 가져온 코드를 표시할 때와 같은 상황에서 구문이 강조된 코드를 렌더링하려면 `<Code>` 컴포넌트를 사용합니다.
[Expressive Code “Code 컴포넌트” 문서](https://expressive-code.com/key-features/code-component/)에서 `<Code>` 컴포넌트 사용 방법과 사용 가능한 속성 목록에 대한 자세한 내용을 확인할 수 있습니다.
<!-- tab: MDX -->

```javascript
import { Code } from '@astrojs/starlight/components';
export const exampleCode = `console.log('이는 파일이나 CMS에서 올 수 있습니다!');`;export const fileName = 'example.js';export const highlights = ['파일', 'CMS'];
<Code code={exampleCode} lang="js" title={fileName} mark={highlights} />
```
<!-- tab: Markdoc -->

```javascript
{% code   code="console.log('이는 파일이나 CMS에서 올 수 있습니다!');"   lang="js"   title="example.js"   meta="'파일' 'CMS'" /%}
```
*미리보기*

*example.js*

```js
console.log('이는 파일이나 CMS에서 올 수 있습니다!');
```

### 가져온 코드 표시 <a id="가져온-코드-표시"></a>

MDX 파일 및 Astro 컴포넌트에서 [Vite의 `?raw` 가져오기 접미사](https://ko.vite.dev/guide/assets#importing-asset-as-string)를 사용하여 코드 파일을 문자열로 가져옵니다.
그런 다음 이 가져온 문자열을 `<Code>` 컴포넌트에 전달하여 페이지에 포함할 수 있습니다.
*src/content/docs/example.mdx*

```javascript
import { Code } from '@astrojs/starlight/components';import importedCode from '/tsconfig.json?raw';
<Code code={importedCode} lang="json" title="tsconfig.json" />
```
*미리보기*

*tsconfig.json*

```json
{  "extends": "astro/tsconfigs/strict",  "include": [".astro/types.d.ts", "**/*"],  "exclude": ["dist"]}
```

## `<Code>` 속성 <a id="code-속성"></a>

**구현:** [`Code.astro`](https://github.com/expressive-code/expressive-code/blob/main/packages/astro-expressive-code/components/Code.astro)
`<Code>` 컴포넌트는 [Expressive Code “Code 컴포넌트” 문서](https://expressive-code.com/key-features/code-component/#available-props)에 문서화된 모든 속성을 허용합니다.