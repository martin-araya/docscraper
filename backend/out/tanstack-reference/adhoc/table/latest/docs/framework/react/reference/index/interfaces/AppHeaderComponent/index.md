---
title: AppHeaderComponent | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/interfaces/AppHeaderComponent
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:06.050065Z'
content_hash: 901afa37137b0442dead3c865ad1810004652f776f8ff59bcf06d7c453d327f3
breadcrumbs: []
parent: null
order: 11
license: null
---

# AppHeaderComponent

Defined in: [src/createTableHook.tsx:497](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L497)
Component type for AppHeader/AppFooter - wraps a header and provides header context with optional Subscribe
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TFeatures[#](#tfeatures) <a id="tfeatures"></a>

TFeatures *extends* TableFeatures
### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
### THeaderComponents[#](#theadercomponents) <a id="theadercomponents"></a>

THeaderComponents *extends* Record\<string, ComponentType\<any\>\>
## Call Signature[#](#call-signature) <a id="call-signature"></a>
ts

```ts
AppHeaderComponent<TValue>(props): ReactNode;
```

Defined in: [src/createTableHook.tsx:502](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L502)
Component type for AppHeader/AppFooter - wraps a header and provides header context with optional Subscribe
### Type Parameters[#](#type-parameters-2) <a id="type-parameters-2"></a>

#### TValue[#](#tvalue) <a id="tvalue"></a>

TValue *extends* unknown = unknown
### Parameters[#](#parameters) <a id="parameters"></a>

#### props[#](#props) <a id="props"></a>

[AppHeaderPropsWithoutSelector](/table/latest/docs/framework/react/reference/index/interfaces/AppHeaderPropsWithoutSelector)\<TFeatures, TData, TValue, THeaderComponents\>
### Returns[#](#returns) <a id="returns"></a>

ReactNode
## Call Signature[#](#call-signature-2) <a id="call-signature-2"></a>
ts

```ts
AppHeaderComponent<TValue, TSelected>(props): ReactNode;
```

Defined in: [src/createTableHook.tsx:510](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L510)
Component type for AppHeader/AppFooter - wraps a header and provides header context with optional Subscribe
### Type Parameters[#](#type-parameters-3) <a id="type-parameters-3"></a>

#### TValue[#](#tvalue-2) <a id="tvalue-2"></a>

TValue *extends* unknown = unknown
#### TSelected[#](#tselected) <a id="tselected"></a>

TSelected = unknown
### Parameters[#](#parameters-2) <a id="parameters-2"></a>

#### props[#](#props-2) <a id="props-2"></a>

[AppHeaderPropsWithSelector](/table/latest/docs/framework/react/reference/index/interfaces/AppHeaderPropsWithSelector)\<TFeatures, TData, TValue, THeaderComponents, TSelected\>
### Returns[#](#returns-2) <a id="returns-2"></a>

ReactNode
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/interfaces/AppHeaderComponent.md)
[NextOverview](/table/latest/docs/overview)