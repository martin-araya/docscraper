---
title: LegacyFeatures | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/legacy/interfaces/LegacyFeatures
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:07.665576Z'
content_hash: cdc1d0554e307d0432353a6fd7c14bf90c2beb815fccfa08c732b529662346e2
breadcrumbs: []
parent: null
order: 49
license: null
---

# LegacyFeatures

Defined in: [src/useLegacyTable.ts:168](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L168)
Feature set registered by useLegacyTable.
Extends the stock features with the built-in filter, sort, and aggregation
registries so column definitions accept the v8 string identifiers such as
'mean' and 'includesString'.
## Extends[#](#extends) <a id="extends"></a>

- StockFeatures

## Properties[#](#properties) <a id="properties"></a>

### aggregationFns[#](#aggregationfns) <a id="aggregationfns"></a>
ts

```ts
aggregationFns: object;
```

Defined in: [src/useLegacyTable.ts:169](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L169)
#### range[#](#range) <a id="range"></a>
ts

```ts
range: AggregationFnDef<TableFeatures, RowData, unknown, number>;
```

---

### filterFns[#](#filterfns) <a id="filterfns"></a>
ts

```ts
filterFns: object;
```

Defined in: [src/useLegacyTable.ts:170](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L170)
#### startsWithLetter[#](#startswithletter) <a id="startswithletter"></a>
ts

```ts
startsWithLetter: FilterFn<TableFeatures, RowData>;
```

---

### sortFns[#](#sortfns) <a id="sortfns"></a>
ts

```ts
sortFns: object;
```

Defined in: [src/useLegacyTable.ts:171](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L171)
#### byNameLength[#](#bynamelength) <a id="bynamelength"></a>
ts

```ts
byNameLength: SortFn<TableFeatures, RowData>;
```
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/legacy/interfaces/LegacyFeatures.md)
[NextOverview](/table/latest/docs/overview)