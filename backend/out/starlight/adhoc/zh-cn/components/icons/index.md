---
title: 图标 | Starlight
source_url: https://starlight.astro.build/zh-cn/components/icons
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:36.776099Z'
content_hash: 398ba804aa3cfc16cde027d6a6ae6067691e42bb5a9ae0b4c15f844948c36742
breadcrumbs: []
parent: null
order: 583
license: null
---

# 图标 <a id="_top"></a>

要显示 Starlight [内置图标集](/zh-cn/reference/icons/#%E6%89%80%E6%9C%89%E5%9B%BE%E6%A0%87) 中的图标，请使用 `<Icon>` 组件。
*预览*

## 导入 <a id="导入"></a>

```tsx
import { Icon } from '@astrojs/starlight/components';
```

## 用法 <a id="用法"></a>

使用 `<Icon>` 组件来显示图标。
图标需要将 [`name`](#name) 设置为 [Starlight 的内置图标之一](/zh-cn/reference/icons/#%E6%89%80%E6%9C%89%E5%9B%BE%E6%A0%87)，并且可以选择是否包含 [`label`](#label) 来为屏幕阅读器提供上下文。
<!-- tab: MDX -->

```javascript
import { Icon } from '@astrojs/starlight/components';
<Icon name="star" /><Icon name="starlight" label="Starlight 的 logo" />
```
<!-- tab: Markdoc -->

```javascript
{% icon name="star" /%}{% icon name="starlight" label="Starlight 的 logo" /%}
```
*预览*

### 自定义图标 <a id="自定义图标"></a>

[`size`](#size) 和 [`color`](#color) 属性可使用 CSS 单位和颜色值来调整图标的外观。
[`class`](#class) 属性可用于向图标添加自定义 CSS 类。
<!-- tab: MDX -->

```javascript
import { Icon } from '@astrojs/starlight/components';
<Icon name="star" color="goldenrod" size="2rem" /><Icon name="rocket" color="var(--sl-color-text-accent)" />
```
<!-- tab: Markdoc -->

```javascript
{% icon name="star" color="goldenrod" size="2rem" /%}{% icon name="rocket" color="var(--sl-color-text-accent)" /%}
```
*预览*

## `<Icon>` 的属性 <a id="icon-的属性"></a>

**实现：** [`Icon.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Icon.astro)
`<Icon>` 组件接受以下属性：
### `name` <a id="name"></a>

**必要属性**  

**类型：** [`StarlightIcon`](/zh-cn/reference/icons/#starlighticon-%E7%B1%BB%E5%9E%8B)
要显示的图标名称设置为 [Starlight 的内置图标之一](/zh-cn/reference/icons/#%E6%89%80%E6%9C%89%E5%9B%BE%E6%A0%87)。
### `label` <a id="label"></a>

**类型：** `string`
一个可选标签，用于为无障碍技术（例如屏幕阅读器）提供上下文。
当未设置 `label` 时，该图标将在无障碍下完全隐藏。
在这种情况下，请确保在没有图标的情况下，上下文仍然可以理解。
例如，仅具有图标的链接 **必须** 包含 `label` 属性才能易于识读，但如果链接已经包含了文本，并且图标纯粹是装饰性的，那么省略 `label` 也许更有意义。
### `size` <a id="size"></a>

**类型：** `string`
图标的大小使用 CSS 单位。
### `color` <a id="color"></a>

**类型：** `string`
使用 CSS 颜色值的图标颜色。
### `class` <a id="class"></a>

**类型：** `string`
要添加到图标的自定义 CSS 类。