---
title: Sorting (React) Guide | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/guide/sorting
tech: tanstack-guide
version: adhoc
scraped_at: '2026-12-01T01:34:26.812059Z'
content_hash: c90bd6ccf75d04a66c379e23393c4b10826c3a7efc04771e8cb010fbe42facbb
breadcrumbs: []
parent: null
order: 22
license: null
---

# Sorting (React) Guide

## Examples[#](#examples) <a id="examples"></a>

Want to skip to the implementation? Check out these React examples:
- [Sorting](/table/latest/docs/framework/react/examples/sorting)

### Sorting Setup[#](#sorting-setup) <a id="sorting-setup"></a>

Here's how you set up your table to use sorting features. Adding the sorting feature enables the related APIs. If you use client-side sorting, also set up sortedRowModel after its feature, since row model slots are type-checked.
tsx
```tsx
import {
  useTable,
  tableFeatures,
  rowSortingFeature,
  createSortedRowModel,
  sortFn_alphanumeric,
  sortFn_text,
  sortFn_datetime,
} from '@tanstack/react-table'

const features = tableFeatures({
  rowSortingFeature,
  sortedRowModel: createSortedRowModel(), // if using client-side sorting
  // manualSorting: true, // if using manual server-side sorting
  sortFns: {
    alphanumeric: sortFn_alphanumeric,
    text: sortFn_text,
    datetime: sortFn_datetime,
  },
})

const table = useTable({
  features,
  columns,
  data,
})
```

Note
Spreading the entire built-in registry (sortFns: \{ ...sortFns \}) still works, but it puts every built-in sorting function in your bundle. Registering just the functions you use, or passing a function directly to the sortFn column option, is recommended. The default sortFn: 'auto' resolves to alphanumeric, text, or datetime from the registry based on the column's data type, so register the ones your columns rely on.
## Sorting (React) Guide[#](#sorting-react-guide) <a id="sorting-react-guide"></a>

TanStack Table provides solutions for just about any sorting use-case you might have. This guide will walk you through the various options that you can use to customize the built-in client-side sorting functionality, as well as how to opt out of client-side sorting in favor of manual server-side sorting.
### Sorting State[#](#sorting-state) <a id="sorting-state"></a>

The sorting state is defined as an array of objects with the following shape:
tsx
```tsx
type ColumnSort = {
  id: string
  desc: boolean
}
type SortingState = ColumnSort[]
```

