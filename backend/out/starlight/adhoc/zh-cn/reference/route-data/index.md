---
title: 路由数据参考 | Starlight
source_url: https://starlight.astro.build/zh-cn/reference/route-data
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:49:47.077461Z'
content_hash: a68ccb7bb2f671af98d61087763bc9f4bae9f083592b6d1fdef6312fb010ed55
breadcrumbs: []
parent: null
order: 607
license: null
---

# 路由数据参考 <a id="_top"></a>

Starlight 的路由数据对象包含有关当前页面的信息。
请在 [“路由数据”指南](/zh-cn/guides/route-data/) 中了解更多关于 Starlight 的数据模型如何工作的信息。
在 Astro 组件中，从 `Astro.locals.starlightRoute` 访问路由数据：
*src/components/Custom.astro*

```text
---const { hasSidebar } = Astro.locals.starlightRoute;---
```

在 [路由中间件](/zh-cn/guides/route-data/#%E8%87%AA%E5%AE%9A%E4%B9%89%E8%B7%AF%E7%94%B1%E6%95%B0%E6%8D%AE) 中，从传递给你的中间件函数的上下文对象中访问路由数据：
*src/routeData.ts*

```ts
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';
export const onRequest = defineRouteMiddleware((context) => {  const { hasSidebar } = context.locals.starlightRoute;});
```

## `starlightRoute` <a id="starlightroute"></a>

`starlightRoute` 对象具有以下属性:
### `dir` <a id="dir"></a>

**类型：** `'ltr' | 'rtl'`
页面书写方向。
### `lang` <a id="lang"></a>

**类型：** `string`
此页面区域设置的 BCP-47 语言标记，例如 `en`、`zh-CN` 或 `pt-BR`。
### `locale` <a id="locale"></a>

**类型：** `string | undefined`
提供语言的基本路径。对于根语言环境的 slug，返回 `undefined`。
### `siteTitle` <a id="sitetitle"></a>

**类型：** `string`
该页面区域设置的站点标题。
### `siteTitleHref` <a id="sitetitlehref"></a>

**类型：** `string`
网站标题的 `href` 属性值，链接回主页，例如 `/`。
对于多语言站点，这将包括当前区域设置，例如 `/en/` 或 `/zh-cn/`。
### `id` <a id="id"></a>

**类型：** `string`
此页面的 slug。
### `isFallback` <a id="isfallback"></a>

**类型：** `boolean | undefined`
如果此页面在当前语言中未翻译，并且正在使用来自默认语言环境的回退内容，则为 `true`。
仅在多语言站点中使用。
### `entryMeta` <a id="entrymeta"></a>

**类型：** `{ dir: 'ltr' | 'rtl'; lang: string }`
页面内容的区域设置元数据。当页面使用回退内容时，可以与顶级区域设置值不同。
### `entry` <a id="entry"></a>

当前页面的 Astro 内容集合条目。
包括当前页面在 `entry.data` 中的 frontmatter 值。
```ts
entry: {  data: {    title: string;    description: string | undefined;    // 等等  }}
```

在 [Astro 的集合条目类型参考](https://docs.astro.build/zh-cn/reference/modules/astro-content/#collectionentry) 中了解更多关于此对象结构的信息。
### `sidebar` <a id="sidebar"></a>

**类型：** `Array<SidebarLink | SidebarGroup>`
此页面的网站导航侧边栏条目。
每个条目要么是侧边栏链接，要么是侧边栏分组。
#### `SidebarLink` 类型 <a id="sidebarlink-类型"></a>

侧边栏链接条目代表在侧边栏中渲染的链接，具有以下属性：
##### `type` <a id="type"></a>

**类型：** `'link'`
用于将此条目标识为侧边栏链接的类型。
##### `label` <a id="label"></a>

**类型：** `string`
链接的文本。
##### `href` <a id="href"></a>

**类型：** `string`
链接指向的 URL。
##### `isCurrent` <a id="iscurrent"></a>

**类型：** `boolean`
如果链接指向当前页面，则为 `true`。
##### `attrs` <a id="attrs"></a>

**类型：** `Record<string, string | number | boolean | undefined>`
添加到渲染的 `<a>` 元素的 HTML 属性。
##### `badge` <a id="badge"></a>

**类型：** `{ text: string; variant: 'note' | 'danger' | 'success' | 'caution' | 'tip' | 'default'; class?: string } | undefined`
在链接标签旁边渲染的徽章配置（如果有）。
详细信息请参阅 [`<Badge>` 组件属性参考](/zh-cn/components/badges/#badge-%E7%9A%84%E5%B1%9E%E6%80%A7)。
##### `autogenerate` <a id="autogenerate"></a>

**类型：** `{ directory: string } | undefined`
对于由[自动生成的侧边栏条目](/zh-cn/guides/sidebar/#%E8%87%AA%E5%8A%A8%E7%94%9F%E6%88%90%E7%9A%84%E9%93%BE%E6%8E%A5)创建的链接，`directory` 与配置的 [`autogenerate.directory`](/zh-cn/reference/configuration/#sidebar) 值匹配。
当未配置 [`sidebar`](/zh-cn/reference/configuration/#sidebar) 时，Starlight 会为所有文档页面生成条目，并使用空字符串 (`''`) 作为 `directory` 值。
#### `SidebarGroup` 类型 <a id="sidebargroup-类型"></a>

侧边栏分组条目代表在侧边栏中渲染的链接组，具有以下属性：
##### `type` <a id="type-1"></a>

**类型：** `'group'`
用于将此条目标识为侧边栏分组的类型。
##### `label` <a id="label-1"></a>

**类型：** `string`
分组的文本。
##### `entries` <a id="entries"></a>

**类型：** `Array<SidebarLink | SidebarGroup>`
此分组内的嵌套侧边栏条目，可以是链接或分组。
##### `collapsed` <a id="collapsed"></a>

**类型：** `boolean`
分组是否默认折叠。
##### `badge` <a id="badge-1"></a>

**类型：** `{ text: string; variant: 'note' | 'danger' | 'success' | 'caution' | 'tip' | 'default'; class?: string } | undefined`
在分组标签旁边渲染的徽章配置（如果有）。
详细信息请参阅 [`<Badge>` 组件属性参考](/zh-cn/components/badges/#badge-%E7%9A%84%E5%B1%9E%E6%80%A7)。
##### `autogenerate` <a id="autogenerate-1"></a>

**类型：** `{ directory: string } | undefined`
对于由[自动生成的侧边栏条目](/zh-cn/guides/sidebar/#%E8%87%AA%E5%8A%A8%E7%94%9F%E6%88%90%E7%9A%84%E9%93%BE%E6%8E%A5)创建的分组，`directory` 与配置的 [`autogenerate.directory`](/zh-cn/reference/configuration/#sidebar) 值匹配。
当未配置 [`sidebar`](/zh-cn/reference/configuration/#sidebar) 时，Starlight 会为所有文档页面生成条目，并使用空字符串 (`''`) 作为 `directory` 值。
### `hasSidebar` <a id="hassidebar"></a>

**类型：** `boolean`
是否在此页面上显示侧边栏。
### `pagination` <a id="pagination"></a>

**类型：** `{ prev: SidebarLink | undefined; next: SidebarLink | undefined }`
如果启用了侧边栏，则链接到侧边栏中的上一页和下一页。
### `toc` <a id="toc"></a>

**类型：** `{ minHeadingLevel: number; maxHeadingLevel: number; items: TocItem[] } | undefined`
如果启用，则为此页面的目录。
### `headings` <a id="headings"></a>

**类型：** `{ depth: number; slug: string; text: string }[]`
从当前页面提取的所有 Markdown 标题的数组。
如果要构建一个遵循 Starlight 配置选项的目录组件，请使用 [`toc`](#toc)。
### `lastUpdated` <a id="lastupdated"></a>

**类型：** `Date | undefined`
JavaScript `Date` 对象，表示启用时此页面上次更新的时间。
### `editUrl` <a id="editurl"></a>

**类型：** `URL | undefined`
如果启用，则用于编辑此页面的地址的 `URL` 对象。
### `head` <a id="head"></a>

**类型：** [`HeadConfig[]`](/zh-cn/reference/configuration/#headconfig)
包含在当前页面 `<head>` 中的所有标签的数组。
包括重要的标签，如 `<title>` 和 `<meta charset="utf-8">`。
## 工具函数 <a id="工具函数"></a>

### `defineRouteMiddleware()` <a id="defineroutemiddleware"></a>

使用 `defineRouteMiddleware()` 工具函数来帮助定义你的路由中间件模块：
*src/routeData.ts*

```ts
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';
export const onRequest = defineRouteMiddleware((context) => {  // ...});
```

### `StarlightRouteData` 类型 <a id="starlightroutedata-类型"></a>

如果您正在编写需要使用 Starlight 路由数据的代码，您可以导入 `StarlightRouteData` 类型来匹配 `Astro.locals.starlightRoute` 的结构。
在下面的例子中，`usePageTitleInTOC()` 函数更新路由数据，以使用当前页面的标题作为目录中第一个项目的标签，替换默认的 “Overview” 标签。
`StarlightRouteData` 类型允许你检查路由数据更改是否有效。
*src/route-utils.ts*

```ts
import type { StarlightRouteData } from '@astrojs/starlight/route-data';
export function usePageTitleInTOC(starlightRoute: StarlightRouteData) {  const overviewLink = starlightRoute.toc?.items[0];  if (overviewLink) {    overviewLink.text = starlightRoute.entry.data.title;  }}
```

然后可以从路由中间件调用此函数：
*src/route-middleware.ts*

```ts
import { defineRouteMiddleware } from '@astrojs/starlight/route-data';import { usePageTitleInTOC } from './route-utils';
export const onRequest = defineRouteMiddleware((context) => {  usePageTitleInTOC(context.locals.starlightRoute);});
```