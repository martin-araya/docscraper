---
title: AppGroupColumnDef | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/type-aliases/AppGroupColumnDef
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:04.841970Z'
content_hash: a98c7e46abe6bcd6d8fa7a60c25ecc3202c91934052d9282bf54d5589876760a
breadcrumbs: []
parent: null
order: 24
license: null
---

# AppGroupColumnDef
ts

```ts
type AppGroupColumnDef<TFeatures, TData, TCellComponents, THeaderComponents> = Omit<GroupColumnDef<TFeatures, TData, unknown>, "cell" | "header" | "footer" | "columns"> & object;
```

Defined in: [src/createTableHook.tsx:139](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L139)
Enhanced group column definition with pre-bound components.
## Type Declaration[#](#type-declaration) <a id="type-declaration"></a>

### cell?[#](#cell) <a id="cell"></a>
ts

```ts
optional cell?: AppColumnDefTemplate<AppCellContext<TFeatures, TData, unknown, TCellComponents>>;
```

### columns?[#](#columns) <a id="columns"></a>
ts

```ts
optional columns?: ReadonlyArray<ColumnDef<TFeatures, TData, unknown>>;
```

### footer?[#](#footer) <a id="footer"></a>
ts

```ts
optional footer?: AppColumnDefTemplate<AppHeaderContext<TFeatures, TData, unknown, THeaderComponents>>;
```

### header?[#](#header) <a id="header"></a>
ts

```ts
optional header?: AppColumnDefTemplate<AppHeaderContext<TFeatures, TData, unknown, THeaderComponents>>;
```

## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TFeatures[#](#tfeatures) <a id="tfeatures"></a>

TFeatures *extends* TableFeatures
### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData
### TCellComponents[#](#tcellcomponents) <a id="tcellcomponents"></a>

TCellComponents *extends* Record\<string, ComponentType\<any\>\>
### THeaderComponents[#](#theadercomponents) <a id="theadercomponents"></a>

THeaderComponents *extends* Record\<string, ComponentType\<any\>\>
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/type-aliases/AppGroupColumnDef.md)
[NextOverview](/table/latest/docs/overview)