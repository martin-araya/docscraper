---
title: TableHookContexts | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/interfaces/TableHookContexts
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:07.727925Z'
content_hash: ebf3c2180a13c3fafe056448502516605bb25bee906b7be9874aa2751b28c384
breadcrumbs: []
parent: null
order: 18
license: null
---

# TableHookContexts

Defined in: [src/createTableHookContexts.tsx:17](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHookContexts.tsx#L17)
The object returned by [createTableHookContexts](/table/latest/docs/framework/react/reference/index/functions/createTableHookContexts): three scoped React
contexts plus matching context hooks.
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TFeatures[#](#tfeatures) <a id="tfeatures"></a>

TFeatures *extends* TableFeatures
### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
## Properties[#](#properties) <a id="properties"></a>

### cellContext[#](#cellcontext) <a id="cellcontext"></a>
ts

```ts
cellContext: Context<Cell<any, any, any>>;
```

Defined in: [src/createTableHookContexts.tsx:22](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHookContexts.tsx#L22)
---

### headerContext[#](#headercontext) <a id="headercontext"></a>
ts

```ts
headerContext: Context<Header<any, any, any>>;
```

Defined in: [src/createTableHookContexts.tsx:23](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHookContexts.tsx#L23)
---

### tableContext[#](#tablecontext) <a id="tablecontext"></a>
ts

```ts
tableContext: Context<ReactTable<any, any>>;
```

Defined in: [src/createTableHookContexts.tsx:21](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHookContexts.tsx#L21)
---

### useCellContext[#](#usecellcontext) <a id="usecellcontext"></a>
ts

```ts
useCellContext: <TValue>() => Cell<TFeatures, any, TValue>;
```

Defined in: [src/createTableHookContexts.tsx:28](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHookContexts.tsx#L28)
#### Type Parameters[#](#type-parameters-2) <a id="type-parameters-2"></a>

##### TValue[#](#tvalue) <a id="tvalue"></a>

TValue *extends* unknown = unknown
#### Returns[#](#returns) <a id="returns"></a>

Cell\<TFeatures, any, TValue\>
---

### useHeaderContext[#](#useheadercontext) <a id="useheadercontext"></a>
ts

```ts
useHeaderContext: <TValue>() => Header<TFeatures, any, TValue>;
```

Defined in: [src/createTableHookContexts.tsx:33](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHookContexts.tsx#L33)
#### Type Parameters[#](#type-parameters-3) <a id="type-parameters-3"></a>

##### TValue[#](#tvalue-2) <a id="tvalue-2"></a>

TValue *extends* unknown = unknown
#### Returns[#](#returns-2) <a id="returns-2"></a>

Header\<TFeatures, any, TValue\>
---

### useTableContext[#](#usetablecontext) <a id="usetablecontext"></a>
ts

```ts
useTableContext: <TTableData>() => ReactTable<TFeatures, TTableData>;
```

Defined in: [src/createTableHookContexts.tsx:24](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHookContexts.tsx#L24)
#### Type Parameters[#](#type-parameters-4) <a id="type-parameters-4"></a>

##### TTableData[#](#ttabledata) <a id="ttabledata"></a>

TTableData *extends* RowData = TData
#### Returns[#](#returns-3) <a id="returns-3"></a>

[ReactTable](/table/latest/docs/framework/react/reference/index/type-aliases/ReactTable)\<TFeatures, TTableData\>
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/interfaces/TableHookContexts.md)
[NextOverview](/table/latest/docs/overview)