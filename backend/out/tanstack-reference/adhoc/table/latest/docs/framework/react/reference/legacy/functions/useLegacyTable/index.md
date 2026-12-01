---
title: useLegacyTable | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/legacy/functions/useLegacyTable
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:00.521545Z'
content_hash: 6c2bfd08df68be392a79e1c75277ab352dc063b90a8d82cda5c9b4731d192d90
breadcrumbs: []
parent: null
order: 48
license: null
---

# useLegacyTable
ts

```ts
function useLegacyTable<TData>(options): LegacyReactTable<TData>;
```

Defined in: [src/useLegacyTable.ts:405](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L405)
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
## Parameters[#](#parameters) <a id="parameters"></a>

### options[#](#options) <a id="options"></a>

[LegacyTableOptions](/table/latest/docs/framework/react/reference/legacy/type-aliases/LegacyTableOptions)\<TData\>
Legacy v8-style table options
## Returns[#](#returns) <a id="returns"></a>

[LegacyReactTable](/table/latest/docs/framework/react/reference/legacy/type-aliases/LegacyReactTable)\<TData\>
A table instance with the full state subscribed and a getState() method
## Deprecated[#](#deprecated) <a id="deprecated"></a>

This hook is provided as a compatibility layer for migrating from TanStack Table v8.
Use the new useTable hook instead with an explicit features option:
tsx
```tsx
// New v9 API
const features = tableFeatures({
  columnFilteringFeature,
  rowSortingFeature,
  rowPaginationFeature,
  filteredRowModel: createFilteredRowModel(),
  sortedRowModel: createSortedRowModel(),
  paginatedRowModel: createPaginatedRowModel(),
  filterFns,
  sortFns,
})

const table = useTable({
  features,
  columns,
  data,
})
```

Key differences from v8:
- Features are tree-shakeable - only import what you use
- Row models and fn registries are explicitly passed on the features option
- Use table.Subscribe for fine-grained re-renders
- State is accessed via table.state after selecting with the 2nd argument
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/legacy/functions/useLegacyTable.md)
[PreviousLegacy API Overview](/table/latest/docs/framework/react/reference/legacy/index)
[NextlegacyCreateColumnHelper](/table/latest/docs/framework/react/reference/legacy/functions/legacyCreateColumnHelper)