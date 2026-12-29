---
title: 链接卡片 | Starlight
source_url: https://starlight.astro.build/zh-cn/components/link-cards
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:34.426296Z'
content_hash: 8677bb6c4b430bcee22fc6a198361efe64a4ac21e8734ea6bd088aa70ae85208
breadcrumbs: []
parent: null
order: 585
license: null
---

# 链接卡片 <a id="_top"></a>

要突出显示不同页面的链接，请使用 `<LinkCard>` 组件。
*预览*
[自定义 Starlight](/zh-cn/guides/customization/)学习如何通过自定义样式、字体等使你的 Starlight 网站变得与众不同。

## 导入 <a id="导入"></a>

```tsx
import { LinkCard } from '@astrojs/starlight/components';
```

## 用法 <a id="用法"></a>

使用 `<LinkCard>` 组件来突出显示链接。
每个 `<LinkCard>` 都需要一个 [`title`](#title) 和一个 [`href`](#href) 属性。
<!-- tab: MDX -->

```javascript
import { LinkCard } from '@astrojs/starlight/components';
<LinkCard title="Markdown 创作" href="/zh-cn/guides/authoring-content/" />
```
<!-- tab: Markdoc -->

```javascript
{% linkcard title="Markdown 创作" href="/zh-cn/guides/authoring-content/" /%}
```
*预览*
[Markdown 创作](/zh-cn/guides/authoring-content/)

### 添加链接描述 <a id="添加链接描述"></a>

使用 [`description`](#description) 属性向链接卡片添加一个简短的描述。
<!-- tab: MDX -->

```javascript
import { LinkCard } from '@astrojs/starlight/components';
<LinkCard  title="国际化"  href="/zh-cn/guides/i18n/"  description="配置 Starlight 以支持多种语言。"/>
```
<!-- tab: Markdoc -->

```javascript
{% linkcard   title="国际化"   href="/zh-cn/guides/i18n/"   description="配置 Starlight 以支持多种语言。" /%}
```
*预览*
[国际化](/zh-cn/guides/i18n/)配置 Starlight 以支持多种语言。

### 分组链接卡片 <a id="分组链接卡片"></a>

当有足够大的空间时，可以使用 [`<CardGrid>`](/zh-cn/components/card-grids/) 组件对链接卡片进行分组，来并排显示多个链接卡片。
有关示例，请参阅 [“分组链接卡片”](/zh-cn/components/card-grids/#%E5%88%86%E7%BB%84%E9%93%BE%E6%8E%A5%E5%8D%A1%E7%89%87) 指南。
## `<LinkCard>` 的属性 <a id="linkcard-的属性"></a>

**实现：** [`LinkCard.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/LinkCard.astro)
`<LinkCard>` 组件接受以下属性，以及其他所有的 [`<a>` 元素属性](https://developer.mozilla.org/zh-CN/docs/Web/HTML/Element/a)：
### `title` <a id="title"></a>

**必要属性**  

**类型：** `string`
要显示的链接卡片的标题。
### `href` <a id="href"></a>

**必要属性**  

**类型：** `string`
与卡片交互时所链接到的 URL。
### `description` <a id="description"></a>

**类型：** `string`
一个可选描述，显示在标题的下方。