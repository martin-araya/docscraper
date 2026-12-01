---
title: AppColumnDefBase | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/type-aliases/AppColumnDefBase
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:02.334191Z'
content_hash: ec53bcda3fb42906bbab56dd858d6c93b5f6ac8ab7affb1925dbbfc1db4133f1
breadcrumbs: []
parent: null
order: 20
license: null
---

# AppColumnDefBase
ts

```ts
type AppColumnDefBase<TFeatures, TData, TValue, TCellComponents, THeaderComponents> = Omit<IdentifiedColumnDef<TFeatures, TData, TValue>, "cell" | "header" | "footer"> & object;
```

Defined in: [src/createTableHook.tsx:92](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L92)
Enhanced column definition base with pre-bound components in cell/header/footer contexts.
## Type Declaration[#](#type-declaration) <a id="type-declaration"></a>

### cell?[#](#cell) <a id="cell"></a>
ts

```ts
optional cell?: AppColumnDefTemplate<AppCellContext<TFeatures, TData, TValue, TCellComponents>>;
```

### footer?[#](#footer) <a id="footer"></a>
ts

```ts
optional footer?: AppColumnDefTemplate<AppHeaderContext<TFeatures, TData, TValue, THeaderComponents>>;
```

### header?[#](#header) <a id="header"></a>
ts

```ts
optional header?: AppColumnDefTemplate<AppHeaderContext<TFeatures, TData, TValue, THeaderComponents>>;
```

## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TFeatures[#](#tfeatures) <a id="tfeatures"></a>

TFeatures *extends* TableFeatures
### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
### TValue[#](#tvalue) <a id="tvalue"></a>

TValue *extends* CellData
### TCellComponents[#](#tcellcomponents) <a id="tcellcomponents"></a>

TCellComponents *extends* Record\<string, ComponentType\<any\>\>
### THeaderComponents[#](#theadercomponents) <a id="theadercomponents"></a>

THeaderComponents *extends* Record\<string, ComponentType\<any\>\>
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/type-aliases/AppColumnDefBase.md)
[NextOverview](/table/latest/docs/overview)