---
title: LegacyReactTable | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/legacy/type-aliases/LegacyReactTable
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:06.648723Z'
content_hash: f34d526d1ea651945a2f50ea6986cbd88f81643a1a3768d85c8c0c762c714e8f
breadcrumbs: []
parent: null
order: 59
license: null
---

# LegacyReactTable
ts

```ts
type LegacyReactTable<TData> = ReactTable<LegacyFeatures, TData, TableState<LegacyFeatures>> & object;
```

Defined in: [src/useLegacyTable.ts:290](https://github.com/TanStack/table/blob/main/packages/react-table/src/useLegacyTable.ts#L290)
Legacy table instance type that includes the v8-style getState() method.
## Type Declaration[#](#type-declaration) <a id="type-declaration"></a>

### ~~getState~~[#](#getstate) <a id="getstate"></a>
ts

```ts
getState: () => TableState<LegacyFeatures>;
```

Returns the current table state.
#### Returns[#](#returns) <a id="returns"></a>

TableState\<[LegacyFeatures](/table/latest/docs/framework/react/reference/legacy/interfaces/LegacyFeatures)\>
#### Deprecated[#](#deprecated) <a id="deprecated"></a>

In v9, access state directly via table.state or use table.state for the full state.
### ~~setState~~[#](#setstate) <a id="setstate"></a>
ts

```ts
setState: (state) => void;
```

Sets the current table state.
#### Parameters[#](#parameters) <a id="parameters"></a>

##### state[#](#state) <a id="state"></a>

TableState\<[LegacyFeatures](/table/latest/docs/framework/react/reference/legacy/interfaces/LegacyFeatures)\>
#### Returns[#](#returns-2) <a id="returns-2"></a>

void
#### Deprecated[#](#deprecated-2) <a id="deprecated-2"></a>

In v9, access state directly via table.baseAtoms
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
## Deprecated[#](#deprecated-3) <a id="deprecated-3"></a>

Use useTable with explicit state selection instead.
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/legacy/type-aliases/LegacyReactTable.md)
[PreviousLegacyTableOptions](/table/latest/docs/framework/react/reference/legacy/type-aliases/LegacyTableOptions)
[NextLegacyColumnDef](/table/latest/docs/framework/react/reference/legacy/type-aliases/LegacyColumnDef)