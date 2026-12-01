---
title: createTableHook | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/functions/createTableHook
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:03.488118Z'
content_hash: 422a11e71e39fb32e30550f0be3e44fe6bbf8eb0f9b0146e4a1bdf5ec3cf2775
breadcrumbs: []
parent: null
order: 4
license: null
---

# createTableHook
ts

```ts
function createTableHook<TFeatures, TTableComponents, TCellComponents, THeaderComponents>(__namedParameters): CreateTableHookResult<TFeatures, TTableComponents, TCellComponents, THeaderComponents>;
```

Defined in: [src/createTableHook.tsx:692](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L692)
Creates a custom table hook with pre-bound components for composition.
This is the table equivalent of TanStack Form's createFormHook. It allows you to:
- Define features, row models, and default options once, shared across all tables
- Register reusable table, cell, and header components
- Access table/cell/header instances via context in those components
- Get a useAppTable hook that returns an extended table with App wrapper components
- Get a createAppColumnHelper function pre-bound to your features

## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TFeatures[#](#tfeatures) <a id="tfeatures"></a>

TFeatures *extends* TableFeatures
### TTableComponents[#](#ttablecomponents) <a id="ttablecomponents"></a>

TTableComponents *extends* Record\<string, ComponentType\<any\>\>
### TCellComponents[#](#tcellcomponents) <a id="tcellcomponents"></a>

TCellComponents *extends* Record\<string, ComponentType\<any\>\>
### THeaderComponents[#](#theadercomponents) <a id="theadercomponents"></a>

THeaderComponents *extends* Record\<string, ComponentType\<any\>\>
## Parameters[#](#parameters) <a id="parameters"></a>

### \_\_namedParameters[#](#namedparameters) <a id="namedparameters"></a>

[CreateTableHookOptions](/table/latest/docs/framework/react/reference/index/type-aliases/CreateTableHookOptions)\<TFeatures, TTableComponents, TCellComponents, THeaderComponents\>
## Returns[#](#returns) <a id="returns"></a>

[CreateTableHookResult](/table/latest/docs/framework/react/reference/index/interfaces/CreateTableHookResult)\<TFeatures, TTableComponents, TCellComponents, THeaderComponents\>
## Example[#](#example) <a id="example"></a>
tsx

```tsx
// hooks/table.ts
export const {
  useAppTable,
  createAppColumnHelper,
  useTableContext,
  useCellContext,
  useHeaderContext,
} = createTableHook({
  features: tableFeatures({
    rowPaginationFeature,
    rowSortingFeature,
    columnFilteringFeature,
    paginatedRowModel: createPaginatedRowModel(),
    sortedRowModel: createSortedRowModel(),
    filteredRowModel: createFilteredRowModel(),
    sortFns,
    filterFns,
  }),
  tableComponents: { PaginationControls, RowCount },
  cellComponents: { TextCell, NumberCell },
  headerComponents: { SortIndicator, ColumnFilter },
})

// Create column helper with TFeatures already bound
const columnHelper = createAppColumnHelper<Person>()

// components/table-components.tsx
function PaginationControls() {
  const table = useTableContext() // TFeatures already known!
  return <table.Subscribe selector={(s) => s.pagination}>...</table.Subscribe>
}

// features/users.tsx
function UsersTable({ data }: { data: Person[] }) {
  const table = useAppTable({
    columns,
    data, // TData inferred from Person[]
  })

  return (
    <table.AppTable>
      <table>
        <thead>
          {table.getHeaderGroups().map(headerGroup => (
            <tr key={headerGroup.id}>
              {headerGroup.headers.map(h => (
                <table.AppHeader header={h} key={h.id}>
                  {(header) => (
                    <th>
                      <table.FlexRender header={h} />
                      <header.SortIndicator />
                    </th>
                  )}
                </table.AppHeader>
              ))}
            </tr>
          ))}
        </thead>
        <tbody>
          {table.getRowModel().rows.map(row => (
            <tr key={row.id}>
              {row.getAllCells().map(c => (
                <table.AppCell cell={c} key={c.id}>
                  {(cell) => <td><cell.TextCell /></td>}
                </table.AppCell>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
      <table.PaginationControls />
    </table.AppTable>
  )
}
```
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/functions/createTableHook.md)
[PrevioususeTable](/table/latest/docs/framework/react/reference/index/functions/useTable)
[NextReactTable](/table/latest/docs/framework/react/reference/index/type-aliases/ReactTable)