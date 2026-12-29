---
title: 图标参考 | Starlight
source_url: https://starlight.astro.build/zh-cn/reference/icons
tech: starlight
version: adhoc
scraped_at: '2026-12-16T22:50:39.195438Z'
content_hash: 9354c6d759ee3b4188896d1fd3cf9e57bd826299eb722ce189ec95a672304089
breadcrumbs: []
parent: null
order: 604
license: null
---

# 图标参考 <a id="_top"></a>

Starlight 提供了一组内置图标，你可以使用 `<Icon>` 组件在内容中显示这些图标。
## 使用图标 <a id="使用图标"></a>

可以使用 [`<Icon>`](/zh-cn/components/icons/) 组件来显示图标。
图标也常用于其他组件，例如 [卡片](/zh-cn/components/cards/) 或 [hero actions](/zh-cn/reference/frontmatter/#hero) 等设置。
## `StarlightIcon` 类型 <a id="starlighticon-类型"></a>

使用 `StarlightIcon` TypeScript 类型来引用 [Starlight 的内置图标的名称](#%E6%89%80%E6%9C%89%E5%9B%BE%E6%A0%87)。
*src/icon.ts*

```ts
import type { StarlightIcon } from '@astrojs/starlight/types';
function getIconLabel(icon: StarlightIcon) {  // …}
```

## 所有图标 <a id="所有图标"></a>

下面显示了所有可用图标，包括它们对应名称的列表。单击图标将其名称复制到剪贴板。