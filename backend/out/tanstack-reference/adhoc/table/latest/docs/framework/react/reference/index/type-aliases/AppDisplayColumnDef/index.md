---
title: AppDisplayColumnDef | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/type-aliases/AppDisplayColumnDef
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:08.826543Z'
content_hash: 0b93ef9da8a6e2cf24b070e4849183a6e6e082214cdeaad9aad1c090216ec34d
breadcrumbs: []
parent: null
order: 23
license: null
---

# AppDisplayColumnDef
ts

```ts
type AppDisplayColumnDef<TFeatures, TData, TCellComponents, THeaderComponents> = Omit<DisplayColumnDef<TFeatures, TData, unknown>, "cell" | "header" | "footer"> & object;
```

Defined in: [src/createTableHook.tsx:116](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHook.tsx#L116)
Enhanced display column definition with pre-bound components.
## Type Declaration[#](#type-declaration) <a id="type-declaration"></a>

### cell?[#](#cell) <a id="cell"></a>
ts

```ts
optional cell?: AppColumnDefTemplate<AppCellContext<TFeatures, TData, unknown, TCellComponents>>;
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
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/type-aliases/AppDisplayColumnDef.md)
[NextOverview](/table/latest/docs/overview)