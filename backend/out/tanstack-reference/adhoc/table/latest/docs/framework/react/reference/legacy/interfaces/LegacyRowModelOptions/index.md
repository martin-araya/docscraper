---
title: LegacyRowModelOptions | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/legacy/interfaces/LegacyRowModelOptions
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:05.968029Z'
content_hash: 0ebd50225f320444358210b213ab0573dffe7805751015147e2e3da35758412d
breadcrumbs: []
parent: null
order: 50
license: null
---

# LegacyRowModelOptions

Defined in: [src/useLegacyTable.ts:208](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L208)
Legacy v8-style row model options
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
## Properties[#](#properties) <a id="properties"></a>

### ~~aggregationFns?~~[#](#aggregationfns) <a id="aggregationfns"></a>
ts

```ts
optional aggregationFns?: AggregationFns;
```

Defined in: [src/useLegacyTable.ts:268](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L268)
Additional aggregation functions to apply to the table.
#### Deprecated[#](#deprecated) <a id="deprecated"></a>

Use rowAggregationFeature with the aggregationFns slot instead. Add columnGroupingFeature and groupedRowModel only when grouping rows.
---

### ~~filterFns?~~[#](#filterfns) <a id="filterfns"></a>
ts

```ts
optional filterFns?: FilterFns;
```

Defined in: [src/useLegacyTable.ts:258](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L258)
Additional filter functions to apply to the table.
#### Deprecated[#](#deprecated-2) <a id="deprecated-2"></a>

Use the filteredRowModel/filterFns slots on the features option with createFilteredRowModel() instead.
---

### ~~getCoreRowModel?~~[#](#getcorerowmodel) <a id="getcorerowmodel"></a>
ts

```ts
optional getCoreRowModel?: RowModelFactory<TData>;
```

Defined in: [src/useLegacyTable.ts:213](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L213)
Returns the core row model for the table.
#### Deprecated[#](#deprecated-3) <a id="deprecated-3"></a>

This option is no longer needed in v9. The core row model is always created automatically.
---

### ~~getExpandedRowModel?~~[#](#getexpandedrowmodel) <a id="getexpandedrowmodel"></a>
ts

```ts
optional getExpandedRowModel?: RowModelFactory<TData>;
```

Defined in: [src/useLegacyTable.ts:233](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L233)
Returns the expanded row model for the table.
#### Deprecated[#](#deprecated-4) <a id="deprecated-4"></a>

Use the expandedRowModel slot on the features option with createExpandedRowModel() instead.
---

### ~~getFacetedMinMaxValues?~~[#](#getfacetedminmaxvalues) <a id="getfacetedminmaxvalues"></a>
ts

```ts
optional getFacetedMinMaxValues?: FacetedMinMaxValuesFactory<TData>;
```

Defined in: [src/useLegacyTable.ts:248](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L248)
Returns the faceted min/max values for a column.
#### Deprecated[#](#deprecated-5) <a id="deprecated-5"></a>

Use the facetedMinMaxValues slot on the features option with createFacetedMinMaxValues() instead.
---

### ~~getFacetedRowModel?~~[#](#getfacetedrowmodel) <a id="getfacetedrowmodel"></a>
ts

```ts
optional getFacetedRowModel?: FacetedRowModelFactory<TData>;
```

Defined in: [src/useLegacyTable.ts:243](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L243)
Returns the faceted row model for a column.
#### Deprecated[#](#deprecated-6) <a id="deprecated-6"></a>

Use the facetedRowModel slot on the features option with createFacetedRowModel() instead.
---

### ~~getFacetedUniqueValues?~~[#](#getfaceteduniquevalues) <a id="getfaceteduniquevalues"></a>
ts

```ts
optional getFacetedUniqueValues?: FacetedUniqueValuesFactory<TData>;
```

Defined in: [src/useLegacyTable.ts:253](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L253)
Returns the faceted unique values for a column.
#### Deprecated[#](#deprecated-7) <a id="deprecated-7"></a>

Use the facetedUniqueValues slot on the features option with createFacetedUniqueValues() instead.
---

### ~~getFilteredRowModel?~~[#](#getfilteredrowmodel) <a id="getfilteredrowmodel"></a>
ts

```ts
optional getFilteredRowModel?: RowModelFactory<TData>;
```

Defined in: [src/useLegacyTable.ts:218](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L218)
Returns the filtered row model for the table.
#### Deprecated[#](#deprecated-8) <a id="deprecated-8"></a>

Use the filteredRowModel/filterFns slots on the features option with createFilteredRowModel() instead.
---

### ~~getGroupedRowModel?~~[#](#getgroupedrowmodel) <a id="getgroupedrowmodel"></a>
ts

```ts
optional getGroupedRowModel?: RowModelFactory<TData>;
```

Defined in: [src/useLegacyTable.ts:238](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L238)
Returns the grouped row model for the table.
#### Deprecated[#](#deprecated-9) <a id="deprecated-9"></a>

Use columnGroupingFeature with the groupedRowModel slot and createGroupedRowModel() instead. Add rowAggregationFeature separately when grouped rows aggregate values.
---

### ~~getPaginationRowModel?~~[#](#getpaginationrowmodel) <a id="getpaginationrowmodel"></a>
ts

```ts
optional getPaginationRowModel?: RowModelFactory<TData>;
```

Defined in: [src/useLegacyTable.ts:228](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L228)
Returns the paginated row model for the table.
#### Deprecated[#](#deprecated-10) <a id="deprecated-10"></a>

Use the paginatedRowModel slot on the features option with createPaginatedRowModel() instead.
---

### ~~getSortedRowModel?~~[#](#getsortedrowmodel) <a id="getsortedrowmodel"></a>
ts

```ts
optional getSortedRowModel?: RowModelFactory<TData>;
```

Defined in: [src/useLegacyTable.ts:223](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L223)
Returns the sorted row model for the table.
#### Deprecated[#](#deprecated-11) <a id="deprecated-11"></a>

Use the sortedRowModel/sortFns slots on the features option with createSortedRowModel() instead.
---

### ~~sortFns?~~[#](#sortfns) <a id="sortfns"></a>
ts

```ts
optional sortFns?: SortFns;
```

Defined in: [src/useLegacyTable.ts:263](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L263)
Additional sort functions to apply to the table.
#### Deprecated[#](#deprecated-12) <a id="deprecated-12"></a>

Use the sortedRowModel/sortFns slots on the features option with createSortedRowModel() instead.
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/legacy/interfaces/LegacyRowModelOptions.md)
[PreviousgetFacetedUniqueValues](/table/latest/docs/framework/react/reference/legacy/functions/getFacetedUniqueValues)
[NextLegacyTable](/table/latest/docs/framework/react/reference/legacy/type-aliases/LegacyTable)