---
title: FacetedMinMaxValuesFactory | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/legacy/type-aliases/FacetedMinMaxValuesFactory
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:07.822457Z'
content_hash: 72cbd7875cbd490bbd504f61d57b543cfc54e05c4c7bb4304ef33c52d2c3f58c
breadcrumbs: []
parent: null
order: 51
license: null
---

# FacetedMinMaxValuesFactory
ts

```ts
type FacetedMinMaxValuesFactory<TData> = (table, columnId) => () => undefined | [number, number];
```

Defined in: [src/useLegacyTable.ts:192](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L192)
Faceted min/max values factory function type from v8 API
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
## Parameters[#](#parameters) <a id="parameters"></a>

### table[#](#table) <a id="table"></a>

Table\<[LegacyFeatures](/table/latest/docs/framework/react/reference/legacy/interfaces/LegacyFeatures), TData\>
### columnId[#](#columnid) <a id="columnid"></a>

string
## Returns[#](#returns) <a id="returns"></a>

() =\> undefined | \[number, number\]
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/legacy/type-aliases/FacetedMinMaxValuesFactory.md)
[NextOverview](/table/latest/docs/overview)