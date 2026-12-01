---
title: AppTableComponent | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/interfaces/AppTableComponent
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:04.545762Z'
content_hash: a9d2a24c9704e9c8cf922b4eae6b85d14bbfc3f184e4ee09dc583aa12cb669e4
breadcrumbs: []
parent: null
order: 14
license: null
---

# AppTableComponent

Defined in: [src/createTableHook.tsx:524](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L524)
Component type for AppTable - root wrapper with optional Subscribe
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TFeatures[#](#tfeatures) <a id="tfeatures"></a>

TFeatures *extends* TableFeatures
## Call Signature[#](#call-signature) <a id="call-signature"></a>
ts

```ts
AppTableComponent(props): ReactNode;
```

Defined in: [src/createTableHook.tsx:525](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L525)
Component type for AppTable - root wrapper with optional Subscribe
### Parameters[#](#parameters) <a id="parameters"></a>

#### props[#](#props) <a id="props"></a>

[AppTablePropsWithoutSelector](/table/latest/docs/framework/react/reference/index/interfaces/AppTablePropsWithoutSelector)
### Returns[#](#returns) <a id="returns"></a>

ReactNode
## Call Signature[#](#call-signature-2) <a id="call-signature-2"></a>
ts

```ts
AppTableComponent<TSelected>(props): ReactNode;
```

Defined in: [src/createTableHook.tsx:526](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L526)
Component type for AppTable - root wrapper with optional Subscribe
### Type Parameters[#](#type-parameters-2) <a id="type-parameters-2"></a>

#### TSelected[#](#tselected) <a id="tselected"></a>

TSelected
### Parameters[#](#parameters-2) <a id="parameters-2"></a>

#### props[#](#props-2) <a id="props-2"></a>

[AppTablePropsWithSelector](/table/latest/docs/framework/react/reference/index/interfaces/AppTablePropsWithSelector)\<TFeatures, TSelected\>
### Returns[#](#returns-2) <a id="returns-2"></a>

ReactNode
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/interfaces/AppTableComponent.md)
[NextOverview](/table/latest/docs/overview)