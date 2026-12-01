---
title: AppCellPropsWithSelector | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/interfaces/AppCellPropsWithSelector
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:04.464687Z'
content_hash: 45f9a3dffa8539a1af50b29a003013d0d544b2b87c53f097d8ef3f5103591317
breadcrumbs: []
parent: null
order: 9
license: null
---

# AppCellPropsWithSelector

Defined in: [src/createTableHook.tsx:415](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L415)
Props for AppCell component - with selector
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TFeatures[#](#tfeatures) <a id="tfeatures"></a>

TFeatures *extends* TableFeatures
### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
### TValue[#](#tvalue) <a id="tvalue"></a>

TValue *extends* CellData
### TCellComponents[#](#tcellcomponents) <a id="tcellcomponents"></a>

TCellComponents *extends* Record\<string, ComponentType\<any\>\>
### TSelected[#](#tselected) <a id="tselected"></a>

TSelected
## Properties[#](#properties) <a id="properties"></a>

### cell[#](#cell) <a id="cell"></a>
ts

```ts
cell: Cell<TFeatures, TData, TValue>;
```

Defined in: [src/createTableHook.tsx:422](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L422)
---

### children[#](#children) <a id="children"></a>
ts

```ts
children: (cell, state) => ReactNode;
```

Defined in: [src/createTableHook.tsx:423](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L423)
#### Parameters[#](#parameters) <a id="parameters"></a>

##### cell[#](#cell-2) <a id="cell-2"></a>

Cell\_Core\<TFeatures, TData, TValue\> & ExtractFeatureMapTypes\<TFeatures, Cell\_FeatureMap\> & TCellComponents & object
##### state[#](#state) <a id="state"></a>

TSelected
#### Returns[#](#returns) <a id="returns"></a>

ReactNode
---

### selector[#](#selector) <a id="selector"></a>
ts

```ts
selector: (state) => TSelected;
```

Defined in: [src/createTableHook.tsx:428](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L428)
#### Parameters[#](#parameters-2) <a id="parameters-2"></a>

##### state[#](#state-2) <a id="state-2"></a>

TableState\<TFeatures\>
#### Returns[#](#returns-2) <a id="returns-2"></a>

TSelected
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/interfaces/AppCellPropsWithSelector.md)
[NextOverview](/table/latest/docs/overview)