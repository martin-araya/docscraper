---
title: 链接按钮 | Starlight
source_url: https://starlight.astro.build/zh-cn/components/link-buttons
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:31.340014Z'
content_hash: 9b2c4c9b71f4b8e38d226dad4c316e4caf8c05e521691f5cdfaea5ffd29bf35f
breadcrumbs: []
parent: null
order: 584
license: null
---

# 链接按钮 <a id="_top"></a>

要在视觉上展示不同的号召性用语链接，请使用 `<LinkBut​​ton>` 组件。
*预览*
[阅读文档](/zh-cn/getting-started/)

## 导入 <a id="导入"></a>

```tsx
import { LinkButton } from '@astrojs/starlight/components';
```

## 用法 <a id="用法"></a>

使用 `<LinkBut​​ton>` 组件，以在视觉上展示独特的号召性用语链接。
链接按钮可用于将用户引导至紧密关联或可操作的部分，并且通常在登陆页面上使用。
`<LinkButton>` 需要 [`href`](#href) 属性。
可选部分有，使用 [`variant`](#variant) 属性来自定义链接按钮的外观，该属性可以设置为 `primary`（默认值）、`secondary` 或 `minimal`。
<!-- tab: MDX -->

```javascript
import { LinkButton } from '@astrojs/starlight/components';
<LinkButton href="/zh-cn/getting-started/">开始使用</LinkButton><LinkButton href="/zh-cn/reference/configuration/" variant="secondary">  配置参考</LinkButton>
```
<!-- tab: Markdoc -->

```javascript
{% linkbutton href="/zh-cn/getting-started/" %}开始使用{% /linkbutton %}
{% linkbutton href="/zh-cn/reference/configuration/" variant="secondary" %}配置参考{% /linkbutton %}
```
*预览*
[开始使用](/zh-cn/getting-started/)
[配置参考](/zh-cn/reference/configuration/)

### 向链接按钮添加图标 <a id="向链接按钮添加图标"></a>

使用设置为 [Starlight 内置图标之一](/zh-cn/reference/icons/#%E6%89%80%E6%9C%89%E5%9B%BE%E6%A0%87) 名称的 [`icon`](#icon) 属性，以在链接按钮中包含图标。
可通过设置 [`iconPlacement`](#iconplacement) 属性为 `start`（默认为 `end`）来将图标放置在文本之前。
<!-- tab: MDX -->

```javascript
import { LinkButton } from '@astrojs/starlight/components';
<LinkButton  href="https://docs.astro.build"  variant="secondary"  icon="external"  iconPlacement="start">  有关内容：Astro</LinkButton>
```
<!-- tab: Markdoc -->

```javascript
{% linkbutton   href="https://docs.astro.build"   variant="secondary"   icon="external"   iconPlacement="start" %}有关内容：Astro{% /linkbutton %}
```
*预览*
[有关内容：Astro](https://docs.astro.build)

## `<LinkButton>` 的属性 <a id="linkbutton-的属性"></a>

**实现：** [`LinkButton.astro`](https://github.com/withastro/starlight/blob/main/packages/starlight/src/user-components/LinkButton.astro)
`<LinkBut​​ton>` 组件接受以下属性以及任何 [其他 `<a>` 属性](https://developer.mozilla.org/zh-CN/docs/Web/HTML/Element/a)：
### `href` <a id="href"></a>

**必要属性**  

**类型：** `string`
链接按钮指向的 URL。
### `variant` <a id="variant"></a>

**类型：** `'primary' | 'secondary' | 'minimal'`  

**默认值：** `'primary'`
链接按钮的外观。
将链接设置为 `primary` 用于显示主题强调色的号召性用语链接；设置为 `secondary` 用于显示不太显眼的链接；设置为 `minimal` 用于显示最低优先级的链接。
### `icon` <a id="icon"></a>

**类型：** `string`
链接按钮可以包含一个 `icon` 属性，该属性应设置为 [Starlight 的内置图标之一](/zh-cn/reference/icons/#%E6%89%80%E6%9C%89%E5%9B%BE%E6%A0%87) 的名称。
### `iconPlacement` <a id="iconplacement"></a>

**类型：** `'start' | 'end'`  

**默认值：** `'end'`
决定了图标相对于链接按钮文本的位置。