---
title: 徽章 | Starlight
source_url: https://starlight.astro.build/zh-cn/components/badges
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:37.299219Z'
content_hash: 4eca76e843bfc0d7402dfc9844a7900002239c3395d5943ee694bafc77de5f39
breadcrumbs: []
parent: null
order: 578
license: null
---

# 徽章 <a id="_top"></a>

要显示小段信息，例如状态或类别，请使用 `<Badge>` 组件。
*预览*
新

## 导入 <a id="导入"></a>

```tsx
import { Badge } from '@astrojs/starlight/components';
```

## 用法 <a id="用法"></a>

使用 `<Badge>` 组件显示徽章，并将要显示的内容传递给 `<Badge>` 组件的 [`text`](#text) 属性。
默认情况下，徽章将使用你网站主题的强调色。
要使用徽章内置的某一种颜色，请将 [`variant`](#variant) 属性设置为支持的值之一。
<!-- tab: MDX -->

```javascript
import { Badge } from '@astrojs/starlight/components';
- <Badge text="注释" variant="note" />- <Badge text="成功" variant="success" />- <Badge text="提示" variant="tip" />- <Badge text="注意" variant="caution" />- <Badge text="危险" variant="danger" />
```
<!-- tab: Markdoc -->

```text
- {% badge text="注释" variant="note" /%}- {% badge text="成功" variant="success" /%}- {% badge text="提示" variant="tip" /%}- {% badge text="注意" variant="caution" /%}- {% badge text="危险" variant="danger" /%}
```
*预览*

- 
注释

- 
成功

- 
提示

- 
注意

- 
危险


### 使用不同的尺寸 <a id="使用不同的尺寸"></a>

使用 [`size`](#size) 属性来控制徽章文本的大小。
<!-- tab: MDX -->

```javascript
import { Badge } from '@astrojs/starlight/components';
- <Badge text="新" size="small" />- <Badge text="更新更强" size="medium" />- <Badge text="更新更强更逼格" size="large" />
```
<!-- tab: Markdoc -->

```text
- {% badge text="新" size="small" /%}- {% badge text="更新更强" size="medium" /%}- {% badge text="更新更强更逼格" size="large" /%}
```
*预览*

- 
新

- 
更新更强

- 
更新更强更逼格


### 自定义徽章 <a id="自定义徽章"></a>

通过使用任何其他 `<span>` 属性（例如带有自定义 CSS 的 `class` 或 `style`）来自定义徽章。
<!-- tab: MDX -->

```javascript
import { Badge } from '@astrojs/starlight/components';
<Badge text="自定义" variant="success" style={{ fontStyle: 'italic' }} />
```
<!-- tab: Markdoc -->

```javascript
{% badge text="自定义" variant="success" style="font-style: italic;" /%}
```
*预览*
自定义

## `<Badge>` 的属性 <a id="badge-的属性"></a>

**实现：** [`Badge.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/Badge.astro)
`<Badge>` 组件接受以下属性，以及所有 [其他的 `<span>` 属性](https://developer.mozilla.org/zh-CN/docs/Web/HTML/Global_attributes)：
### `text` <a id="text"></a>

**必要属性**  

**类型：** `string`
要在徽章中显示的文本内容。
### `variant` <a id="variant"></a>

**类型：** `'note' | 'danger' | 'success' | 'caution' | 'tip' | 'default'`  

**默认值：** `'default'`
要使用的徽章颜色变体：`note`（蓝色）、`tip`（紫色）、`danger`（红色）、`caution`（橙色）、`success`（绿色）或 `defaul`（主题强调色）。
### `size` <a id="size"></a>

**类型：** `'small' | 'medium' | 'large'`
定义要显示的徽章的大小。