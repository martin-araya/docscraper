---
title: FlexRender | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/functions/FlexRender-1
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:08.309326Z'
content_hash: 2599ec3eb53d1391990b5717a7a022af381c9ab3ab1541678d6dba39f31d6c1c
breadcrumbs: []
parent: null
order: 2
license: null
---

# FlexRender
ts

```ts
function FlexRender<TFeatures, TData, TValue>(props):
  | string
  | number
  | bigint
  | boolean
  | Iterable<ReactNode, any, any>
  | Promise<AwaitedReactNode>
  | Element
  | null
  | undefined;
```

Defined in: [src/FlexRender.tsx:97](https://github.com/TanStack/table/blob/main/packages/react-table/src/FlexRender.tsx#L97)
Simplified component wrapper of flexRender. Use this utility component to render headers, cells, or footers with custom markup.
Only one prop (cell, header, or footer) may be passed.
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TFeatures[#](#tfeatures) <a id="tfeatures"></a>

TFeatures *extends* TableFeatures
### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
### TValue[#](#tvalue) <a id="tvalue"></a>

TValue *extends* unknown = unknown
## Parameters[#](#parameters) <a id="parameters"></a>

### props[#](#props) <a id="props"></a>

[FlexRenderProps](/table/latest/docs/framework/react/reference/index/type-aliases/FlexRenderProps)\<TFeatures, TData, TValue\>
## Returns[#](#returns) <a id="returns"></a>

| string
| number
| bigint
| boolean
| Iterable\<ReactNode, any, any\>
| Promise\<AwaitedReactNode\>
| Element
| null
| undefined
## Example[#](#example) <a id="example"></a>
tsx

```tsx
<FlexRender cell={cell} />
<FlexRender header={header} />
<FlexRender footer={footer} />
```

This replaces calling flexRender directly like this:
tsx
```tsx
flexRender(cell.column.columnDef.cell, cell.getContext())
flexRender(header.column.columnDef.header, header.getContext())
flexRender(footer.column.columnDef.footer, footer.getContext())
```
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/functions/FlexRender-1.md)
[PreviousSubscribe](/table/latest/docs/framework/react/reference/index/functions/Subscribe)
[NextflexRender](/table/latest/docs/framework/react/reference/index/functions/flexRender)