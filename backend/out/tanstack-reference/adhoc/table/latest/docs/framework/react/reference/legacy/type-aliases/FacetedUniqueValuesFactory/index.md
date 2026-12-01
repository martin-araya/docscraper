---
title: FacetedUniqueValuesFactory | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/legacy/type-aliases/FacetedUniqueValuesFactory
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:07.147197Z'
content_hash: 00c71675bea8a033df8ff68296031acfd1632243926b32433cb14f5ffa16b621
breadcrumbs: []
parent: null
order: 53
license: null
---

# FacetedUniqueValuesFactory
ts

```ts
type FacetedUniqueValuesFactory<TData> = (table, columnId) => () => Map<any, number>;
```

Defined in: [src/useLegacyTable.ts:200](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L200)
Faceted unique values factory function type from v8 API
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
## Parameters[#](#parameters) <a id="parameters"></a>

### table[#](#table) <a id="table"></a>

Table\<[LegacyFeatures](/table/latest/docs/framework/react/reference/legacy/interfaces/LegacyFeatures), TData\>
### columnId[#](#columnid) <a id="columnid"></a>

string
## Returns[#](#returns) <a id="returns"></a>

() =\> Map\<any, number\>
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/legacy/type-aliases/FacetedUniqueValuesFactory.md)
[NextOverview](/table/latest/docs/overview)