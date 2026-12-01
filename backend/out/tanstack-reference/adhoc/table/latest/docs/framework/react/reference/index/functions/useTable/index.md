---
title: useTable | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/functions/useTable
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:00.828492Z'
content_hash: 067229b4ac8ca17dac95e0487fa8da56da1a2381dd32894ad5498c53d8ed63ad
breadcrumbs: []
parent: null
order: 7
license: null
---

# useTable
ts

```ts
function useTable<TFeatures, TData, TSelected>(tableOptions, selector?): ReactTable<TFeatures, TData, TSelected>;
```

Defined in: [src/useTable.ts:149](https://github.com/TanStack/table/blob/main/packages/react-table/src/useTable.ts#L149)
Creates a React table instance backed by TanStack Store atoms.
The optional selector projects from table.store; the selected value is
exposed on table.state and compared shallowly for React re-renders. Omit
the selector to subscribe to every registered table state slice, or pass a
narrower selector and use table.Subscribe lower in the tree for targeted
subscriptions.
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TFeatures[#](#tfeatures) <a id="tfeatures"></a>

TFeatures *extends* TableFeatures
### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
### TSelected[#](#tselected) <a id="tselected"></a>

TSelected = TableState\<TFeatures\>
## Parameters[#](#parameters) <a id="parameters"></a>

### tableOptions[#](#tableoptions) <a id="tableoptions"></a>

TableOptions\<TFeatures, TData\>
### selector?[#](#selector) <a id="selector"></a>

(state) =\> TSelected
## Returns[#](#returns) <a id="returns"></a>

[ReactTable](/table/latest/docs/framework/react/reference/index/type-aliases/ReactTable)\<TFeatures, TData, TSelected\>
## Example[#](#example) <a id="example"></a>
tsx

```tsx
const table = useTable(
  {
    features,
    columns,
    data,
  },
  (state) => ({ pagination: state.pagination }),
)

table.state.pagination
```
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/functions/useTable.md)
[PreviousDebugOptions](/table/latest/docs/reference/index/type-aliases/DebugOptions)
[NextcreateTableHook](/table/latest/docs/framework/react/reference/index/functions/createTableHook)