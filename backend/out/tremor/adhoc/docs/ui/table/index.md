---
title: Table - Tremor
source_url: https://www.tremor.so/docs/ui/table
tech: tremor
version: adhoc
scraped_at: '2026-11-30T21:39:26.005770Z'
content_hash: b8e9ca79b66193ca8298ad1cc63fc5ac306d6619dc29d36d00924e8c6e54901b
breadcrumbs: []
parent: null
order: 30
license: null
source_type: file
extracted_at: '2026-11-30T21:39:26.005770+00:00'
---

UI
# Table

Display data efficiently in a column and row format.
[GitHub](https://github.com/tremorlabs/tremor/tree/main/src/components/Table)
Preview
Code
```mermaid
block-beta
columns 5
  h_0["<b>Name</b>"]
  h_1["<b>Sales ($)</b>"]
  h_2["<b>Region</b>"]
  h_3["<b>Status</b>"]
  h_4["<b>Working Hours (h)</b>"]
  c_0_0["Peter McCrown"]
  c_0_1["1,000,000"]
  c_0_2["Region A"]
  c_0_3["overperforming"]
  c_0_4["100"]
  c_1_0["Jon Mueller"]
  c_1_1["2,202,000"]
  c_1_2["Region B"]
  c_1_3["overperforming"]
  c_1_4["110"]
  c_2_0["Peter Federer"]
  c_2_1["1,505,000"]
  c_2_2["Region C"]
  c_2_3["underperforming"]
  c_2_4["90"]
  c_3_0["Maxime Bujet"]
  c_3_1["500,000"]
  c_3_2["Region D"]
  c_3_3["overperforming"]
  c_3_4["92"]
  c_4_0["Emma Nelly"]
  c_4_1["600,000"]
  c_4_2["Region E"]
  c_4_3["underperforming"]
  c_4_4["95"]
  c_5_0["4,642"]
  c_5_1["497"]
  c_5_2["-"]
  c_5_3["-"]
  c_5_4["-"]
```

| Name | Sales ($) | Region | Status | Working Hours (h) |
|---|---|---|---|---|
| Peter McCrown | 1,000,000 | Region A | overperforming | 100 |
| Jon Mueller | 2,202,000 | Region B | overperforming | 110 |
| Peter Federer | 1,505,000 | Region C | underperforming | 90 |
| Maxime Bujet | 500,000 | Region D | overperforming | 92 |
| Emma Nelly | 600,000 | Region E | underperforming | 95 |
| 4,642 | 497 |  |  |  |


```tsx
import {  Table,  TableBody,  TableCaption,  TableCell,  TableFoot,  TableHead,  TableHeaderCell,  TableRoot,  TableRow,} from "@/components/Table"
export function TableHero() {  const data: Array<{    id: number    name: string    sales: string    region: string    status: string    deltaType: string    hours: number  }> = [    {      id: 1,      name: "Peter McCrown",      sales: "1,000,000",      region: "Region A",      status: "overperforming",      deltaType: "moderateIncrease",      hours: 100,    },    {      id: 2,      name: "Jon Mueller",      sales: "2,202,000",      region: "Region B",      status: "overperforming",      deltaType: "moderateIncrease",      hours: 110,    },    {      id: 3,      name: "Peter Federer",      sales: "1,505,000",      region: "Region C",      status: "underperforming",      deltaType: "moderateDecrease",      hours: 90,    },    {      id: 4,      name: "Maxime Bujet",      sales: "500,000",      region: "Region D",      status: "overperforming",      deltaType: "moderateDecrease",      hours: 92,    },    {      id: 5,      name: "Emma Nelly",      sales: "600,000",      region: "Region E",      status: "underperforming",      deltaType: "moderateDecrease",      hours: 95,    },  ]  return (    <TableRoot>      <Table>        <TableCaption>Recent invoices.</TableCaption>        <TableHead>          <TableRow>            <TableHeaderCell>Name</TableHeaderCell>            <TableHeaderCell>Sales ($)</TableHeaderCell>            <TableHeaderCell>Region</TableHeaderCell>            <TableHeaderCell>Status</TableHeaderCell>            <TableHeaderCell className="text-right">              Working Hours (h)            </TableHeaderCell>          </TableRow>        </TableHead>        <TableBody>          {data.map((item) => (            <TableRow key={item.id}>              <TableCell>{item.name}</TableCell>              <TableCell className="text-right">{item.sales}</TableCell>              <TableCell>{item.region}</TableCell>              <TableCell>{item.status}</TableCell>              <TableCell className="text-right">{item.hours}</TableCell>            </TableRow>          ))}        </TableBody>        <TableFoot>          <TableRow>            <TableHeaderCell colSpan={2} scope="row" className="text-right">              4,642            </TableHeaderCell>            <TableHeaderCell colSpan={3} scope="row" className="text-right">              497            </TableHeaderCell>          </TableRow>        </TableFoot>      </Table>    </TableRoot>  )}
```

## [](#installation)Installation <a id="installation"></a>

1. 
1. 1

### [](#add-component)Add component: <a id="add-component"></a>
1. Copy and paste the code into your project’s component directory. Do not forget to update the import paths.

```tsx
// Tremor Table [v1.0.0]
import React from "react"
import { cx } from "@/lib/utils"
const TableRoot = React.forwardRef<  HTMLDivElement,  React.HTMLAttributes<HTMLDivElement>>(({ className, children, ...props }, forwardedRef) => (  <div    ref={forwardedRef}    // Activate if table is used in a float environment    // className="flow-root"  >    <div      // make table scrollable on mobile      className={cx("w-full overflow-auto whitespace-nowrap", className)}      {...props}    >      {children}    </div>  </div>))
TableRoot.displayName = "TableRoot"
const Table = React.forwardRef<  HTMLTableElement,  React.TableHTMLAttributes<HTMLTableElement>>(({ className, ...props }, forwardedRef) => (  <table    ref={forwardedRef}    tremor-id="tremor-raw"    className={cx(      // base      "w-full caption-bottom border-b",      // border color      "border-gray-200 dark:border-gray-800",      className,    )}    {...props}  />))
Table.displayName = "Table"
const TableHead = React.forwardRef<  HTMLTableSectionElement,  React.HTMLAttributes<HTMLTableSectionElement>>(({ className, ...props }, forwardedRef) => (  <thead ref={forwardedRef} className={cx(className)} {...props} />))
TableHead.displayName = "TableHead"
const TableHeaderCell = React.forwardRef<  HTMLTableCellElement,  React.ThHTMLAttributes<HTMLTableCellElement>>(({ className, ...props }, forwardedRef) => (  <th    ref={forwardedRef}    className={cx(      // base      "border-b px-4 py-3.5 text-left text-sm font-semibold",      // text color      "text-gray-900 dark:text-gray-50",      // border color      "border-gray-200 dark:border-gray-800",      className,    )}    {...props}  />))
TableHeaderCell.displayName = "TableHeaderCell"
const TableBody = React.forwardRef<  HTMLTableSectionElement,  React.HTMLAttributes<HTMLTableSectionElement>>(({ className, ...props }, forwardedRef) => (  <tbody    ref={forwardedRef}    className={cx(      // base      "divide-y",      // divide color      "divide-gray-200 dark:divide-gray-800",      className,    )}    {...props}  />))
TableBody.displayName = "TableBody"
const TableRow = React.forwardRef<  HTMLTableRowElement,  React.HTMLAttributes<HTMLTableRowElement>>(({ className, ...props }, forwardedRef) => (  <tr    ref={forwardedRef}    className={cx(      "[&_td:last-child]:pr-4 [&_th:last-child]:pr-4",      "[&_td:first-child]:pl-4 [&_th:first-child]:pl-4",      className,    )}    {...props}  />))
TableRow.displayName = "TableRow"
const TableCell = React.forwardRef<  HTMLTableCellElement,  React.TdHTMLAttributes<HTMLTableCellElement>>(({ className, ...props }, forwardedRef) => (  <td    ref={forwardedRef}    className={cx(      // base      "p-4 text-sm",      // text color      "text-gray-600 dark:text-gray-400",      className,    )}    {...props}  />))
TableCell.displayName = "TableCell"
const TableFoot = React.forwardRef<  HTMLTableSectionElement,  React.HTMLAttributes<HTMLTableSectionElement>>(({ className, ...props }, forwardedRef) => {  return (    <tfoot      ref={forwardedRef}      className={cx(        // base        "border-t text-left font-medium",        // text color        "text-gray-900 dark:text-gray-50",        // border color        "border-gray-200 dark:border-gray-800",        className,      )}      {...props}    />  )})
TableFoot.displayName = "TableFoot"
const TableCaption = React.forwardRef<  HTMLTableCaptionElement,  React.HTMLAttributes<HTMLTableCaptionElement>>(({ className, ...props }, forwardedRef) => (  <caption    ref={forwardedRef}    className={cx(      // base      "mt-3 px-3 text-center text-sm",      // text color      "text-gray-500 dark:text-gray-500",      className,    )}    {...props}  />))
TableCaption.displayName = "TableCaption"
export {  Table,  TableBody,  TableCaption,  TableCell,  TableFoot,  TableHead,  TableHeaderCell,  TableRoot,  TableRow,}
```

## [](#example-table-with-badges)Example: Table with Badges <a id="example-table-with-badges"></a>
Preview
Code

### Workspaces

Overview of all registered workspaces within your organization.
```mermaid
block-beta
columns 7
  h_0["<b>Workspace</b>"]
  h_1["<b>Owner</b>"]
  h_2["<b>Status</b>"]
  h_3["<b>Region</b>"]
  h_4["<b>Capacity</b>"]
  h_5["<b>Costs</b>"]
  h_6["<b>Last edited</b>"]
  c_0_0["sales\_by\_day\_api"]
  c_0_1["John Doe"]
  c_0_2["Live"]
  c_0_3["US-West 1"]
  c_0_4["99%"]
  c_0_5["$3,509.00"]
  c_0_6["23/09/2023 13:00"]
  c_1_0["marketing\_campaign"]
  c_1_1["Jane Smith"]
  c_1_2["Live"]
  c_1_3["US-East 2"]
  c_1_4["80%"]
  c_1_5["$5,720.00"]
  c_1_6["22/09/2023 10:45"]
  c_2_0["test\_environment"]
  c_2_1["David Clark"]
  c_2_2["Inactive"]
  c_2_3["EU-Central 1"]
  c_2_4["40%"]
  c_2_5["$800.00"]
  c_2_6["25/09/2023 16:20"]
  c_3_0["sales\_campaign"]
  c_3_1["Jane Smith"]
  c_3_2["Live"]
  c_3_3["US-East 2"]
  c_3_4["80%"]
  c_3_5["$5,720.00"]
  c_3_6["22/09/2023 10:45"]
  c_4_0["development\_env"]
  c_4_1["Mike Johnson"]
  c_4_2["Inactive"]
  c_4_3["EU-West 1"]
  c_4_4["60%"]
  c_4_5["$4,200.00"]
  c_4_6["21/09/2023 14:30"]
  c_5_0["new\_workspace\_1"]
  c_5_1["Alice Brown"]
  c_5_2["Inactive"]
  c_5_3["US-West 2"]
  c_5_4["75%"]
  c_5_5["$2,100.00"]
  c_5_6["24/09/2023 09:15"]
```

| Workspace | Owner | Status | Region | Capacity | Costs | Last edited |
|---|---|---|---|---|---|---|
| sales\_by\_day\_api | John Doe | Live | US-West 1 | 99% | $3,509.00 | 23/09/2023 13:00 |
| marketing\_campaign | Jane Smith | Live | US-East 2 | 80% | $5,720.00 | 22/09/2023 10:45 |
| test\_environment | David Clark | Inactive | EU-Central 1 | 40% | $800.00 | 25/09/2023 16:20 |
| sales\_campaign | Jane Smith | Live | US-East 2 | 80% | $5,720.00 | 22/09/2023 10:45 |
| development\_env | Mike Johnson | Inactive | EU-West 1 | 60% | $4,200.00 | 21/09/2023 14:30 |
| new\_workspace\_1 | Alice Brown | Inactive | US-West 2 | 75% | $2,100.00 | 24/09/2023 09:15 |


```tsx
import { Badge } from "@/components/Badge"import {  Table,  TableBody,  TableCell,  TableHead,  TableHeaderCell,  TableRoot,  TableRow,} from "@/components/Table"
export function TableExample() {  const data: Array<{    workspace: string    owner: string    status: string    costs: string    region: string    capacity: string    lastEdited: string  }> = [    {      workspace: "sales_by_day_api",      owner: "John Doe",      status: "Live",      costs: "$3,509.00",      region: "US-West 1",      capacity: "99%",      lastEdited: "23/09/2023 13:00",    },    {      workspace: "marketing_campaign",      owner: "Jane Smith",      status: "Live",      costs: "$5,720.00",      region: "US-East 2",      capacity: "80%",      lastEdited: "22/09/2023 10:45",    },    {      workspace: "test_environment",      owner: "David Clark",      status: "Inactive",      costs: "$800.00",      region: "EU-Central 1",      capacity: "40%",      lastEdited: "25/09/2023 16:20",    },    {      workspace: "sales_campaign",      owner: "Jane Smith",      status: "Live",      costs: "$5,720.00",      region: "US-East 2",      capacity: "80%",      lastEdited: "22/09/2023 10:45",    },    {      workspace: "development_env",      owner: "Mike Johnson",      status: "Inactive",      costs: "$4,200.00",      region: "EU-West 1",      capacity: "60%",      lastEdited: "21/09/2023 14:30",    },    {      workspace: "new_workspace_1",      owner: "Alice Brown",      status: "Inactive",      costs: "$2,100.00",      region: "US-West 2",      capacity: "75%",      lastEdited: "24/09/2023 09:15",    },  ]
  return (    <>      <div>        <h3 className="font-semibold text-gray-900 dark:text-gray-50">          Workspaces        </h3>        <p className="mt-1 text-sm leading-6 text-gray-600 dark:text-gray-400">          Overview of all registered workspaces within your organization.        </p>      </div>      <TableRoot className="mt-8">        <Table>          <TableHead>            <TableRow>              <TableHeaderCell>Workspace</TableHeaderCell>              <TableHeaderCell>Owner</TableHeaderCell>              <TableHeaderCell>Status</TableHeaderCell>              <TableHeaderCell>Region</TableHeaderCell>              <TableHeaderCell>Capacity</TableHeaderCell>              <TableHeaderCell className="text-right">Costs</TableHeaderCell>              <TableHeaderCell className="text-right">                Last edited              </TableHeaderCell>            </TableRow>          </TableHead>          <TableBody>            {data.map((item) => (              <TableRow key={item.workspace}>                <TableCell >{item.workspace}</TableCell>                <TableCell>{item.owner}</TableCell>                <TableCell>                  <Badge                    variant={item.status === "Inactive" ? "warning" : "default"}                  >                    {item.status}                  </Badge>                </TableCell>                <TableCell>{item.region}</TableCell>                <TableCell>{item.capacity}</TableCell>                <TableCell className="text-right">{item.costs}</TableCell>                <TableCell className="text-right">{item.lastEdited}</TableCell>              </TableRow>            ))}          </TableBody>        </Table>      </TableRoot>    </>  )}
```

## [](#api-reference-tableroot)API Reference: TableRoot <a id="api-reference-tableroot"></a>

This component is based on the div element and supports all of its props.
## [](#api-reference-table)API Reference: Table <a id="api-reference-table"></a>

This component is based on the table element and supports all of its props.
## [](#api-reference-tablehead)API Reference: TableHead <a id="api-reference-tablehead"></a>

This component is based on the thead element and supports all of its props.
## [](#api-reference-tablebody)API Reference: TableBody <a id="api-reference-tablebody"></a>

This component is based on the tbody element and supports all of its props.
## [](#api-reference-tablerow)API Reference: TableRow <a id="api-reference-tablerow"></a>

This component is based on the tr element and supports all of its props.
## [](#api-reference-tablecell)API Reference: TableCell <a id="api-reference-tablecell"></a>

This component is based on the td element and supports all of its props.
## [](#api-reference-tableheadercell)API Reference: TableHeaderCell <a id="api-reference-tableheadercell"></a>

This component is based on the th element and supports all of its props.
## [](#api-reference-tablefoot)API Reference: TableFoot <a id="api-reference-tablefoot"></a>

This component is based on the tfoot element and supports all of its props.
## [](#api-reference-tablecaption)API Reference: TableCaption <a id="api-reference-tablecaption"></a>

This component is based on the caption element and supports all of its props.