Since the sorting state is an array, it is possible to sort by multiple columns at once. Read more about the multi-sorting customizations down [below](#multi-sorting).
#### Accessing Sorting State[#](#accessing-sorting-state) <a id="accessing-sorting-state"></a>

For reactive reads that should re-render your UI, use table.state.sorting (selected by the useTable selector) or table.Subscribe. In event handlers or other non-render code, you can read the current snapshot with table.atoms.sorting.get(), but this read does not subscribe the component to future changes.
tsx
```tsx
const table = useTable({
  features,
  columns,
  data,
  //...
})

table.state.sorting // reactive read in render
table.atoms.sorting.get() // snapshot read in event handlers
```

However, if you need access to the sorting state outside of the table, you can "control" the sorting state like down below.
#### Controlled Sorting State[#](#controlled-sorting-state) <a id="controlled-sorting-state"></a>

If you need easy access to the sorting state in other parts of your application, you can own the sorting state slice yourself. The recommended way in v9 is an external atom passed through the atoms table option. Atoms preserve fine-grained subscriptions, and the sorting value can be used elsewhere (such as in a query key for server-side sorting) without forcing the component that owns the table to re-render.
tsx
```tsx
import { useCreateAtom, useSelector } from '@tanstack/react-store'

const sortingAtom = useCreateAtom<SortingState>([]) // can set initial sorting state here

// subscribe to the atom wherever you need the value (e.g. for a query key)
const sorting = useSelector(sortingAtom)

const table = useTable({
  features,
  columns,
  data,
  //...
  atoms: {
    sorting: sortingAtom, // table sorting APIs now update sortingAtom
  },
})
```

Alternatively, the v8-style state.sorting plus onSortingChange pattern is still supported. It can be convenient for simple integrations or when migrating v8 code, but it is less fine-grained than external atoms. See the [Table State Guide](/table/latest/docs/framework/react/guide/table-state) for a deeper comparison.
tsx
```tsx
const [sorting, setSorting] = useState<SortingState>([])
//...
const table = useTable({
  features,
  columns,
  data,
  //...
  state: {
    sorting,
  },
  onSortingChange: setSorting,
})
```

#### Initial Sorting State[#](#initial-sorting-state) <a id="initial-sorting-state"></a>

If you do not need to control the sorting state in your own state management or scope, but you still want to set an initial sorting state, you can use the initialState table option instead of state.
tsx
```tsx
const table = useTable({
  features,
  columns,
  data,
  //...
  initialState: {
    sorting: [
      {
        id: 'name',
        desc: true, // sort by name in descending order by default
      },
    ],
  },
})
```

Note
Do not use both initialState.sorting and state.sorting at the same time, as the controlled state.sorting value will override the initialState.sorting.
### Client-Side vs Server-Side Sorting[#](#client-side-vs-server-side-sorting) <a id="client-side-vs-server-side-sorting"></a>

Sorting should operate over the same dataset as filtering and pagination. If the server returns only a page or filtered subset, client-side sorting sorts only those loaded rows, not the full dataset.
See the [Client-Side vs Server-Side Guide](/table/latest/docs/guide/client-side-vs-server-side) for the full decision framework and the cases where mixing client-side and server-side operations is intentional.
The client-side sorted row model also invokes the page-index auto-reset hook when sorting inputs change. Whether the page index resets depends on the autoResetPageIndex, autoResetAll, and manualPagination options. If sorting is manual and this row model is omitted or bypassed, a sorting state change does not invoke that hook, so reset server-side pagination in the sorting change handler when needed.
### Manual Server-Side Sorting[#](#manual-server-side-sorting) <a id="manual-server-side-sorting"></a>

If you plan to just use your own server-side sorting in your back-end logic, you do not need to provide a sorted row model. But if you have provided a sorted row model, but you want to disable it, you can use the manualSorting table option.
tsx
```tsx
import { useCreateAtom, useSelector } from '@tanstack/react-store'

const features = tableFeatures({ rowSortingFeature }) // feature needed for sorting state/APIs

const sortingAtom = useCreateAtom<SortingState>([])

// subscribe to the sorting state for your server-side query
const sorting = useSelector(sortingAtom)
//...
const table = useTable({
  features,
  columns,
  data,
  manualSorting: true, // use pre-sorted row model instead of sorted row model
  atoms: {
    sorting: sortingAtom,
  },
})
```

Hoisting the sorting state into your own scope (with an external atom or the state.sorting plus onSortingChange pattern) is covered in the [Controlled Sorting State](#controlled-sorting-state) section above.
Note
When manualSorting is set to true, the table will assume that the data that you provide is already sorted, and will not apply any sorting to it.
### Client-Side Sorting[#](#client-side-sorting) <a id="client-side-sorting"></a>

To implement client-side sorting, add the rowSortingFeature and the sortedRowModel factory to your features. Import createSortedRowModel and the individual sorting functions you use from TanStack Table:
tsx
```tsx
import {
  useTable,
  tableFeatures,
  rowSortingFeature,
  createSortedRowModel,
  sortFn_alphanumeric,
  sortFn_text,
  sortFn_datetime,
} from '@tanstack/react-table'

const features = tableFeatures({
  rowSortingFeature,
  sortedRowModel: createSortedRowModel(),
  sortFns: {
    alphanumeric: sortFn_alphanumeric,
    text: sortFn_text,
    datetime: sortFn_datetime,
  },
})

const table = useTable({
  features,
  columns,
  data,
})
```

### Sorting RowModelFns[#](#sorting-rowmodelfns) <a id="sorting-rowmodelfns"></a>

The default sorting function for all columns is inferred from the data type of the column. However, it can be useful to define the exact sorting function that you want to use for a specific column, especially if any of your data is nullable or not a standard data type.
You can determine a custom sorting function on a per-column basis using the sortFn column option.
By default, there are 6 built-in sorting functions to choose from:
- alphanumeric - Sorts by mixed alphanumeric values without case-sensitivity. Slower, but more accurate if your strings contain numbers that need to be naturally sorted.
- alphanumericCaseSensitive - Sorts by mixed alphanumeric values with case-sensitivity. Slower, but more accurate if your strings contain numbers that need to be naturally sorted.
- text - Sorts by text/string values without case-sensitivity. Faster, but less accurate if your strings contain numbers that need to be naturally sorted.
- textCaseSensitive - Sorts by text/string values with case-sensitivity. Faster, but less accurate if your strings contain numbers that need to be naturally sorted.
- datetime - Sorts by time, use this if your values are Date objects.
- basic - Sorts using a basic/standard a \> b ? 1 : a \< b ? -1 : 0 comparison. This is the fastest sorting function, but may not be the most accurate.

You can also define your own custom sorting functions, either inline as the sortFn column option, or by name in the sorting function registry that you pass to createSortedRowModel.
#### Custom Sorting Functions[#](#custom-sorting-functions) <a id="custom-sorting-functions"></a>

Whether you register a custom sorting function in the registry passed to createSortedRowModel or pass it directly as a sortFn column option, it should have the following signature:
tsx
```tsx
//optionally use the SortFn to infer the parameter types
const myCustomSortFn: SortFn<TFeatures, TData> = (
  rowA: Row<TFeatures, TData>,
  rowB: Row<TFeatures, TData>,
  columnId: string,
) => {
  return //-1, 0, or 1 - access any row data using rowA.original and rowB.original
}
```

Note
The comparison function does not need to take whether or not the column is in descending or ascending order into account. The row models will take care of that logic. sortFn functions only need to provide a consistent comparison.
Every sorting function receives 2 rows and a column ID and is expected to compare the two rows using the column ID to return -1, 0, or 1 in ascending order. Here's a cheat sheet:
```mermaid
block-beta
columns 2
  h_0["<b>Return</b>"]
  h_1["<b>Ascending Order</b>"]
  c_0_0["-1"]
  c_0_1["a \< b"]
  c_1_0["0"]
  c_1_1["a === b"]
  c_2_0["1"]
  c_2_1["a \> b"]
```

| Return | Ascending Order |
|---|---|
| -1 | a \< b |
| 0 | a === b |
| 1 | a \> b |

tsx

```tsx
const myCustomSortFn: SortFn<typeof features, MyData> = (
  rowA,
  rowB,
  columnId,
) =>
  rowA.original[columnId] > rowB.original[columnId]
    ? 1
    : rowA.original[columnId] < rowB.original[columnId]
      ? -1
      : 0

const features = tableFeatures({
  rowSortingFeature,
  sortedRowModel: createSortedRowModel(),
  sortFns: {
    alphanumeric: sortFn_alphanumeric,
    datetime: sortFn_datetime,
    myCustomSortFn,
  },
})

const columns = [
  {
    header: () => 'Name',
    accessorKey: 'name',
    sortFn: 'alphanumeric', // use built-in sorting function by name
  },
  {
    header: () => 'Age',
    accessorKey: 'age',
    sortFn: 'myCustomSortFn', // reference a custom sorting function registered in features
  },
  {
    header: () => 'Birthday',
    accessorKey: 'birthday',
    sortFn: 'datetime', // recommended for date columns
  },
  {
    header: () => 'Profile',
    accessorKey: 'profile',
    // use custom sorting function directly
    sortFn: (rowA, rowB, columnId) => {
      return rowA.original.someProperty - rowB.original.someProperty
    },
  },
]
//...
const table = useTable({
  features,
  columns,
  data,
})
```

>
> **TypeScript Note:** For sortFn: 'myCustomSortFn' string references to typecheck, register the function in the sortFns slot on tableFeatures (as shown above). Alternatively, skip the registry entirely by passing the function directly to the sortFn column option.

#### Customize Sorting Function Behavior[#](#customize-sorting-function-behavior) <a id="customize-sorting-function-behavior"></a>

Sorting functions support an optional "hanging" property:
- sortFn.resolveDataValue - normalizes each row's value before the two sides are compared. It is honored by every sorting function built with the constructSortFn helper, which includes all built-in sorting functions.

The constructSortFn helper builds a sorting function from a value-level comparator (sort) plus that optional resolver. Keeping the comparison in sort and the normalization in resolveDataValue means a variant of an existing sorting function only has to swap the resolver. The definition is attached to the returned function, so you can spread any sorting function built with constructSortFn and override only what differs.
For example, a version of alphanumeric that ignores diacritics, so that "Éric Bernard" sorts next to "Eric Brandon" instead of after "Zak O'Sullivan":
tsx
```tsx
const stripDiacritics = (value: string) =>
  value.normalize('NFD').replace(/\p{Diacritic}/gu, '')

const alphanumericIgnoreDiacritics = constructSortFn({
  ...sortFn_alphanumeric, // reuse the comparator
  resolveDataValue: (value) =>
    stripDiacritics(sortFn_alphanumeric.resolveDataValue!(value)),
})

const features = tableFeatures({
  rowSortingFeature,
  sortedRowModel: createSortedRowModel(),
  sortFns: { alphanumeric: sortFn_alphanumeric, alphanumericIgnoreDiacritics },
})
```

The same pattern works when defining a new sorting function from scratch:
tsx
```tsx
const byLastName = constructSortFn({
  sort: (dataValueA, dataValueB) =>
    dataValueA === dataValueB ? 0 : dataValueA > dataValueB ? 1 : -1,
  resolveDataValue: (value) =>
    String(value ?? '')
      .split(' ')
      .at(-1) ?? '',
})
```

### Customize Sorting[#](#customize-sorting) <a id="customize-sorting"></a>

There are a lot of table and column options that you can use to further customize the sorting UX and behavior.
#### Disable Sorting[#](#disable-sorting) <a id="disable-sorting"></a>

You can disable sorting for either a specific column or the entire table using the enableSorting column option or table option.
tsx
```tsx
const columns = [
  {
    header: () => 'ID',
    accessorKey: 'id',
    enableSorting: false, // disable sorting for this column
  },
  {
    header: () => 'Name',
    accessorKey: 'name',
  },
  //...
]
//...
const table = useTable({
  features,
  columns,
  data,
  enableSorting: false, // disable sorting for the entire table
})
```

#### Sorting Direction[#](#sorting-direction) <a id="sorting-direction"></a>

By default, the first sorting direction when cycling through the sorting for a column using the toggleSorting APIs is ascending for string columns and descending for number columns. You can change this behavior with the sortDescFirst column option or table option.
tsx
```tsx
const columns = [
  {
    header: () => 'Name',
    accessorKey: 'name',
    sortDescFirst: true, //sort by name in descending order first (default is ascending for string columns)
  },
  {
    header: () => 'Age',
    accessorKey: 'age',
    sortDescFirst: false, //sort by age in ascending order first (default is descending for number columns)
  },
  //...
]
//...
const table = useTable({
  features,
  columns,
  data,
  sortDescFirst: true, //sort by all columns in descending order first (default is ascending for string columns and descending for number columns)
})
```

Note
You may want to explicitly set the sortDescFirst column option on any columns that have nullable values. The table may not be able to properly determine if a column is a number or a string if it contains nullable values.
#### Invert Sorting[#](#invert-sorting) <a id="invert-sorting"></a>

Inverting sorting is not the same as changing the default sorting direction. If invertSorting column option is true for a column, then the "desc/asc" sorting states will still cycle like normal, but the actual sorting of the rows will be inverted. This is useful for values that have an inverted best/worst scale where lower numbers are better, e.g. a ranking (1st, 2nd, 3rd) or golf-like scoring.
tsx
```tsx
const columns = [
  {
    header: () => 'Rank',
    accessorKey: 'rank',
    invertSorting: true, // invert the sorting for this column. 1st -> 2nd -> 3rd -> ... even if "desc" sorting is applied
  },
  //...
]
```

#### Sort Undefined Values[#](#sort-undefined-values) <a id="sort-undefined-values"></a>

Any undefined values will be sorted to the beginning or end of the list based on the sortUndefined column option or table option. You can customize this behavior for your specific use-case.
If not specified, the default value for sortUndefined is 1, and undefined values will be sorted with lower priority (descending), if ascending, undefined will appear on the end of the list.
- 'first' - Undefined values will be pushed to the beginning of the list
- 'last' - Undefined values will be pushed to the end of the list
- false - Undefined values will be passed to the sorting function like any other value with no special handling; the sorting function is responsible for handling them
- -1 - Undefined values will be sorted with higher priority (ascending) (if ascending, undefined will appear on the beginning of the list)
- 1 - Undefined values will be sorted with lower priority (descending) (if ascending, undefined will appear on the end of the list)

Note
'first' and 'last' options are available in v9.
tsx
```tsx
const columns = [
  {
    header: () => 'Rank',
    accessorKey: 'rank',
    sortUndefined: -1, // 'first' | 'last' | 1 | -1 | false
  },
]
```

#### Sorting Removal[#](#sorting-removal) <a id="sorting-removal"></a>

By default, the ability to remove sorting while cycling through the sorting states for a column is enabled. You can disable this behavior using the enableSortingRemoval table option. This behavior is useful if you want to ensure that at least one column is always sorted.
The default behavior when using either the getToggleSortingHandler or toggleSorting APIs is to cycle through the sorting states like this (the first direction depends on the column's data type and the sortDescFirst option, as discussed [above](#sorting-direction); a string column is shown here):
'none' -\> 'asc' -\> 'desc' -\> 'none' -\> 'asc' -\> 'desc' -\> ...
If you disable sorting removal, the 'none' state is skipped after the first sort:
'none' -\> 'asc' -\> 'desc' -\> 'asc' -\> 'desc' -\> ...
Once a column is sorted and enableSortingRemoval is false, toggling the sorting on that column will never remove the sorting. However, if the user sorts by another column and it is not a multi-sort event, then the sorting will be removed from the previous column and just applied to the new column.
>
> Set enableSortingRemoval to false if you want to ensure that at least one column is always sorted.
tsx

```tsx
const table = useTable({
  features,
  columns,
  data,
  enableSortingRemoval: false, // disable the ability to remove sorting on columns (sorting can never return to 'none' once applied)
})
```

#### Multi-Sorting[#](#multi-sorting) <a id="multi-sorting"></a>

Sorting by multiple columns at once is enabled by default if using the column.getToggleSortingHandler API. If the user holds the Shift key while clicking on a column header, the table will sort by that column in addition to the columns that are already sorted. If you use the column.toggleSorting API, you have to manually pass in whether or not to use multi-sorting. (column.toggleSorting(desc, multi)).
##### Disable Multi-Sorting[#](#disable-multi-sorting) <a id="disable-multi-sorting"></a>

You can disable multi-sorting for either a specific column or the entire table using the enableMultiSort column option or table option. Disabling multi-sorting for a specific column will replace all existing sorting with the new column's sorting.
tsx
```tsx
const columns = [
  {
    header: () => 'Created At',
    accessorKey: 'createdAt',
    enableMultiSort: false, // always sort by just this column if sorting by this column
  },
  //...
]
//...
const table = useTable({
  features,
  columns,
  data,
  enableMultiSort: false, // disable multi-sorting for the entire table
})
```

##### Customize Multi-Sorting Trigger[#](#customize-multi-sorting-trigger) <a id="customize-multi-sorting-trigger"></a>

By default, the Shift key is used to trigger multi-sorting. You can change this behavior with the isMultiSortEvent table option. You can even specify that all sorting events should trigger multi-sorting by returning true from the custom function.
tsx
```tsx
const table = useTable({
  features,
  columns,
  data,
  isMultiSortEvent: (e) => true, // normal click triggers multi-sorting
  //or
  isMultiSortEvent: (e) => e.ctrlKey || e.shiftKey, // also use the `Ctrl` key to trigger multi-sorting
})
```

##### Multi-Sorting Limit[#](#multi-sorting-limit) <a id="multi-sorting-limit"></a>

By default, there is no limit to the number of columns that can be sorted at once. You can set a limit using the maxMultiSortColCount table option.
tsx
```tsx
const table = useTable({
  features,
  columns,
  data,
  maxMultiSortColCount: 3, // only allow 3 columns to be sorted at once
})
```

##### Multi-Sorting Removal[#](#multi-sorting-removal) <a id="multi-sorting-removal"></a>

By default, the ability to remove multi-sorts is enabled. You can disable this behavior using the enableMultiRemove table option.
tsx
```tsx
const table = useTable({
  features,
  columns,
  data,
  enableMultiRemove: false, // disable the ability to remove multi-sorts
})
```

### Reset Sorting When Data Changes[#](#reset-sorting-when-data-changes) <a id="reset-sorting-when-data-changes"></a>

Sorting state is preserved when the data option changes by default. Set autoResetSorting: true to reset sorting whenever a new data reference is processed. The reset restores initialState.sorting, or an empty sorting state when no initial value was provided.
This option responds only to data changes. Changing sorting, filters, or grouping does not trigger it. The global autoResetAll option overrides autoResetSorting when explicitly set.
Be careful when combining this option with manual/server-side sorting: a server response normally replaces data, so enabling the reset can immediately clear the sorting state that requested that response.
### Sorting APIs[#](#sorting-apis) <a id="sorting-apis"></a>

There are a lot of sorting related APIs that you can use to hook up to your UI or other logic. Here is a list of all of the sorting APIs and some of their use-cases.
- table.setSorting - Set the sorting state directly.
- table.resetSorting - Reset the sorting state to the initial state or clear it.
- column.getCanSort - Useful for enabling/disabling the sorting UI for a column.
- column.getIsSorted - Useful for showing a visual sorting indicator for a column.
- column.getToggleSortingHandler - Useful for hooking up the sorting UI for a column. Add to a sort arrow (icon button), menu item, or simply the entire column header cell. This handler will call column.toggleSorting with the correct parameters.
- column.toggleSorting - Useful for hooking up the sorting UI for a column. If using instead of column.getToggleSortingHandler, you have to manually pass in whether or not to use multi-sorting. (column.toggleSorting(desc, multi))
- column.clearSorting - Useful for a "clear sorting" button or menu item for a specific column.
- column.getNextSortingOrder - Useful for showing which direction the column will sort by next. (asc/desc/clear in a tooltip/menu item/aria-label or something)
- column.getFirstSortDir - Useful for showing which direction the column will sort by first. (asc/desc in a tooltip/menu item/aria-label or something)
- column.getAutoSortDir - Determines whether the first sorting direction will be ascending or descending for a column.
- column.getAutoSortFn - Used internally to find the default sorting function for a column if none is specified.
- column.getSortFn - Returns the exact sorting function being used for a column.
- column.getCanMultiSort - Useful for enabling/disabling the multi-sorting UI for a column.
- column.getSortIndex - Useful for showing a badge or indicator of the column's sort order in a multi-sort scenario. i.e. whether or not it is the first, second, third, etc. column to be sorted.
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/guide/sorting.md)
[PreviousRow Selection](/table/latest/docs/framework/react/guide/row-selection)
[NextVirtualization](/table/latest/docs/framework/react/guide/virtualization)