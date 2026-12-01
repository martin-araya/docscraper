---
title: Column Sizing (React) Guide | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/guide/column-sizing
tech: tanstack-guide
version: adhoc
scraped_at: '2026-12-01T01:34:25.369506Z'
content_hash: 0aa355225f71ba3a8928f011fcba3b88688d96d52db548780fe1b7c16286d02f
breadcrumbs: []
parent: null
order: 8
license: null
---

# Column Sizing (React) Guide

## Examples[#](#examples) <a id="examples"></a>

Want to skip to the implementation? Check out these React examples:
- [Column Sizing](/table/latest/docs/framework/react/examples/column-sizing)

### Column Sizing Setup[#](#column-sizing-setup) <a id="column-sizing-setup"></a>

Here's how you set up your table to use column sizing features. Adding the column sizing feature enables the related APIs.
tsx
```tsx
import {
  useTable,
  tableFeatures,
  columnSizingFeature,
} from '@tanstack/react-table'

const features = tableFeatures({ columnSizingFeature })

const table = useTable({
  features,
  columns,
  data,
})
```

## Column Sizing (React) Guide[#](#column-sizing-react-guide) <a id="column-sizing-react-guide"></a>

The column sizing feature lets you optionally set the width of each column including min and max widths.
If you want users to dynamically change column widths by dragging column headers, see the [Column Resizing Guide](/table/latest/docs/framework/react/guide/column-resizing).
### Column Widths[#](#column-widths) <a id="column-widths"></a>

Columns by default are given the following measurement options:
tsx
```tsx
export const defaultColumnSizing = {
  size: 150,
  minSize: 20,
  maxSize: Number.MAX_SAFE_INTEGER,
}
```

These defaults can be overridden by both tableOptions.defaultColumn and individual column defs, in that order.
tsx
```tsx
const features = tableFeatures({ columnSizingFeature })

const columns = [
  {
    accessorKey: 'col1',
    size: 270, //set column size for this column
  },
  //...
]

const table = useTable({
  features,
  defaultColumn: {
    size: 200, // starting column size
    minSize: 50, // enforced during column resizing
    maxSize: 500, // enforced during column resizing
  },
  //...
})
```

The column "sizes" are stored in the table state as numbers, and are usually interpreted as pixel unit values, but you can hook up these column sizing values to your css styles however you see fit.
As a headless utility, table logic for column sizing is really only a collection of states that you can apply to your own layouts how you see fit (our example above implements 2 styles of this logic). You can apply these width measurements in a variety of ways:
- semantic table elements or any elements being displayed in a table css mode
- div/span elements or any elements being displayed in a non-table css mode

  - Block level elements with strict widths
  - Absolutely positioned elements with strict widths
  - Flexbox positioned elements with loose widths
  - Grid positioned elements with loose widths
- Really any layout mechanism that can interpolate cell widths into a table structure.

Each of these approaches has its own tradeoffs and limitations which are usually opinions held by a UI/component library or design system, luckily not you 😉.
### Column Sizing APIs[#](#column-sizing-apis) <a id="column-sizing-apis"></a>

Use the column and header APIs to read the calculated size and offsets for rendering. These values come from the columnSizing state and the column definition defaults.
tsx
```tsx
column.getSize()
header.getSize()

column.getStart() // start offset in the current column flow
column.getStart('start')
column.getStart('center')
column.getStart('end')

column.getAfter() // end offset in the current column flow
column.getAfter('start')
column.getAfter('center')
column.getAfter('end')

column.resetSize()
```

The table instance also exposes total size helpers. These are useful when building scroll containers, split pinned-column tables, or CSS variables for column widths.
tsx
```tsx
table.getTotalSize()
table.getStartTotalSize()
table.getCenterTotalSize()
table.getEndTotalSize()
```

If you need to update sizing state directly, use table.setColumnSizing. Use table.resetColumnSizing to reset to initialState.columnSizing, or pass true to reset to the feature default.
tsx
```tsx
table.setColumnSizing({
  firstName: 180,
  age: 80,
})

table.resetColumnSizing()
table.resetColumnSizing(true)
```

### Managing Column Sizing State[#](#managing-column-sizing-state) <a id="managing-column-sizing-state"></a>

If you need to own the columnSizing state yourself (for example, to persist user-set column widths), the recommended v9 approach is an external atom passed to the table's atoms option. External atoms give you fine-grained subscriptions anywhere in your app, and other code can read or write the sizing state without re-rendering the component that owns the table.
tsx
```tsx
import { useCreateAtom, useSelector } from '@tanstack/react-store'
import type { ColumnSizingState } from '@tanstack/react-table'

const features = tableFeatures({ columnSizingFeature })

const columnSizingAtom = useCreateAtom<ColumnSizingState>({})

const columnSizing = useSelector(columnSizingAtom) // subscribe wherever it is needed

const table = useTable({
  features,
  columns,
  data,
  atoms: {
    columnSizing: columnSizingAtom,
  },
})
```

Alternatively, the v8-style state.columnSizing plus onColumnSizingChange pattern is still supported. It can be convenient for simple integrations or when migrating v8 code, but it is less fine-grained than external atoms. See the [Table State Guide](/table/latest/docs/framework/react/guide/table-state) for a deeper comparison.
tsx
```tsx
const features = tableFeatures({ columnSizingFeature })

const [columnSizing, setColumnSizing] = useState<ColumnSizingState>({})

const table = useTable({
  features,
  columns,
  data,
  state: {
    columnSizing,
  },
  onColumnSizingChange: setColumnSizing,
})
```
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/guide/column-sizing.md)
[PreviousColumn Pinning](/table/latest/docs/framework/react/guide/column-pinning)
[NextColumn Resizing](/table/latest/docs/framework/react/guide/column-resizing)