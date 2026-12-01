---
title: flexRender | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/functions/flexRender
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:01.083444Z'
content_hash: 3afcce2bec076b111ae945b71a4e5ccefe6aa731f2a25898ce710d69611e0ced
breadcrumbs: []
parent: null
order: 6
license: null
---

# flexRender
ts

```ts
function flexRender<TProps>(Comp, props): ReactNode | Element;
```

Defined in: [src/FlexRender.tsx:45](https://github.com/TanStack/table/blob/main/packages/react-table/src/FlexRender.tsx#L45)
If rendering headers, cells, or footers with custom markup, use flexRender instead of cell.getValue() or cell.renderValue().
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TProps[#](#tprops) <a id="tprops"></a>

TProps *extends* object
## Parameters[#](#parameters) <a id="parameters"></a>

### Comp[#](#comp) <a id="comp"></a>

[Renderable](/table/latest/docs/framework/react/reference/index/type-aliases/Renderable)\<TProps\>
### props[#](#props) <a id="props"></a>

TProps
## Returns[#](#returns) <a id="returns"></a>

ReactNode | Element
## Example[#](#example) <a id="example"></a>
ts

```ts
flexRender(cell.column.columnDef.cell, cell.getContext())
```
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/functions/flexRender.md)
[PreviousFlexRender](/table/latest/docs/framework/react/reference/index/functions/FlexRender-1)
[NextColumn](/table/latest/docs/reference/index/type-aliases/Column)