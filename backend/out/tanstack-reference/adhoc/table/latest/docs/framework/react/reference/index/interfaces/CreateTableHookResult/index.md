---
title: CreateTableHookResult | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/interfaces/CreateTableHookResult
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:02.689600Z'
content_hash: 4435aba4f5f5a05f05d3da5d01e638dabf71e5ec56e24522b14e1e3163905aad
breadcrumbs: []
parent: null
order: 17
license: null
---

# CreateTableHookResult

Defined in: [src/createTableHook.tsx:298](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L298)
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TFeatures[#](#tfeatures) <a id="tfeatures"></a>

TFeatures *extends* TableFeatures
### TTableComponents[#](#ttablecomponents) <a id="ttablecomponents"></a>

TTableComponents *extends* Record\<string, ComponentType\<any\>\>
### TCellComponents[#](#tcellcomponents) <a id="tcellcomponents"></a>

TCellComponents *extends* Record\<string, ComponentType\<any\>\>
### THeaderComponents[#](#theadercomponents) <a id="theadercomponents"></a>

THeaderComponents *extends* Record\<string, ComponentType\<any\>\>
## Properties[#](#properties) <a id="properties"></a>

### appFeatures[#](#appfeatures) <a id="appfeatures"></a>
ts

```ts
appFeatures: TFeatures;
```

Defined in: [src/createTableHook.tsx:305](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L305)
The features object that was passed to createTableHook.
---

### createAppColumnHelper[#](#createappcolumnhelper) <a id="createappcolumnhelper"></a>
ts

```ts
createAppColumnHelper: <TData>() => AppColumnHelper<TFeatures, TData, TCellComponents, THeaderComponents>;
```

Defined in: [src/createTableHook.tsx:310](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L310)
A column helper pre-bound to TFeatures and the registered components, so
the cell/header/footer render props expose the bound components.
#### Type Parameters[#](#type-parameters-2) <a id="type-parameters-2"></a>

##### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
#### Returns[#](#returns) <a id="returns"></a>

[AppColumnHelper](/table/latest/docs/framework/react/reference/index/type-aliases/AppColumnHelper)\<TFeatures, TData, TCellComponents, THeaderComponents\>
---

### useAppTable[#](#useapptable) <a id="useapptable"></a>
ts

```ts
useAppTable: <TData, TSelected>(tableOptions, selector?) => AppReactTable<TFeatures, TData, TSelected, TTableComponents, TCellComponents, THeaderComponents>;
```

Defined in: [src/createTableHook.tsx:320](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L320)
Creates a table with the App\* wrapper components and registered
tableComponents attached. TData is inferred from the data option.
#### Type Parameters[#](#type-parameters-3) <a id="type-parameters-3"></a>

##### TData[#](#tdata-2) <a id="tdata-2"></a>

TData *extends* RowData
##### TSelected[#](#tselected) <a id="tselected"></a>

TSelected = TableState\<TFeatures\>
#### Parameters[#](#parameters) <a id="parameters"></a>

##### tableOptions[#](#tableoptions) <a id="tableoptions"></a>

Omit\<TableOptions\<TFeatures, TData\>, "features"\>
##### selector?[#](#selector) <a id="selector"></a>

(state) =\> TSelected
#### Returns[#](#returns-2) <a id="returns-2"></a>

[AppReactTable](/table/latest/docs/framework/react/reference/index/type-aliases/AppReactTable)\<TFeatures, TData, TSelected, TTableComponents, TCellComponents, THeaderComponents\>
---

### useCellContext[#](#usecellcontext) <a id="usecellcontext"></a>
ts

```ts
useCellContext: <TValue>() => Cell_Core<TFeatures, any, TValue> & ExtractFeatureMapTypes<TFeatures, Cell_FeatureMap> & TCellComponents & object;
```

Defined in: [src/createTableHook.tsx:357](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L357)
Reads the cell provided by the nearest \<table.AppCell\>, extended with your
cellComponents and a context-bound FlexRender.
#### Type Parameters[#](#type-parameters-4) <a id="type-parameters-4"></a>

##### TValue[#](#tvalue) <a id="tvalue"></a>

TValue *extends* unknown = unknown
#### Returns[#](#returns-3) <a id="returns-3"></a>

Cell\_Core\<TFeatures, any, TValue\> & ExtractFeatureMapTypes\<TFeatures, Cell\_FeatureMap\> & TCellComponents & object
---

### useHeaderContext[#](#useheadercontext) <a id="useheadercontext"></a>
ts

```ts
useHeaderContext: <TValue>() => Header_Core<TFeatures, any, TValue> & ExtractFeatureMapTypes<TFeatures, Header_FeatureMap> & THeaderComponents & object;
```

Defined in: [src/createTableHook.tsx:368](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L368)
Reads the header provided by the nearest \<table.AppHeader\> /
\<table.AppFooter\>, extended with your headerComponents and a
context-bound FlexRender.
#### Type Parameters[#](#type-parameters-5) <a id="type-parameters-5"></a>

##### TValue[#](#tvalue-2) <a id="tvalue-2"></a>

TValue *extends* unknown = unknown
#### Returns[#](#returns-4) <a id="returns-4"></a>

Header\_Core\<TFeatures, any, TValue\> & ExtractFeatureMapTypes\<TFeatures, Header\_FeatureMap\> & THeaderComponents & object
---

### useTableContext[#](#usetablecontext) <a id="usetablecontext"></a>
ts

```ts
useTableContext: <TData, TSelected>() => AppReactTable<TFeatures, TData, TSelected, TTableComponents, TCellComponents, THeaderComponents>;
```

Defined in: [src/createTableHook.tsx:342](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L342)
Reads the table provided by the nearest \<table.AppTable\>. This is the same
extended instance useAppTable returns, so the App\* components and your
tableComponents are available on it.
Pass TSelected to match the selector you gave useAppTable, so
table.state is typed as the selected slice. It cannot be inferred
automatically (React context does not carry the provider's generics), so it
defaults to the full table state, which is correct for the common case of
useAppTable without a selector.
#### Type Parameters[#](#type-parameters-6) <a id="type-parameters-6"></a>

##### TData[#](#tdata-3) <a id="tdata-3"></a>

TData *extends* RowData = RowData
##### TSelected[#](#tselected-2) <a id="tselected-2"></a>

TSelected = TableState\<TFeatures\>
#### Returns[#](#returns-5) <a id="returns-5"></a>

[AppReactTable](/table/latest/docs/framework/react/reference/index/type-aliases/AppReactTable)\<TFeatures, TData, TSelected, TTableComponents, TCellComponents, THeaderComponents\>
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/interfaces/CreateTableHookResult.md)
[NextOverview](/table/latest/docs/overview)