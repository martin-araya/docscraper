---
title: AppHeaderPropsWithSelector | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/interfaces/AppHeaderPropsWithSelector
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:01.381772Z'
content_hash: 5766c5554732cbf107dad902de4171687075884e2dd4e29de3b8d339781ba89c
breadcrumbs: []
parent: null
order: 12
license: null
---

# AppHeaderPropsWithSelector

Defined in: [src/createTableHook.tsx:451](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L451)
Props for AppHeader/AppFooter component - with selector
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TFeatures[#](#tfeatures) <a id="tfeatures"></a>

TFeatures *extends* TableFeatures
### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
### TValue[#](#tvalue) <a id="tvalue"></a>

TValue *extends* CellData
### THeaderComponents[#](#theadercomponents) <a id="theadercomponents"></a>

THeaderComponents *extends* Record\<string, ComponentType\<any\>\>
### TSelected[#](#tselected) <a id="tselected"></a>

TSelected
## Properties[#](#properties) <a id="properties"></a>

### children[#](#children) <a id="children"></a>
ts

```ts
children: (header, state) => ReactNode;
```

Defined in: [src/createTableHook.tsx:459](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L459)
#### Parameters[#](#parameters) <a id="parameters"></a>

##### header[#](#header) <a id="header"></a>

Header\_Core\<TFeatures, TData, TValue\> & ExtractFeatureMapTypes\<TFeatures, Header\_FeatureMap\> & THeaderComponents & object
##### state[#](#state) <a id="state"></a>

TSelected
#### Returns[#](#returns) <a id="returns"></a>

ReactNode
---

### header[#](#header-2) <a id="header-2"></a>
ts

```ts
header: Header<TFeatures, TData, TValue>;
```

Defined in: [src/createTableHook.tsx:458](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L458)
---

### selector[#](#selector) <a id="selector"></a>
ts

```ts
selector: (state) => TSelected;
```

Defined in: [src/createTableHook.tsx:464](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L464)
#### Parameters[#](#parameters-2) <a id="parameters-2"></a>

##### state[#](#state-2) <a id="state-2"></a>

TableState\<TFeatures\>
#### Returns[#](#returns-2) <a id="returns-2"></a>

TSelected
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/interfaces/AppHeaderPropsWithSelector.md)
[NextOverview](/table/latest/docs/overview)