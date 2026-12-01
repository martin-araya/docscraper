---
title: FacetedRowModelFactory | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/legacy/type-aliases/FacetedRowModelFactory
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:34:59.860286Z'
content_hash: 0c60821c773257046b6919de675ea3371dd79b9ddece5d19485fd6c288923e77
breadcrumbs: []
parent: null
order: 52
license: null
---

# FacetedRowModelFactory
ts

```ts
type FacetedRowModelFactory<TData> = (table, columnId) => () => RowModel<LegacyFeatures, TData>;
```

Defined in: [src/useLegacyTable.ts:184](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L184)
Faceted row model factory function type from v8 API
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
## Parameters[#](#parameters) <a id="parameters"></a>

### table[#](#table) <a id="table"></a>

Table\<[LegacyFeatures](/table/latest/docs/framework/react/reference/legacy/interfaces/LegacyFeatures), TData\>
### columnId[#](#columnid) <a id="columnid"></a>

string
## Returns[#](#returns) <a id="returns"></a>

() =\> RowModel\<[LegacyFeatures](/table/latest/docs/framework/react/reference/legacy/interfaces/LegacyFeatures), TData\>
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/legacy/type-aliases/FacetedRowModelFactory.md)
[NextOverview](/table/latest/docs/overview)