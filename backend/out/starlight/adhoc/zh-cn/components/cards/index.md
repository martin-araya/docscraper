---
title: 卡片 | Starlight
source_url: https://starlight.astro.build/zh-cn/components/cards
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:52.210507Z'
content_hash: 367a1893c2a22e6981bd4105470de6fd7c555804cfdf52871a59deea856e7698
breadcrumbs: []
parent: null
order: 580
license: null
---

# 卡片 <a id="_top"></a>

要在框中显示与 Starlight 样式匹配的内容，请使用 `<Card>` 组件。
*预览*

卫星
木卫一，木卫二，木卫三
## 导入 <a id="导入"></a>

```tsx
import { Card } from '@astrojs/starlight/components';
```

## 用法 <a id="用法"></a>

使用 `<Card>` 组件来显示卡片，并为其提供一个 [`title`](#title)。
<!-- tab: MDX -->

```javascript
import { Card } from '@astrojs/starlight/components';
<Card title="试试这个">一些你想着重展示的有趣内容。</Card>
```
<!-- tab: Markdoc -->

```javascript
{% card title="试试这个" %}一些你想着重展示的有趣内容。{% /card %}
```
*预览*

试试这个
一些你想着重展示的有趣内容。
### 为卡片添加图标 <a id="为卡片添加图标"></a>

要在卡片中包含一个图标，请把 [`icon`](#icon) 属性设置为 [Starlight 的内置图标名称之一](/zh-cn/reference/icons/#%E6%89%80%E6%9C%89%E5%9B%BE%E6%A0%87)。
<!-- tab: MDX -->

```javascript
import { Card } from '@astrojs/starlight/components';
<Card title="星星" icon="star">  天狼星，织女星，参宿四</Card>
```
<!-- tab: Markdoc -->

```javascript
{% card title="星星" icon="star" %}天狼星，织女星，参宿四{% /card %}
```
*预览*

星星
天狼星，织女星，参宿四
### 分组卡片 <a id="分组卡片"></a>

当有足够大的空间时，可以使用 [`<CardGrid>`](/zh-cn/components/card-grids/) 组件将多个卡片分组，并排显示多个卡片。
有关示例，请参阅 [“分组卡片”](/zh-cn/components/card-grids/#%E5%88%86%E7%BB%84%E5%8D%A1%E7%89%87) 指南。
## `<Card>` 的属性 <a id="card-的属性"></a>

**实现：** [`Card.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Card.astro)
`<Card>` 组件接受以下属性：
### `title` <a id="title"></a>

**必要属性**  

**类型：** `string`
要显示的卡片标题。
### `icon` <a id="icon"></a>

**类型：** `string`
将 `icon` 属性设置为 [Starlight 的内置图标名称之一](/zh-cn/reference/icons/#%E6%89%80%E6%9C%89%E5%9B%BE%E6%A0%87)，能够使卡片包含一个图标。