---
title: Column Visibility (React) Guide | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/guide/column-visibility
tech: tanstack-guide
version: adhoc
scraped_at: '2026-12-01T01:34:26.354376Z'
content_hash: 5e49c8f4ec14f2867071284a073eef1c4b53cc79150b00fffd8a4e759781e2c9
breadcrumbs: []
parent: null
order: 9
license: null
---

# Column Visibility (React) Guide

## Examples[#](#examples) <a id="examples"></a>

Want to skip to the implementation? Check out these React examples:
- [Column Visibility](/table/latest/docs/framework/react/examples/column-visibility)

### Column Visibility Setup[#](#column-visibility-setup) <a id="column-visibility-setup"></a>

Here's how you set up your table to use column visibility features. Adding the column visibility feature enables the related APIs.
tsx
```tsx
import {
  useTable,
  tableFeatures,
  columnVisibilityFeature,
} from '@tanstack/react-table'

const features = tableFeatures({ columnVisibilityFeature })

const table = useTable({
  features,
  columns,
  data,
})
```

## Column Visibility (React) Guide[#](#column-visibility-react-guide) <a id="column-visibility-react-guide"></a>

The column visibility feature allows table columns to be hidden or shown dynamically. In v9, add columnVisibilityFeature to your features to enable this. There is a dedicated columnVisibility state and APIs for managing column visibility dynamically.
### Column Visibility State[#](#column-visibility-state) <a id="column-visibility-state"></a>

The columnVisibility state is a map of column IDs to boolean values. A column will be hidden if its ID is present in the map and the value is false. If the column ID is not present in the map, or the value is true, the column will be shown.
If you need to own the columnVisibility state yourself (for example, to persist user preferences), the recommended v9 approach is an external atom passed to the table's atoms option. External atoms give you fine-grained subscriptions anywhere in your app, and other code can read or write the visibility state without re-rendering the component that owns the table.
tsx
```tsx
import { useCreateAtom, useSelector } from '@tanstack/react-store'
import {
  useTable,
  tableFeatures,
  columnVisibilityFeature,
} from '@tanstack/react-table'
import type { ColumnVisibilityState } from '@tanstack/react-table'

const features = tableFeatures({ columnVisibilityFeature })

const columnVisibilityAtom = useCreateAtom<ColumnVisibilityState>({
  columnId1: true,
  columnId2: false, // hide this column by default
  columnId3: true,
})

const columnVisibility = useSelector(columnVisibilityAtom) // subscribe wherever it is needed

const table = useTable({
  features,
  //...
  atoms: {
    columnVisibility: columnVisibilityAtom,
  },
})
```

Alternatively, the v8-style state.columnVisibility plus onColumnVisibilityChange pattern is still supported. It can be convenient for simple integrations or when migrating v8 code, but it is less fine-grained than external atoms. See the [Table State Guide](/table/latest/docs/framework/react/guide/table-state) for a deeper comparison.
tsx
```tsx
const features = tableFeatures({ columnVisibilityFeature })

const [columnVisibility, setColumnVisibility] = useState<ColumnVisibilityState>(
  {
    columnId1: true,
    columnId2: false, // hide this column by default
    columnId3: true,
  },
)

const table = useTable({
  features,
  //...
  state: {
    columnVisibility,
    //...
  },
  onColumnVisibilityChange: setColumnVisibility,
})
```

Alternatively, if you don't need to manage the column visibility state outside of the table, you can still set the initial default column visibility state using the initialState option.
Note
If columnVisibility is provided to both initialState and state, the state initialization will take precedence and initialState will be ignored. Do not provide columnVisibility to both initialState and state, only one or the other.
tsx
```tsx
const features = tableFeatures({ columnVisibilityFeature })

const table = useTable({
  features,
  //...
  initialState: {
    columnVisibility: {
      columnId1: true,
      columnId2: false, // hide this column by default
      columnId3: true,
    },
    //...
  },
})
```

### Disable Hiding Columns[#](#disable-hiding-columns) <a id="disable-hiding-columns"></a>

By default, all columns can be hidden or shown. If you want to prevent certain columns from being hidden, you set the enableHiding column option to false for those columns.
tsx
```tsx
const columns = [
  {
    header: 'ID',
    accessorKey: 'id',
    enableHiding: false, // disable hiding for this column
  },
  {
    header: 'Name',
    accessorKey: 'name', // can be hidden
  },
]
```

### Column Visibility Toggle APIs[#](#column-visibility-toggle-apis) <a id="column-visibility-toggle-apis"></a>

There are several column API methods that are useful for rendering column visibility toggles in the UI.
- column.getCanHide - Useful for disabling the visibility toggle for a column that has enableHiding set to false.
- column.getIsVisible - Useful for setting the initial state of the visibility toggle.
- column.toggleVisibility - Useful for toggling the visibility of a column.
- column.getToggleVisibilityHandler - Shortcut for hooking up the column.toggleVisibility method to a UI event handler.
tsx

```tsx
const columnLabels: Record<string, string> = {
  firstName: 'First Name',
  lastName: 'Last Name',
}

{
  table.getAllColumns().map((column) => (
    <label key={column.id}>
      <input
        checked={column.getIsVisible()}
        disabled={!column.getCanHide()}
        onChange={column.getToggleVisibilityHandler()}
        type="checkbox"
      />
      {columnLabels[column.id] ?? column.id}
    </label>
  ))
}
```

Note
column.columnDef.header is a header render template. It can be a
string, JSX, or a function that needs a header context and should be rendered
with flexRender when you are rendering actual table headers. A column
visibility menu is usually rendering columns rather than header objects, and a
hidden column may not have an active header context. For visibility toggles,
prefer a stable text label such as a custom map of labels keyed by column ID,
typed columnDef.meta (for example column.columnDef.meta.label), or
column.id.
### Column Visibility Aware Table APIs[#](#column-visibility-aware-table-apis) <a id="column-visibility-aware-table-apis"></a>

When you render your header, body, and footer cells, there are a lot of API options available. You may see APIs like table.getAllLeafColumns and row.getAllCells, but if you use these APIs, they will not take column visibility into account. Instead, you need to use the "visible" variants of these APIs, such as table.getVisibleLeafColumns and row.getVisibleCells.
tsx
```tsx
<table>
  <thead>
    <tr>
      {table.getVisibleLeafColumns().map((column) => ( // takes column visibility into account
        //
      ))}
    </tr>
  </thead>
  <tbody>
    {table.getRowModel().rows.map((row) => (
      <tr key={row.id}>
        {row.getVisibleCells().map((cell) => ( // takes column visibility into account
          //
        ))}
      </tr>
    ))}
  </tbody>
</table>
```

If you are using the Header Group APIs, they will already take column visibility into account.
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/guide/column-visibility.md)
[PreviousColumn Resizing](/table/latest/docs/framework/react/guide/column-resizing)
[NextColumn Filtering](/table/latest/docs/framework/react/guide/column-filtering)