---
title: AppHeaderPropsWithoutSelector | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/interfaces/AppHeaderPropsWithoutSelector
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:05.120709Z'
content_hash: bc9dc928d5c0b0e9914a644d12827cd1e63d0ed427f3c375d3040c4790658eae
breadcrumbs: []
parent: null
order: 13
license: null
---

# AppHeaderPropsWithoutSelector

Defined in: [src/createTableHook.tsx:434](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L434)
Props for AppHeader/AppFooter component - without selector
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

### children[#](#children) <a id="children"></a>
ts

```ts
children: (header) => ReactNode;
```

Defined in: [src/createTableHook.tsx:441](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L441)
#### Parameters[#](#parameters) <a id="parameters"></a>

##### header[#](#header) <a id="header"></a>

Header\_Core\<TFeatures, TData, TValue\> & ExtractFeatureMapTypes\<TFeatures, Header\_FeatureMap\> & THeaderComponents & object
#### Returns[#](#returns) <a id="returns"></a>

ReactNode
---

### header[#](#header-2) <a id="header-2"></a>
ts

```ts
header: Header<TFeatures, TData, TValue>;
```

Defined in: [src/createTableHook.tsx:440](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L440)
---

### selector?[#](#selector) <a id="selector"></a>
ts

```ts
optional selector?: undefined;
```

Defined in: [src/createTableHook.tsx:445](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L445)
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/interfaces/AppHeaderPropsWithoutSelector.md)
[NextOverview](/table/latest/docs/overview)