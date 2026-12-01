---
title: getFilteredRowModel | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/legacy/functions/getFilteredRowModel
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:03.996443Z'
content_hash: 774beaffa94374b67bba61827225876b4072e9b94669b0e832bb68bdbde6cc9f
breadcrumbs: []
parent: null
order: 43
license: null
---

# getFilteredRowModel
ts

```ts
function getFilteredRowModel<TData>(): RowModelFactory<TData>;
```

Defined in: [src/useLegacyTable.ts:55](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L55)
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
## Returns[#](#returns) <a id="returns"></a>

[RowModelFactory](/table/latest/docs/framework/react/reference/legacy/type-aliases/RowModelFactory)\<TData\>
## Deprecated[#](#deprecated) <a id="deprecated"></a>

Use createFilteredRowModel() in the filteredRowModel feature slot with the new useTable hook instead.
This is a stub function for v8 API compatibility with useLegacyTable.
It acts as a marker to enable the filtered row model.
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/legacy/functions/getFilteredRowModel.md)
[PreviousgetCoreRowModel](/table/latest/docs/framework/react/reference/legacy/functions/getCoreRowModel)
[NextgetSortedRowModel](/table/latest/docs/framework/react/reference/legacy/functions/getSortedRowModel)