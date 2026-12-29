---
title: 卡片网格 | Starlight
source_url: https://starlight.astro.build/zh-cn/components/card-grids
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:56.529083Z'
content_hash: 814e2dc6c2320afcf22031aee16e033b9b9e93c69e8fd4ea5a6d81a59f5ce6cd
breadcrumbs: []
parent: null
order: 579
license: null
---

# 卡片网格 <a id="_top"></a>

要将多个 [`<Card>`](/zh-cn/components/cards/) 或 [`<LinkCard>`](/zh-cn/components/link-cards/) 组件包装在网格中，请使用 `<CardGrid>` 组件。
*预览*

星星
天狼星，织女星，参宿四
卫星
木卫一，木卫二，木卫三
## 导入 <a id="导入"></a>

```tsx
import { CardGrid } from '@astrojs/starlight/components';
```

## 用法 <a id="用法"></a>

### 分组卡片 <a id="分组卡片"></a>

当有足够大的空间时，可以使用 `<CardGrid>` 组件对卡片进行分组，并排显示多个 [`<Card>`](/zh-cn/components/cards/) 组件。
<!-- tab: MDX -->

```javascript
import { Card, CardGrid } from '@astrojs/starlight/components';
<CardGrid>  <Card title="试试这个" icon="open-book">    一些你想着重展示的有趣内容。  </Card>  <Card title="其他功能" icon="information">    更多你想分享的信息。  </Card></CardGrid>
```
<!-- tab: Markdoc -->

```javascript
{% cardgrid %}{% card title="试试这个" icon="open-book" %}一些你想着重展示的有趣内容。{% /card %}
{% card title="其他功能" icon="information" %}更多你想分享的信息。{% /card %}{% /cardgrid %}
```
*预览*

试试这个
一些你想着重展示的有趣内容。
其他功能
更多你想分享的信息。
### 分组链接卡片 <a id="分组链接卡片"></a>

当有足够大的空间时，可以使用 `<CardGrid>` 组件对链接卡片进行分组，并排显示多个 [`<LinkCard>`](/zh-cn/components/link-cards/) 组件。
<!-- tab: MDX -->

```javascript
import { LinkCard, CardGrid } from '@astrojs/starlight/components';
<CardGrid>  <LinkCard title="Markdown 创作" href="/zh-cn/guides/authoring-content/" />  <LinkCard title="组件" href="/zh-cn/components/using-components/" /></CardGrid>
```
<!-- tab: Markdoc -->

```javascript
{% cardgrid %}{% linkcard title="Markdown 创作" href="/zh-cn/guides/authoring-content/" /%}
{% linkcard title="组件" href="/zh-cn/components/using-components/" /%}{% /cardgrid %}
```
*预览*
[Markdown 创作](/zh-cn/guides/authoring-content/)
[组件](/zh-cn/components/using-components/)

### 交错卡片 <a id="交错卡片"></a>

通过向 `<CardGrid>` 组件添加 [`stagger`](#stagger) 属性，使网格的第二列卡片向着垂直方向移动，从而增添视觉趣味。
该属性在主页上非常有用，可用于展示项目的核心功能。
<!-- tab: MDX -->

```javascript
import { Card, CardGrid } from '@astrojs/starlight/components';
<CardGrid stagger>  <Card title="试试这个" icon="open-book">    一些你想着重展示的有趣内容。  </Card>  <Card title="其他功能" icon="information">    更多你想分享的信息。  </Card></CardGrid>
```
<!-- tab: Markdoc -->

```javascript
{% cardgrid stagger=true %}{% card title="试试这个" icon="open-book" %}一些你想着重展示的有趣内容。{% /card %}
{% card title="其他功能" icon="information" %}更多你想分享的信息。{% /card %}{% /cardgrid %}
```
*预览*

试试这个
一些你想着重展示的有趣内容。
其他功能
更多你想分享的信息。
## `<CardGrid>` 的属性 <a id="cardgrid-的属性"></a>

**实现：** [`CardGrid.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/CardGrid.astro)
`<CardGrid>` 组件接受以下属性：
### `stagger` <a id="stagger"></a>

**类型：** `boolean`
定义是否在网格中交错卡片。