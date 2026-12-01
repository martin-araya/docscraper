---
title: AppTablePropsWithSelector | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/interfaces/AppTablePropsWithSelector
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:03.198533Z'
content_hash: 59729390feec635107f3d5227dc889b4059047c22e5aed94d45a62e5c7c110c3
breadcrumbs: []
parent: null
order: 15
license: null
---

# AppTablePropsWithSelector

Defined in: [src/createTableHook.tsx:387](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L387)
Props for AppTable component - with selector
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TFeatures[#](#tfeatures) <a id="tfeatures"></a>

TFeatures *extends* TableFeatures
### TSelected[#](#tselected) <a id="tselected"></a>

TSelected
## Properties[#](#properties) <a id="properties"></a>

### children[#](#children) <a id="children"></a>
ts

```ts
children: (state) => ReactNode;
```

Defined in: [src/createTableHook.tsx:391](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L391)
#### Parameters[#](#parameters) <a id="parameters"></a>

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

Defined in: [src/createTableHook.tsx:392](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L392)
#### Parameters[#](#parameters-2) <a id="parameters-2"></a>

##### state[#](#state-2) <a id="state-2"></a>

TableState\<TFeatures\>
#### Returns[#](#returns-2) <a id="returns-2"></a>

TSelected
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/interfaces/AppTablePropsWithSelector.md)
[NextOverview](/table/latest/docs/overview)