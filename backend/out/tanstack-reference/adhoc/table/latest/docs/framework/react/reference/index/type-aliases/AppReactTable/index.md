---
title: AppReactTable | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/type-aliases/AppReactTable
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:01.551573Z'
content_hash: be7254778fddd84fb9f2c2495b7d11104b98e1998c84a1771db37d847c72713a
breadcrumbs: []
parent: null
order: 26
license: null
---

# AppReactTable
ts

```ts
type AppReactTable<TFeatures, TData, TSelected, TTableComponents, TCellComponents, THeaderComponents> = ReactTable<TFeatures, TData, TSelected> & NoInfer<TTableComponents> & object;
```

Defined in: [src/createTableHook.tsx:532](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L532)
Extended table API returned by useAppTable with all App wrapper components
## Type Declaration[#](#type-declaration) <a id="type-declaration"></a>

### AppCell[#](#appcell) <a id="appcell"></a>
ts

```ts
AppCell: AppCellComponent<TFeatures, TData, NoInfer<TCellComponents>>;
```

Wraps a cell and provides cell context with pre-bound cellComponents.
Optionally accepts a selector for Subscribe functionality.
#### Example[#](#example) <a id="example"></a>
tsx

```tsx
// Without selector
<table.AppCell cell={cell}>
  {(c) => <td><c.TextCell /></td>}
</table.AppCell>

// With selector - children receives cell and selected state
<table.AppCell cell={cell} selector={(s) => s.columnFilters}>
  {(c, filters) => <td>{filters.length}</td>}
</table.AppCell>
```

### AppFooter[#](#appfooter) <a id="appfooter"></a>
ts

```ts
AppFooter: AppHeaderComponent<TFeatures, TData, NoInfer<THeaderComponents>>;
```

Wraps a footer and provides header context with pre-bound headerComponents.
Optionally accepts a selector for Subscribe functionality.
#### Example[#](#example-2) <a id="example-2"></a>
tsx

```tsx
<table.AppFooter header={footer}>
  {(f) => <td><table.FlexRender footer={footer} /></td>}
</table.AppFooter>
```

### AppHeader[#](#appheader) <a id="appheader"></a>
ts

```ts
AppHeader: AppHeaderComponent<TFeatures, TData, NoInfer<THeaderComponents>>;
```

Wraps a header and provides header context with pre-bound headerComponents.
Optionally accepts a selector for Subscribe functionality.
#### Example[#](#example-3) <a id="example-3"></a>
tsx

```tsx
// Without selector
<table.AppHeader header={header}>
  {(h) => <th><h.SortIndicator /></th>}
</table.AppHeader>

// With selector
<table.AppHeader header={header} selector={(s) => s.sorting}>
  {(h, sorting) => <th>{sorting.length} sorted</th>}
</table.AppHeader>
```

### AppTable[#](#apptable) <a id="apptable"></a>
ts

```ts
AppTable: AppTableComponent<TFeatures>;
```

Root wrapper component that provides table context with optional Subscribe.
#### Example[#](#example-4) <a id="example-4"></a>
tsx

```tsx
// Without selector - children is ReactNode
<table.AppTable>
  <table>...</table>
</table.AppTable>

// With selector - children receives selected state
<table.AppTable selector={(s) => s.pagination}>
  {(pagination) => <div>Page {pagination.pageIndex}</div>}
</table.AppTable>
```

## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TFeatures[#](#tfeatures) <a id="tfeatures"></a>

TFeatures *extends* TableFeatures
### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
### TSelected[#](#tselected) <a id="tselected"></a>

TSelected
### TTableComponents[#](#ttablecomponents) <a id="ttablecomponents"></a>

TTableComponents *extends* Record\<string, ComponentType\<any\>\>
### TCellComponents[#](#tcellcomponents) <a id="tcellcomponents"></a>

TCellComponents *extends* Record\<string, ComponentType\<any\>\>
### THeaderComponents[#](#theadercomponents) <a id="theadercomponents"></a>

THeaderComponents *extends* Record\<string, ComponentType\<any\>\>
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/type-aliases/AppReactTable.md)
[PreviousReactTable](/table/latest/docs/framework/react/reference/index/type-aliases/ReactTable)
[NextCreateTableHookOptions](/table/latest/docs/framework/react/reference/index/type-aliases/CreateTableHookOptions)