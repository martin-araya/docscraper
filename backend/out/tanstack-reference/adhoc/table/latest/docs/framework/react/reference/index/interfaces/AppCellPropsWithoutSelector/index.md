---
title: AppCellPropsWithoutSelector | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/interfaces/AppCellPropsWithoutSelector
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:05.477640Z'
content_hash: 249f533cdd7997a86fc61b7ff57139244f84b76ba62f808882186abbb025ea6d
breadcrumbs: []
parent: null
order: 10
license: null
---

# AppCellPropsWithoutSelector

Defined in: [src/createTableHook.tsx:398](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L398)
Props for AppCell component - without selector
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
cell: Cell<TFeatures, TData, TValue>;
```

Defined in: [src/createTableHook.tsx:404](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L404)
---

### children[#](#children) <a id="children"></a>
ts

```ts
children: (cell) => ReactNode;
```

Defined in: [src/createTableHook.tsx:405](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L405)
#### Parameters[#](#parameters) <a id="parameters"></a>

##### cell[#](#cell-2) <a id="cell-2"></a>

Cell\_Core\<TFeatures, TData, TValue\> & ExtractFeatureMapTypes\<TFeatures, Cell\_FeatureMap\> & TCellComponents & object
#### Returns[#](#returns) <a id="returns"></a>

ReactNode
---

### selector?[#](#selector) <a id="selector"></a>
ts

```ts
optional selector?: undefined;
```

Defined in: [src/createTableHook.tsx:409](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L409)
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/interfaces/AppCellPropsWithoutSelector.md)
[NextOverview](/table/latest/docs/overview)