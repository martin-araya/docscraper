---
title: getCoreRowModel | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/legacy/functions/getCoreRowModel
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:34:59.884572Z'
content_hash: 646dabf67f5a55b9c9616205c0aec89496f602079e75bd9467d82894408f0801
breadcrumbs: []
parent: null
order: 38
license: null
---

# getCoreRowModel
ts

```ts
function getCoreRowModel<TData>(): RowModelFactory<TData>;
```

Defined in: [src/useLegacyTable.ts:151](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L151)
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
## Returns[#](#returns) <a id="returns"></a>

[RowModelFactory](/table/latest/docs/framework/react/reference/legacy/type-aliases/RowModelFactory)\<TData\>
## Deprecated[#](#deprecated) <a id="deprecated"></a>

The core row model is always created automatically in v9.
This is a stub function for v8 API compatibility with useLegacyTable.
It does nothing - the core row model is always available.
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/legacy/functions/getCoreRowModel.md)
[PreviouslegacyCreateColumnHelper](/table/latest/docs/framework/react/reference/legacy/functions/legacyCreateColumnHelper)
[NextgetFilteredRowModel](/table/latest/docs/framework/react/reference/legacy/functions/getFilteredRowModel)