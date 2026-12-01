---
title: legacyCreateColumnHelper | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/legacy/functions/legacyCreateColumnHelper
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:03.161331Z'
content_hash: 8ec4497b81987f3bfd0305ed2f5bb1983f5dd4921a025e131125f79835988caa
breadcrumbs: []
parent: null
order: 47
license: null
---

# legacyCreateColumnHelper
ts

```ts
function legacyCreateColumnHelper<TData>(): ColumnHelper<LegacyFeatures, TData>;
```

Defined in: [src/useLegacyTable.ts:360](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L360)
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
## Returns[#](#returns) <a id="returns"></a>

ColumnHelper\<[LegacyFeatures](/table/latest/docs/framework/react/reference/legacy/interfaces/LegacyFeatures), TData\>
## Deprecated[#](#deprecated) <a id="deprecated"></a>

Use createColumnHelper\<TFeatures, TData\>() with useTable instead.
A column helper with LegacyFeatures pre-bound for use with useLegacyTable.
Only requires TData—no need to specify TFeatures.
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/legacy/functions/legacyCreateColumnHelper.md)
[PrevioususeLegacyTable](/table/latest/docs/framework/react/reference/legacy/functions/useLegacyTable)
[NextgetCoreRowModel](/table/latest/docs/framework/react/reference/legacy/functions/getCoreRowModel)