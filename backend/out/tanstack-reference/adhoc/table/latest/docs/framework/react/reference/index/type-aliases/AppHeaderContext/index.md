---
title: AppHeaderContext | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/type-aliases/AppHeaderContext
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:08.327231Z'
content_hash: b65e93dc1a8c390f11964f2d06dbe110c7a7aebabf7150bd40c81e11803bff39
breadcrumbs: []
parent: null
order: 25
license: null
---

# AppHeaderContext
ts

```ts
type AppHeaderContext<TFeatures, TData, TValue, THeaderComponents> = object;
```

Defined in: [src/createTableHook.tsx:67](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L67)
Enhanced HeaderContext with pre-bound header components.
The header property includes the registered headerComponents.
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TFeatures[#](#tfeatures) <a id="tfeatures"></a>

TFeatures *extends* TableFeatures
### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
### TValue[#](#tvalue) <a id="tvalue"></a>

TValue *extends* CellData
### THeaderComponents[#](#theadercomponents) <a id="theadercomponents"></a>

THeaderComponents *extends* Record\<string, ComponentType\<any\>\>
## Properties[#](#properties) <a id="properties"></a>

### column[#](#column) <a id="column"></a>
ts

```ts
column: Column<TFeatures, TData, TValue>;
```

Defined in: [src/createTableHook.tsx:73](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L73)
---

### header[#](#header) <a id="header"></a>
ts

```ts
header: Header<TFeatures, TData, TValue> & THeaderComponents & object;
```

Defined in: [src/createTableHook.tsx:74](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L74)
#### Type Declaration[#](#type-declaration) <a id="type-declaration"></a>

##### FlexRender[#](#flexrender) <a id="flexrender"></a>
ts

```ts
FlexRender: () => ReactNode;
```

###### Returns[#](#returns) <a id="returns"></a>

ReactNode
---

### table[#](#table) <a id="table"></a>
ts

```ts
table: Table<TFeatures, TData>;
```

Defined in: [src/createTableHook.tsx:76](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L76)
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/type-aliases/AppHeaderContext.md)
[PreviousbuildHeaderGroups](/table/latest/docs/reference/index/functions/buildHeaderGroups)
[NextstockFeatures](/table/latest/docs/reference/index/variables/stockFeatures)