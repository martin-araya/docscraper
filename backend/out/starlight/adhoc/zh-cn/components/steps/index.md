---
title: 步骤 | Starlight
source_url: https://starlight.astro.build/zh-cn/components/steps
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:02.852671Z'
content_hash: 4beb1e7737ad79bd7620f07e6dd9955187d3419c530b83688fe226552c236698
breadcrumbs: []
parent: null
order: 586
license: null
---

# 步骤 <a id="_top"></a>

要设置任务编号列表的样式以创建分步指南，请使用 `<Steps>` 组件。
*预览*

1. 创建一个新的 Starlight 项目：
[npm](#tab-panel-0-0)[pnpm](#tab-panel-0-1)[Yarn](#tab-panel-0-2)`npm create astro@latest -- --template starlight``pnpm create astro --template starlight``yarn create astro --template starlight`
2. 编写你的第一个文档页面。

## 导入 <a id="导入"></a>

```tsx
import { Steps } from '@astrojs/starlight/components';
```

## 用法 <a id="用法"></a>

使用 `<Steps>` 组件来设置任务编号列表的样式。
这对于需要清楚地显示出有关每个步骤的、更复杂的分步指南来说，非常有用。
用 `<Steps>` 将标准的 Markdown 有序列表包裹起来。
所有常用的 Markdown 语法都适用于 `<Steps>`。
<!-- tab: MDX -->

```javascript
import { Steps } from '@astrojs/starlight/components';
<Steps>
1. 将组件导入到 MDX 文件中：
   ``` js   import { Steps } from '@astrojs/starlight/components';   ```
2. 用 `<Steps>` 将你的有序列表包裹起来。
</Steps>
```
<!-- tab: Markdoc -->

```javascript
{% steps %}
1. 将组件导入到 MDX 文件中：
   ``` js   import { Steps } from '@astrojs/starlight/components';   ```
2. 用 `<Steps>` 将你的有序列表包裹起来。
{% /steps %}
```
*预览*

1. 将组件导入到 MDX 文件中：

```js
import { Steps } from '@astrojs/starlight/components';
```
2. 用 `<Steps>` 将你的有序列表包裹起来。

## `<Steps>` 的属性 <a id="steps-的属性"></a>

**实现：** [`Steps.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Steps.astro)
`<Steps>` 组件不接受任何 props。