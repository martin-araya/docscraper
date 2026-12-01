---
title: Expanding (React) Guide | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/guide/expanding
tech: tanstack-guide
version: adhoc
scraped_at: '2026-12-01T01:34:27.848693Z'
content_hash: efca8a613fb83d524be13084ea6381f24426e943f5aafd317c25d9b6dffef839
breadcrumbs: []
parent: null
order: 12
license: null
---

# Expanding (React) Guide

## Examples[#](#examples) <a id="examples"></a>

Want to skip to the implementation? Check out these React examples:
- [Expanding](/table/latest/docs/framework/react/examples/expanding)

### Expanding Setup[#](#expanding-setup) <a id="expanding-setup"></a>

Here's how you set up your table to use expanding features. Adding the expanding feature enables the related APIs. If you use client-side expanding, also set up expandedRowModel after its feature, since row model slots are type-checked.
tsx
```tsx
import {
  useTable,
  tableFeatures,
  rowExpandingFeature,
  createExpandedRowModel,
} from '@tanstack/react-table'

const features = tableFeatures({
  rowExpandingFeature,
  expandedRowModel: createExpandedRowModel(), // if using client-side expanding
  // manualExpanding: true, // if using manual server-side expanding
})

const table = useTable({
  features,
  columns,
  data,
})
```

## Expanding Feature (React) Guide[#](#expanding-feature-react-guide) <a id="expanding-feature-react-guide"></a>

Expanding is a feature that allows you to show and hide additional rows of data related to a specific row. This can be useful in cases where you have hierarchical data and you want to allow users to drill down into the data from a higher level. Or it can be useful for showing additional information related to a row.
### Different use cases for Expanding Features[#](#different-use-cases-for-expanding-features) <a id="different-use-cases-for-expanding-features"></a>

There are multiple use cases for expanding features in TanStack Table that will be discussed below.
1. Expanding sub-rows (child rows, aggregate rows, etc.)
2. Expanding custom UI (detail panels, sub-tables, etc.)

### Enable Client-Side Expanding[#](#enable-client-side-expanding) <a id="enable-client-side-expanding"></a>

To use the client-side expanding features, add the rowExpandingFeature and the expandedRowModel factory to your features:
ts
```ts
import {
  useTable,
  tableFeatures,
  rowExpandingFeature,
  createExpandedRowModel,
} from '@tanstack/react-table'

const features = tableFeatures({
  rowExpandingFeature,
  expandedRowModel: createExpandedRowModel(),
})

const table = useTable({
  features,
  // other options...
})
```

Expanded data can either contain table rows or any other data you want to display. We will discuss how to handle both cases in this guide.
### Table rows as expanded data[#](#table-rows-as-expanded-data) <a id="table-rows-as-expanded-data"></a>

Expanded rows are child rows that inherit the same column structure as their parent rows. If your data object already includes expanded row data, use the getSubRows function to specify these child rows. If your data object does not contain expanded row data, it can be treated as custom expanded data, which is discussed in the next section.
For example, if you have a data object like this:
ts
```ts
type Person = {
  id: number
  name: string
  age: number
  children?: Person[] | undefined
}

const data: Person[] = [
  {
    id: 1,
    name: 'John',
    age: 30,
    children: [
      { id: 2, name: 'Jane', age: 5 },
      { id: 5, name: 'Jim', age: 10 },
    ],
  },
  {
    id: 3,
    name: 'Doe',
    age: 40,
    children: [{ id: 4, name: 'Alice', age: 10 }],
  },
]
```

Then you can use the getSubRows function to return the children array in each row as expanded rows. The table instance will now understand where to look for the sub rows on each row.
ts
```ts
const table = useTable({
  features,
  getSubRows: (row) => row.children, // return the children array as sub-rows
  // other options...
})
```

Note
You can have a complicated getSubRows function, but keep in mind that it will run for every row and every sub-row. This can be expensive if the function is not optimized. Async functions are not supported.
### Custom Expanding UI[#](#custom-expanding-ui) <a id="custom-expanding-ui"></a>

