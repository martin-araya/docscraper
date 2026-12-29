---
title: 旁白 | Starlight
source_url: https://starlight.astro.build/zh-cn/components/asides
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:55.931928Z'
content_hash: fa0222e2b7fd95468b58a88ac21bd8e0c779a7f6c7909a4a91d1653892a8cff3
breadcrumbs: []
parent: null
order: 577
license: null
---

# 旁白 <a id="_top"></a>

要在页面的主要内容旁边显示次要信息，请使用 `<Aside>` 组件。
*预览*

## 导入 <a id="导入"></a>

```tsx
import { Aside } from '@astrojs/starlight/components';
```

## 用法 <a id="用法"></a>

使用 `<Aside>` 组件以显示旁白（也称为“警告”或“标注”）。
`<Aside>` 有一个可选的 [`type`](#type) 属性，它控制着旁白的颜色、图标和默认标题。
<!-- tab: MDX -->

```javascript
import { Aside } from '@astrojs/starlight/components';
<Aside>一些在旁白中的内容。</Aside>
<Aside type="caution">一些警示内容。</Aside>
<Aside type="tip">
旁白中还支持其他内容。
``` js// 例如，代码片段。```
</Aside>
<Aside type="danger">不要将你的密码告诉任何人。</Aside>
```
<!-- tab: Markdoc -->

```javascript
{% aside %}一些在旁白中的内容。{% /aside %}
{% aside type="caution" %}一些警示内容。{% /aside %}
{% aside type="tip" %}旁白中还支持其他内容。
``` js// 例如，代码片段。```{% /aside %}
{% aside type="danger" %}不要将你的密码告诉任何人。{% /aside %}
```
*预览*

Starlight 还提供了用于在 Markdown 和 MDX 中渲染旁白的自定义语法，以此作为 `<Aside>` 组件的替代方案。
有关自定义语法的详细信息，请参阅 [“在 Markdown 中创作内容”](/zh-cn/guides/authoring-content/#%E6%97%81%E7%99%BD) 指南。
### 使用自定义标题 <a id="使用自定义标题"></a>

使用 [`title`](#title) 属性覆盖默认的旁白标题。
<!-- tab: MDX -->

```javascript
import { Aside } from '@astrojs/starlight/components';
<Aside type="caution" title="当心！">  *带有* 自定义标题的警告。</Aside>
```
<!-- tab: Markdoc -->

```javascript
{% aside type="caution" title="当心！" %}*带有* 自定义标题的警告。{% /aside %}
```
*预览*

### 使用自定义图标 <a id="使用自定义图标"></a>

通过将 [`icon`](#icon) 属性设置为 [Starlight 内置图标之一](/zh-cn/reference/icons/#%E6%89%80%E6%9C%89%E5%9B%BE%E6%A0%87) 的名称，以覆盖默认的旁白图标。
<!-- tab: MDX -->

```javascript
import { Aside } from '@astrojs/starlight/components';
<Aside type="tip" icon="starlight">  *带有* 自定义图标的提示。</Aside>
```
<!-- tab: Markdoc -->

```javascript
{% aside type="tip" icon="starlight" %}*带有* 自定义图标的提示。{% /aside %}
```
*预览*

## `<Aside>` 的属性 <a id="aside-的属性"></a>

**实现：** [`Aside.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Aside.astro)
`<Aside>` 组件接受以下属性：
### `type` <a id="type"></a>

**类型：** `'note' | 'tip' | 'caution' | 'danger'`  

**默认值：** `'note'`
要显示的旁白类型：
- `note` 旁白（默认）为蓝色，并带有一个信息的图标。
- `tip` 旁白为紫色，并带有一个火箭的图标。
- `caution` 旁白为黄色，并带有一个三角警示图标。
- `danger` 旁白为红色，并带有一个八边形警示图标。

### `title` <a id="title"></a>

**类型：** `string`
要显示的旁白的标题。
如果未设置 `title`，则将使用当前旁白的 `type` 作为默认标题。
### `icon` <a id="icon"></a>

**类型：** [`StarlightIcon`](/zh-cn/reference/icons/#starlighticon-%E7%B1%BB%E5%9E%8B)
旁白可以包含一个 `icon` 属性，设置为 [Starlight 内置图标之一](/zh-cn/reference/icons/#%E6%89%80%E6%9C%89%E5%9B%BE%E6%A0%87) 的名称。