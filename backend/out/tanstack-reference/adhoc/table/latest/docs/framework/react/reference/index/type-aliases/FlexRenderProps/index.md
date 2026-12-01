---
title: FlexRenderProps | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/type-aliases/FlexRenderProps
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:03.670696Z'
content_hash: f08a29da2d853b8c207933f1caab54e82e7792a1bc0811d8d1af7ecc7b721283
breadcrumbs: []
parent: null
order: 28
license: null
---

# FlexRenderProps
ts

```ts
type FlexRenderProps<TFeatures, TData, TValue> =
  | {
  cell: Cell<TFeatures, TData, TValue>;
  footer?: never;
  header?: never;
}
  | {
  cell?: never;
  footer?: never;
  header: Header<TFeatures, TData, TValue>;
}
  | {
  cell?: never;
  footer: Header<TFeatures, TData, TValue>;
  header?: never;
};
```

Defined in: [src/FlexRender.tsx:63](https://github.com/TanStack/table/blob/main/packages/react-table/src/FlexRender.tsx#L63)
Simplified component wrapper of flexRender. Use this utility component to render headers, cells, or footers with custom markup.
Only one prop (cell, header, or footer) may be passed.
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TFeatures[#](#tfeatures) <a id="tfeatures"></a>

TFeatures *extends* TableFeatures
### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
### TValue[#](#tvalue) <a id="tvalue"></a>

TValue *extends* CellData = CellData
## Examples[#](#examples) <a id="examples"></a>
ts

```ts
<FlexRender cell={cell} />
```
ts

```ts
<FlexRender header={header} />
```
ts

```ts
<FlexRender footer={footer} />
```
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/type-aliases/FlexRenderProps.md)
[NextOverview](/table/latest/docs/overview)