In some cases, you may wish to show extra details or information, which may or may not be part of your table data object, such as expanded data for rows. This kind of expanding row UI has gone by many names over the years including "expandable rows", "detail panels", "sub-components", etc.
By default, the row.getCanExpand() row instance API will return false unless it finds subRows on a row. This can be overridden by implementing your own getRowCanExpand function in the table instance options.
tsx
```tsx
import { Fragment } from 'react'

//...
const table = useTable({
  features,
  getRowCanExpand: (row) => true, // Add your logic to determine if a row can be expanded. True means all rows include expanded data
  // other options...
})
//...
<tbody>
  {table.getRowModel().rows.map((row) => (
    <Fragment key={row.id}>
     {/* Normal row UI */}
      <tr>
        {row.getVisibleCells().map((cell) => (
          <td key={cell.id}>
            <table.FlexRender cell={cell} />
          </td>
        ))}
      </tr>
      {/* If the row is expanded, render the expanded UI as a separate row with a single cell that spans the width of the table */}
      {row.getIsExpanded() && (
        <tr>
          {/* span however many columns the expanded data needs if it does not share the parent row's columns */}
          <td colSpan={row.getAllCells().length}>
            {/* Your custom UI goes here */}
          </td>
        </tr>
      )}
    </Fragment>
  ))}
</tbody>
//...
```

### Expanded rows state[#](#expanded-rows-state) <a id="expanded-rows-state"></a>

If you need access to the expanded state of the rows in other parts of your application, you can own the expanded state slice yourself. The recommended way in v9 is an external atom passed through the atoms table option. Atoms preserve fine-grained subscriptions, and the expanded value can be read anywhere in your app without forcing the component that owns the table to re-render.
ts
```ts
import { useCreateAtom, useSelector } from '@tanstack/react-store'

const expandedAtom = useCreateAtom<ExpandedState>({})

// subscribe to the atom wherever you need the value
const expanded = useSelector(expandedAtom)

const table = useTable({
  features,
  // other options...
  atoms: {
    expanded: expandedAtom, // expanding APIs now update expandedAtom
  },
})
```

Alternatively, the v8-style state.expanded plus onExpandedChange pattern is still supported. It can be convenient for simple integrations or when migrating v8 code, but it is less fine-grained than external atoms. See the [Table State Guide](/table/latest/docs/framework/react/guide/table-state) for a deeper comparison.
ts
```ts
const [expanded, setExpanded] = useState<ExpandedState>({})

const table = useTable({
  features,
  // other options...
  state: {
    expanded,
  },
  onExpandedChange: setExpanded,
})
```

The ExpandedState type is defined as follows:
ts
```ts
type ExpandedState = true | Record<string, boolean>
```

If the ExpandedState is true, it means all rows are expanded. If it's a record, only the rows whose IDs are present as keys in the record and have a value of true are expanded. For example, if the expanded state is \{ row1: true, row2: false \}, it means the row with ID row1 is expanded and the row with ID row2 is not expanded. This state is used by the table to determine which rows are expanded and should display their subRows, if any.
### UI toggling handler for expanded rows[#](#ui-toggling-handler-for-expanded-rows) <a id="ui-toggling-handler-for-expanded-rows"></a>

TanStack table will not add a toggling handler UI for expanded data to your table. You should manually add it within each row's UI to allow users to expand and collapse the row. For example, you can add a button UI within the column definition.
tsx
```tsx
const columns = [
  {
    accessorKey: 'name',
    header: 'Name',
  },
  {
    accessorKey: 'age',
    header: 'Age',
  },
  {
    header: 'Children',
    cell: ({ row }) => {
      return row.getCanExpand() ? (
        <button
          onClick={row.getToggleExpandedHandler()}
          style={{ cursor: 'pointer' }}
        >
          {row.getIsExpanded() ? '👇' : '👉'}
        </button>
      ) : (
        ''
      )
    },
  },
]
```

### Expanding APIs[#](#expanding-apis) <a id="expanding-apis"></a>

Rows expose helpers for reading and toggling their expanded state:
tsx
```tsx
row.getCanExpand()
row.getIsExpanded()
row.getIsAllParentsExpanded()
row.getToggleExpandedHandler()
row.toggleExpanded()
```

