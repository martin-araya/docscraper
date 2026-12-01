---
title: RowModelFactory | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/legacy/type-aliases/RowModelFactory
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:01.043422Z'
content_hash: 28672a9095807848f1c520278d53ac2403dabe09a017c3cc95ef034065bef02f
breadcrumbs: []
parent: null
order: 63
license: null
---

# RowModelFactory
ts

```ts
type RowModelFactory<TData> = (table) => () => RowModel<LegacyFeatures, TData>;
```

Defined in: [src/useLegacyTable.ts:177](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L177)
Row model factory function type from v8 API
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
## Parameters[#](#parameters) <a id="parameters"></a>

### table[#](#table) <a id="table"></a>

Table\<[LegacyFeatures](/table/latest/docs/framework/react/reference/legacy/interfaces/LegacyFeatures), TData\>
## Returns[#](#returns) <a id="returns"></a>

() =\> RowModel\<[LegacyFeatures](/table/latest/docs/framework/react/reference/legacy/interfaces/LegacyFeatures), TData\>
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/legacy/type-aliases/RowModelFactory.md)
[NextOverview](/table/latest/docs/overview)