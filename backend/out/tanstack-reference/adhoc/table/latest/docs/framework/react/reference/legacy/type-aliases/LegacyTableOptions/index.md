---
title: LegacyTableOptions | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/legacy/type-aliases/LegacyTableOptions
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:02.365147Z'
content_hash: ceede0978ea1c865c4186058a4f5b52f36732fdb8a765f22c1622e4760f31d78
breadcrumbs: []
parent: null
order: 62
license: null
---

# LegacyTableOptions
ts

```ts
type LegacyTableOptions<TData> = Omit<TableOptions<LegacyFeatures, TData>, "features"> & LegacyRowModelOptions<TData>;
```

Defined in: [src/useLegacyTable.ts:279](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L279)
Legacy v8-style table options that work with useLegacyTable.
This type omits features and instead accepts the v8-style
get\*RowModel function options.
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
## Deprecated[#](#deprecated) <a id="deprecated"></a>

This is a compatibility layer for migrating from v8. Use useTable with an explicit features option instead.
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/legacy/type-aliases/LegacyTableOptions.md)
[PreviousLegacyTable](/table/latest/docs/framework/react/reference/legacy/type-aliases/LegacyTable)
[NextLegacyReactTable](/table/latest/docs/framework/react/reference/legacy/type-aliases/LegacyReactTable)