---
title: ReactTable | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/type-aliases/ReactTable
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:05.419036Z'
content_hash: d7c002b343ed95e015dca8bae3b617af3bcea4e490d7341242fad2c82a21fa59
breadcrumbs: []
parent: null
order: 29
license: null
---

# ReactTable
ts

```ts
type ReactTable<TFeatures, TData, TSelected> = Omit<Table<TFeatures, TData>, "store"> & object;
```

Defined in: [src/useTable.ts:29](https://github.com/TanStack/table/blob/main/packages/react-table/src/useTable.ts#L29)
## Type Declaration[#](#type-declaration) <a id="type-declaration"></a>

### FlexRender[#](#flexrender) <a id="flexrender"></a>
ts

```ts
FlexRender: <TValue>(props) => ReactNode;
```

A React component that renders headers, cells, or footers with custom markup.
Use this utility component instead of manually calling flexRender.
#### Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

##### TValue[#](#tvalue) <a id="tvalue"></a>

TValue *extends* CellData = CellData
#### Parameters[#](#parameters) <a id="parameters"></a>

##### props[#](#props) <a id="props"></a>

[FlexRenderProps](/table/latest/docs/framework/react/reference/index/type-aliases/FlexRenderProps)\<TFeatures, TData, TValue\>
#### Returns[#](#returns) <a id="returns"></a>

ReactNode
#### Example[#](#example) <a id="example"></a>
tsx

```tsx
<table.FlexRender cell={cell} />
<table.FlexRender header={header} />
<table.FlexRender footer={footer} />
```

This replaces calling flexRender directly like this:
tsx
```tsx
flexRender(cell.column.columnDef.cell, cell.getContext())
flexRender(header.column.columnDef.header, header.getContext())
flexRender(footer.column.columnDef.footer, footer.getContext())
```

### state[#](#state) <a id="state"></a>
ts

```ts
readonly state: Readonly<TSelected>;
```

The selected state of the table. This state may not match the structure of
the full table state because it is selected by the selector function that
you pass as the 2nd argument to useTable.
#### Example[#](#example-2) <a id="example-2"></a>
ts

```ts
const table = useTable(options, (state) => ({ globalFilter: state.globalFilter })) // only globalFilter is part of the selected state

console.log(table.state.globalFilter)
```

### ~~store~~[#](#store) <a id="store"></a>
ts

```ts
readonly store: Table<TFeatures, TData>["store"];
```

#### Deprecated[#](#deprecated) <a id="deprecated"></a>

Prefer table.state for render reads,
table.atoms.\<slice\>.get() for slice snapshots, or
table.Subscribe / useSelector(table.store, selector) for explicit
subscriptions. table.store.state is a current-value snapshot and is easy
to misuse in render code.
### Subscribe[#](#subscribe) <a id="subscribe"></a>
ts

```ts
Subscribe: {
<TSourceValue>  (props): ReactNode | Promise<ReactNode>;
<TSourceValue, TSubSelected>  (props): ReactNode | Promise<ReactNode>;
<TSubSelected>  (props): ReactNode | Promise<ReactNode>;
};
```

Overloads (not a single union) so selector callbacks get correct contextual
types in JSX; a union of two selector signatures degrades to implicit any.
Source **without** selector is a separate overload so children receive TSourceValue
(identity projection). If selector were optional on one overload, TSubSelected
would default to unknown instead of inferring from the source.
The **source** overloads are listed first so TSourceValue is inferred from source.
#### Call Signature[#](#call-signature) <a id="call-signature"></a>
ts

```ts
<TSourceValue>(props): ReactNode | Promise<ReactNode>;
```

##### Type Parameters[#](#type-parameters-2) <a id="type-parameters-2"></a>

###### TSourceValue[#](#tsourcevalue) <a id="tsourcevalue"></a>

TSourceValue
##### Parameters[#](#parameters-2) <a id="parameters-2"></a>

###### props[#](#props-2) <a id="props-2"></a>

###### children[#](#children) <a id="children"></a>

((state) =\> ReactNode) | ReactNode
###### selector?[#](#selector) <a id="selector"></a>

undefined
###### source[#](#source) <a id="source"></a>

[SubscribeSource](/table/latest/docs/framework/react/reference/index/type-aliases/SubscribeSource)\<TSourceValue\>
##### Returns[#](#returns-2) <a id="returns-2"></a>

ReactNode | Promise\<ReactNode\>
#### Call Signature[#](#call-signature-2) <a id="call-signature-2"></a>
ts

```ts
<TSourceValue, TSubSelected>(props): ReactNode | Promise<ReactNode>;
```

##### Type Parameters[#](#type-parameters-3) <a id="type-parameters-3"></a>

###### TSourceValue[#](#tsourcevalue-2) <a id="tsourcevalue-2"></a>

TSourceValue
###### TSubSelected[#](#tsubselected) <a id="tsubselected"></a>

TSubSelected
##### Parameters[#](#parameters-3) <a id="parameters-3"></a>

###### props[#](#props-3) <a id="props-3"></a>

###### children[#](#children-2) <a id="children-2"></a>

((state) =\> ReactNode) | ReactNode
###### selector[#](#selector-2) <a id="selector-2"></a>

(state) =\> TSubSelected
###### source[#](#source-2) <a id="source-2"></a>

[SubscribeSource](/table/latest/docs/framework/react/reference/index/type-aliases/SubscribeSource)\<TSourceValue\>
##### Returns[#](#returns-3) <a id="returns-3"></a>

ReactNode | Promise\<ReactNode\>
#### Call Signature[#](#call-signature-3) <a id="call-signature-3"></a>
ts

```ts
<TSubSelected>(props): ReactNode | Promise<ReactNode>;
```

##### Type Parameters[#](#type-parameters-4) <a id="type-parameters-4"></a>

###### TSubSelected[#](#tsubselected-2) <a id="tsubselected-2"></a>

TSubSelected
##### Parameters[#](#parameters-4) <a id="parameters-4"></a>

###### props[#](#props-4) <a id="props-4"></a>

Omit\<[SubscribePropsWithStore](/table/latest/docs/framework/react/reference/index/type-aliases/SubscribePropsWithStore)\<TFeatures, TSubSelected\>, "source"\>
##### Returns[#](#returns-4) <a id="returns-4"></a>

ReactNode | Promise\<ReactNode\>
## Type Parameters[#](#type-parameters-5) <a id="type-parameters-5"></a>

### TFeatures[#](#tfeatures) <a id="tfeatures"></a>

TFeatures *extends* TableFeatures
### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
### TSelected[#](#tselected) <a id="tselected"></a>

TSelected = TableState\<TFeatures\>
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/type-aliases/ReactTable.md)
[PreviouscreateTableHook](/table/latest/docs/framework/react/reference/index/functions/createTableHook)
[NextAppReactTable](/table/latest/docs/framework/react/reference/index/type-aliases/AppReactTable)