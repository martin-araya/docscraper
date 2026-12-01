---
title: AppCellComponent | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/interfaces/AppCellComponent
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:03.476249Z'
content_hash: 24d8a87d81722795d5acfea677486f89ea7316f5fe93a74d7310340db8a3892c
breadcrumbs: []
parent: null
order: 8
license: null
---

# AppCellComponent

Defined in: [src/createTableHook.tsx:470](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L470)
Component type for AppCell - wraps a cell and provides cell context with optional Subscribe
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TFeatures[#](#tfeatures) <a id="tfeatures"></a>

TFeatures *extends* TableFeatures
### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
### TCellComponents[#](#tcellcomponents) <a id="tcellcomponents"></a>

TCellComponents *extends* Record\<string, ComponentType\<any\>\>
## Call Signature[#](#call-signature) <a id="call-signature"></a>
ts

```ts
AppCellComponent<TValue>(props): ReactNode;
```

Defined in: [src/createTableHook.tsx:475](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L475)
Component type for AppCell - wraps a cell and provides cell context with optional Subscribe
### Type Parameters[#](#type-parameters-2) <a id="type-parameters-2"></a>

#### TValue[#](#tvalue) <a id="tvalue"></a>

TValue *extends* unknown = unknown
### Parameters[#](#parameters) <a id="parameters"></a>

#### props[#](#props) <a id="props"></a>

[AppCellPropsWithoutSelector](/table/latest/docs/framework/react/reference/index/interfaces/AppCellPropsWithoutSelector)\<TFeatures, TData, TValue, TCellComponents\>
### Returns[#](#returns) <a id="returns"></a>

ReactNode
## Call Signature[#](#call-signature-2) <a id="call-signature-2"></a>
ts

```ts
AppCellComponent<TValue, TSelected>(props): ReactNode;
```

Defined in: [src/createTableHook.tsx:483](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L483)
Component type for AppCell - wraps a cell and provides cell context with optional Subscribe
### Type Parameters[#](#type-parameters-3) <a id="type-parameters-3"></a>

#### TValue[#](#tvalue-2) <a id="tvalue-2"></a>

TValue *extends* unknown = unknown
#### TSelected[#](#tselected) <a id="tselected"></a>

TSelected = unknown
### Parameters[#](#parameters-2) <a id="parameters-2"></a>

#### props[#](#props-2) <a id="props-2"></a>

[AppCellPropsWithSelector](/table/latest/docs/framework/react/reference/index/interfaces/AppCellPropsWithSelector)\<TFeatures, TData, TValue, TCellComponents, TSelected\>
### Returns[#](#returns-2) <a id="returns-2"></a>

ReactNode
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/interfaces/AppCellComponent.md)
[NextOverview](/table/latest/docs/overview)