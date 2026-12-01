---
title: AppColumnHelper | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/type-aliases/AppColumnHelper
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:00.372199Z'
content_hash: ade335e6a282656207b6c95462c192a674903c026cfbdb4c40835396c025d257
breadcrumbs: []
parent: null
order: 22
license: null
---

# AppColumnHelper
ts

```ts
type AppColumnHelper<TFeatures, TData, TCellComponents, THeaderComponents> = object;
```

Defined in: [src/createTableHook.tsx:168](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L168)
Enhanced column helper with pre-bound components in cell/header/footer contexts.
This enables TypeScript to know about the registered components when defining columns.
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TFeatures[#](#tfeatures) <a id="tfeatures"></a>

TFeatures *extends* TableFeatures
### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
### TCellComponents[#](#tcellcomponents) <a id="tcellcomponents"></a>

TCellComponents *extends* Record\<string, ComponentType\<any\>\>
### THeaderComponents[#](#theadercomponents) <a id="theadercomponents"></a>

THeaderComponents *extends* Record\<string, ComponentType\<any\>\>
## Properties[#](#properties) <a id="properties"></a>

### accessor[#](#accessor) <a id="accessor"></a>
ts

```ts
accessor: <TAccessor, TValue>(accessor, column) => TAccessor extends AccessorFn<TData> ? AccessorFnColumnDef<TFeatures, TData, TValue> : AccessorKeyColumnDef<TFeatures, TData, TValue>;
```

Defined in: [src/createTableHook.tsx:178](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L178)
Creates a data column definition with an accessor key or function.
The cell, header, and footer contexts include pre-bound components.
#### Type Parameters[#](#type-parameters-2) <a id="type-parameters-2"></a>

##### TAccessor[#](#taccessor) <a id="taccessor"></a>

TAccessor *extends* AccessorFn\<TData\> | DeepKeys\<TData\>
##### TValue[#](#tvalue) <a id="tvalue"></a>

TValue *extends* TAccessor *extends* AccessorFn\<TData, infer TReturn\> ? TReturn : TAccessor *extends* DeepKeys\<TData\> ? DeepValue\<TData, TAccessor\> : never
#### Parameters[#](#parameters) <a id="parameters"></a>

##### accessor[#](#accessor-2) <a id="accessor-2"></a>

TAccessor
##### column[#](#column) <a id="column"></a>

TAccessor *extends* AccessorFn\<TData\> ? [AppColumnDefBase](/table/latest/docs/framework/react/reference/index/type-aliases/AppColumnDefBase)\<TFeatures, TData, TValue, TCellComponents, THeaderComponents\> & object : [AppColumnDefBase](/table/latest/docs/framework/react/reference/index/type-aliases/AppColumnDefBase)\<TFeatures, TData, TValue, TCellComponents, THeaderComponents\>
#### Returns[#](#returns) <a id="returns"></a>

TAccessor *extends* AccessorFn\<TData\> ? AccessorFnColumnDef\<TFeatures, TData, TValue\> : AccessorKeyColumnDef\<TFeatures, TData, TValue\>
---

### columns[#](#columns) <a id="columns"></a>
ts

```ts
columns: <TColumns>(columns) => ColumnDef<TFeatures, TData, any>[] & [...TColumns];
```

Defined in: [src/createTableHook.tsx:209](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L209)
Wraps an array of column definitions to preserve each column's individual TValue type.
#### Type Parameters[#](#type-parameters-3) <a id="type-parameters-3"></a>

##### TColumns[#](#tcolumns) <a id="tcolumns"></a>

TColumns *extends* ReadonlyArray\<ColumnDef\<TFeatures, TData, any\>\>
#### Parameters[#](#parameters-2) <a id="parameters-2"></a>

##### columns[#](#columns-2) <a id="columns-2"></a>

\[...TColumns\]
#### Returns[#](#returns-2) <a id="returns-2"></a>

ColumnDef\<TFeatures, TData, any\>\[\] & \[...TColumns\]
---

### display[#](#display) <a id="display"></a>
ts

```ts
display: (column) => DisplayColumnDef<TFeatures, TData, unknown>;
```

Defined in: [src/createTableHook.tsx:217](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L217)
Creates a display column definition for non-data columns.
The cell, header, and footer contexts include pre-bound components.
#### Parameters[#](#parameters-3) <a id="parameters-3"></a>

##### column[#](#column-2) <a id="column-2"></a>

[AppDisplayColumnDef](/table/latest/docs/framework/react/reference/index/type-aliases/AppDisplayColumnDef)\<TFeatures, TData, TCellComponents, THeaderComponents\>
#### Returns[#](#returns-3) <a id="returns-3"></a>

DisplayColumnDef\<TFeatures, TData, unknown\>
---

### group[#](#group) <a id="group"></a>
ts

```ts
group: (column) => GroupColumnDef<TFeatures, TData, unknown>;
```

Defined in: [src/createTableHook.tsx:230](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L230)
Creates a group column definition with nested child columns.
The cell, header, and footer contexts include pre-bound components.
#### Parameters[#](#parameters-4) <a id="parameters-4"></a>

##### column[#](#column-3) <a id="column-3"></a>

[AppGroupColumnDef](/table/latest/docs/framework/react/reference/index/type-aliases/AppGroupColumnDef)\<TFeatures, TData, TCellComponents, THeaderComponents\>
#### Returns[#](#returns-4) <a id="returns-4"></a>

GroupColumnDef\<TFeatures, TData, unknown\>
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/type-aliases/AppColumnHelper.md)
[PreviousDeepValue](/table/latest/docs/reference/index/type-aliases/DeepValue)
[NextRow](/table/latest/docs/reference/index/type-aliases/Row)