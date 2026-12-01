---
title: SubscribePropsWithStore | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/type-aliases/SubscribePropsWithStore
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:02.051931Z'
content_hash: 2708a942df250bba1c405a10035706b4450331a7fed985f4c222a0eb6eb10176
breadcrumbs: []
parent: null
order: 35
license: null
---

# SubscribePropsWithStore
ts

```ts
type SubscribePropsWithStore<TFeatures, TSelected> = object;
```

Defined in: [src/Subscribe.ts:20](https://github.com/TanStack/table/blob/main/packages/react-table/src/Subscribe.ts#L20)
Subscribe to table.store (full table state). The selector receives the full
TableState.
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TFeatures[#](#tfeatures) <a id="tfeatures"></a>

TFeatures *extends* TableFeatures
### TSelected[#](#tselected) <a id="tselected"></a>

TSelected
## Properties[#](#properties) <a id="properties"></a>

### children[#](#children) <a id="children"></a>
ts

```ts
children: ((state) => ReactNode) | ReactNode;
```

Defined in: [src/Subscribe.ts:33](https://github.com/TanStack/table/blob/main/packages/react-table/src/Subscribe.ts#L33)
---

### selector[#](#selector) <a id="selector"></a>
ts

```ts
selector: (state) => TSelected;
```

Defined in: [src/Subscribe.ts:32](https://github.com/TanStack/table/blob/main/packages/react-table/src/Subscribe.ts#L32)
Select from full table state. Re-renders when the selected value changes
(shallow compare).
Required in store mode so you never accidentally subscribe to the whole
store without an explicit projection.
#### Parameters[#](#parameters) <a id="parameters"></a>

##### state[#](#state) <a id="state"></a>

TableState\<TFeatures\>
#### Returns[#](#returns) <a id="returns"></a>

TSelected
---

### source[#](#source) <a id="source"></a>
ts

```ts
source: SubscribeSource<TableState<TFeatures>>;
```

Defined in: [src/Subscribe.ts:24](https://github.com/TanStack/table/blob/main/packages/react-table/src/Subscribe.ts#L24)
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/type-aliases/SubscribePropsWithStore.md)
[NextOverview](/table/latest/docs/overview)