The table instance exposes helpers for reading and toggling aggregate expanded state:
tsx
```tsx
table.getCanSomeRowsExpand()
table.getIsAllRowsExpanded()
table.getIsSomeRowsExpanded()
table.getExpandedDepth()
table.getToggleAllRowsExpandedHandler()
table.toggleAllRowsExpanded()
table.resetExpanded()
```

Use table.setExpanded to update the expanded state directly. table.resetExpanded() resets to initialState.expanded, while table.resetExpanded(true) clears the expanded state.
### Filtering Expanded Rows[#](#filtering-expanded-rows) <a id="filtering-expanded-rows"></a>

By default, filtering starts from the parent rows and moves downwards. If a parent row is excluded by the filter, all of its child rows are excluded too. You can change this with the filterFromLeafRows option. When it is enabled, filtering starts from the leaf (child) rows and moves upwards, so a parent row is included in the filtered results as long as at least one of its child or grandchild rows meets the filter criteria. The maxLeafRowFilterDepth option sets the maximum depth of child rows that the filter considers.
ts
```ts
const features = tableFeatures({
  columnFilteringFeature,
  rowExpandingFeature,
  filteredRowModel: createFilteredRowModel(),
  expandedRowModel: createExpandedRowModel(),
  filterFns,
})

//...
const table = useTable({
  features,
  getSubRows: (row) => row.subRows,
  filterFromLeafRows: true, // search through the expanded rows
  maxLeafRowFilterDepth: 1, // limit the depth of the expanded rows that are searched
  // other options...
})
```

### Paginating Expanded Rows[#](#paginating-expanded-rows) <a id="paginating-expanded-rows"></a>

By default, expanded rows are paginated along with the rest of the table (which means expanded rows may span multiple pages). If you want to disable this behavior (which means expanded rows will always render on their parent's page. This also means more rows will be rendered than the set page size) you can use the paginateExpandedRows option.
ts
```ts
const table = useTable({
  features,
  // other options...
  paginateExpandedRows: false,
})
```

### Pinning Expanded Rows[#](#pinning-expanded-rows) <a id="pinning-expanded-rows"></a>

Pinning expanded rows works the same way as pinning regular rows. You can pin expanded rows to the top or bottom of the table. Please refer to the [Row Pinning Guide](/table/latest/docs/framework/react/guide/row-pinning) for more information on row pinning.
### Sorting Expanded Rows[#](#sorting-expanded-rows) <a id="sorting-expanded-rows"></a>

By default, expanded rows are sorted along with the rest of the table.
### Auto Reset Expanded State[#](#auto-reset-expanded-state) <a id="auto-reset-expanded-state"></a>

If you are also using the grouping feature, the expanded state is automatically reset whenever the grouped row model recomputes, such as when the data or the grouping state changes. This default is automatically disabled when manualExpanding is true, but it can be overridden by explicitly assigning a boolean value to the autoResetExpanded table option. There is also a global autoResetAll table option that disables (or enables) every auto-reset behavior at once.
A common reason to set autoResetExpanded: false is editing data while viewing the table (for example, inline cell editing). Every edit updates data, which recomputes the row models and would otherwise collapse the user's expanded rows. If you also use the pagination feature, pair it with autoResetPageIndex: false so the current page is kept as well.
ts
```ts
const table = useTable({
  features,
  // other options...
  autoResetExpanded: false, // keep expanded state when data changes
  // autoResetAll: false, // or turn off all auto resets at once
})
```

### Manual Expanding (server-side)[#](#manual-expanding-server-side) <a id="manual-expanding-server-side"></a>

If you are doing server-side expansion, you can enable manual row expansion by setting the manualExpanding option to true. This means that the getExpandedRowModel will not be used to expand rows and you would be expected to perform the expansion in your own data model.
ts
```ts
const features = tableFeatures({ rowExpandingFeature })

const table = useTable({
  features,
  // other options...
  manualExpanding: true,
})
```
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/guide/expanding.md)
[PreviousGrouping](/table/latest/docs/framework/react/guide/grouping)
[NextPagination](/table/latest/docs/framework/react/guide/pagination)