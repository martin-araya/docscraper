---
title: createTableHookContexts | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/functions/createTableHookContexts
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:06.114863Z'
content_hash: c9023fc7da5d8982c6be7c8da01b0aedc27f2818ce448267cbc726bd37d96249
breadcrumbs: []
parent: null
order: 5
license: null
---

# createTableHookContexts
ts

```ts
function createTableHookContexts<TFeatures, TData>(): TableHookContexts<TFeatures, TData>;
```

Defined in: [src/createTableHookContexts.tsx:83](https://github.com/TanStack/table/blob/main/packages/react-table/src/createTableHookContexts.tsx#L83)
Creates a fresh, scoped set of table/cell/header contexts (plus matching
context hooks) that you can pass into [createTableHook](/table/latest/docs/framework/react/reference/index/functions/createTableHook). This mirrors
TanStack Form's createFormHookContexts.
You usually do NOT need this: by default createTableHook wires its
AppTable/AppCell/AppHeader providers to a shared module-scoped context,
and you read it with the useTableContext/useCellContext/useHeaderContext
hooks returned from createTableHook. Reach for createTableHookContexts
when you need an *isolated* context, e.g. when nesting one table inside
another and a consumer would otherwise read the wrong (nearest) provider.
Type-safety note: the hooks returned here are typed with TFeatures only.
They do NOT know the component maps you register in createTableHook
(tableComponents/cellComponents/headerComponents), because those are
defined later. For the richest types (the App\* components and your
registered components attached), prefer the use\*Context hooks returned from
your createTableHook call. The hooks here are the escape hatch for reading
context from a module that does not / cannot import the createTableHook
result.
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TFeatures[#](#tfeatures) <a id="tfeatures"></a>

TFeatures *extends* TableFeatures
### TData[#](#tdata) <a id="tdata"></a>

TData *extends* RowData = RowData
## Returns[#](#returns) <a id="returns"></a>

[TableHookContexts](/table/latest/docs/framework/react/reference/index/interfaces/TableHookContexts)\<TFeatures, TData\>
## Example[#](#example) <a id="example"></a>
tsx

```tsx
// scoped-table-context.ts
export const {
  tableContext,
  cellContext,
  headerContext,
  useTableContext,
  useCellContext,
  useHeaderContext,
} = createTableHookContexts<typeof features>()

// table.ts
export const { useAppTable } = createTableHook({
  features,
  tableContext, // <- pass the scoped contexts so the providers use them
  cellContext,
  headerContext,
  tableComponents: { PaginationControls },
})
```
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/functions/createTableHookContexts.md)
[NextOverview](/table/latest/docs/overview)