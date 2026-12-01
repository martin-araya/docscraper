---
title: SubscribePropsWithSourceWithSelector | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/type-aliases/SubscribePropsWithSourceWithSelector
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:07.793997Z'
content_hash: ca873ac6f78dd7f2446ff546e9d0599d987bdf725bacb86359f0ef2f6fc54893
breadcrumbs: []
parent: null
order: 34
license: null
---

# SubscribePropsWithSourceWithSelector
ts

```ts
type SubscribePropsWithSourceWithSelector<TSourceValue, TSelected> = object;
```

Defined in: [src/Subscribe.ts:51](https://github.com/TanStack/table/blob/main/packages/react-table/src/Subscribe.ts#L51)
Subscribe to a projected value from a source (atom or store). The selector
receives the source value; children receive the projected TSelected.
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TSourceValue[#](#tsourcevalue) <a id="tsourcevalue"></a>

TSourceValue
### TSelected[#](#tselected) <a id="tselected"></a>

TSelected
## Properties[#](#properties) <a id="properties"></a>

### children[#](#children) <a id="children"></a>
ts

```ts
children: ((state) => ReactNode) | ReactNode;
```

Defined in: [src/Subscribe.ts:54](https://github.com/TanStack/table/blob/main/packages/react-table/src/Subscribe.ts#L54)
---

### selector[#](#selector) <a id="selector"></a>
ts

```ts
selector: (state) => TSelected;
```

Defined in: [src/Subscribe.ts:53](https://github.com/TanStack/table/blob/main/packages/react-table/src/Subscribe.ts#L53)
#### Parameters[#](#parameters) <a id="parameters"></a>

##### state[#](#state) <a id="state"></a>

TSourceValue
#### Returns[#](#returns) <a id="returns"></a>

TSelected
---

### source[#](#source) <a id="source"></a>
ts

```ts
source: SubscribeSource<TSourceValue>;
```

Defined in: [src/Subscribe.ts:52](https://github.com/TanStack/table/blob/main/packages/react-table/src/Subscribe.ts#L52)
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/type-aliases/SubscribePropsWithSourceWithSelector.md)
[NextOverview](/table/latest/docs/overview)