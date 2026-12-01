---
title: AppCellContext | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/type-aliases/AppCellContext
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:34:59.919316Z'
content_hash: 41f53b12ff12301293cc5819e13ca550dd62fdec1bb18a05e941aedb0ebda444
breadcrumbs: []
parent: null
order: 19
license: null
---

# AppCellContext
ts

```ts
type AppCellContext<TFeatures, TData, TValue, TCellComponents> = object;
```

Defined in: [src/createTableHook.tsx:48](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L48)
Enhanced CellContext with pre-bound cell components.
The cell property includes the registered cellComponents.
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TFeatures[#](#tfeatures) <a id="tfeatures"></a>

TFeatures *extends* TableFeatures
### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
### TValue[#](#tvalue) <a id="tvalue"></a>

TValue *extends* CellData
### TCellComponents[#](#tcellcomponents) <a id="tcellcomponents"></a>

TCellComponents *extends* Record\<string, ComponentType\<any\>\>
## Properties[#](#properties) <a id="properties"></a>

### cell[#](#cell) <a id="cell"></a>
ts

```ts
cell: Cell<TFeatures, TData, TValue> & TCellComponents & object;
```

Defined in: [src/createTableHook.tsx:54](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L54)
#### Type Declaration[#](#type-declaration) <a id="type-declaration"></a>

##### FlexRender[#](#flexrender) <a id="flexrender"></a>
ts

```ts
FlexRender: () => ReactNode;
```

###### Returns[#](#returns) <a id="returns"></a>

ReactNode
---

### column[#](#column) <a id="column"></a>
ts

```ts
column: Column<TFeatures, TData, TValue>;
```

Defined in: [src/createTableHook.tsx:56](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L56)
---

### getValue[#](#getvalue) <a id="getvalue"></a>
ts

```ts
getValue: CellContext<TFeatures, TData, TValue>["getValue"];
```

Defined in: [src/createTableHook.tsx:57](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L57)
---

### renderValue[#](#rendervalue) <a id="rendervalue"></a>
ts

```ts
renderValue: CellContext<TFeatures, TData, TValue>["renderValue"];
```

Defined in: [src/createTableHook.tsx:58](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L58)
---

### row[#](#row) <a id="row"></a>
ts

```ts
row: Row<TFeatures, TData>;
```

Defined in: [src/createTableHook.tsx:59](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L59)
---

### table[#](#table) <a id="table"></a>
ts

```ts
table: Table<TFeatures, TData>;
```

Defined in: [src/createTableHook.tsx:60](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L60)
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/type-aliases/AppCellContext.md)
[PreviousconstructCell](/table/latest/docs/reference/index/functions/constructCell)
[NextHeader](/table/latest/docs/reference/index/type-aliases/Header)