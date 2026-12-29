---
title: 代码 | Starlight
source_url: https://starlight.astro.build/zh-cn/components/code
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:58.509878Z'
content_hash: ab8ebb844b29490b93ce7f54e3c9ba984e283b46a0d82fc7b7dc800d05ac12ed
breadcrumbs: []
parent: null
order: 581
license: null
---

# 代码 <a id="_top"></a>

`<Code>` 组件可以渲染出语法高亮的代码。
当无法使用 [Markdown 代码块](/zh-cn/guides/authoring-content/#%E4%BB%A3%E7%A0%81%E5%9D%97) 时，它非常有用，例如，渲染来自文件、数据库或 API 等外部源的数据。
*预览*

*example.md*

```md
## 欢迎
来自 **宇宙** 的问候！
```

## 导入 <a id="导入"></a>

```tsx
import { Code } from '@astrojs/starlight/components';
```

## 用法 <a id="用法"></a>

使用 `<Code>` 组件的渲染能将代码语法高亮，例如在展示从外部源获取的代码时。
有关如何使用 `<Code>` 组件和可用属性的完整列表信息，请参阅 [Expressive Code “代码组件” 文档](https://expressive-code.com/key-features/code-component/)。
<!-- tab: MDX -->

```javascript
import { Code } from '@astrojs/starlight/components';
export const exampleCode = `console.log('这可能来自文件或 CMS！');`;export const fileName = 'example.js';export const highlights = ['文件', 'CMS'];
<Code code={exampleCode} lang="js" title={fileName} mark={highlights} />
```
<!-- tab: Markdoc -->

```javascript
{% code   code="console.log('这可能来自文件或 CMS！');"   lang="js"   title="example.js"   meta="'文件' 'CMS'" /%}
```
*预览*

*example.js*

```js
console.log('这可能来自文件或 CMS！');
```

### 显示导入的代码 <a id="显示导入的代码"></a>

在 MDX 文件和 Astro 组件中，使用 [Vite 的 `?raw` 导入后缀](https://cn.vite.dev/guide/assets#importing-asset-as-string) 将任何代码文件作为字符串导入。
然后，你可以将此导入的字符串传递给 `<Code>` 组件，以将其包含在你的页面上。
*src/content/docs/example.mdx*

```javascript
import { Code } from '@astrojs/starlight/components';import importedCode from '/tsconfig.json?raw';
<Code code={importedCode} lang="json" title="tsconfig.json" />
```
*预览*

*tsconfig.json*

```json
{  "extends": "astro/tsconfigs/strict",  "include": [".astro/types.d.ts", "**/*"],  "exclude": ["dist"]}
```

## `<Code>` 的属性 <a id="code-的属性"></a>

**实现：** [`Code.astro`](https://github.com/expressive-code/expressive-code/blob/main/packages/astro-expressive-code/components/Code.astro)
`<Code>` 组件接受 [Expressive Code “Code Component” 文档](https://expressive-code.com/key-features/code-component/#available-props) 中记录的所有 props。