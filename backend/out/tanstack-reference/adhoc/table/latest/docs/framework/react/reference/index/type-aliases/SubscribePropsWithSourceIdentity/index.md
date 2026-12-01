---
title: SubscribePropsWithSourceIdentity | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/type-aliases/SubscribePropsWithSourceIdentity
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:00.950310Z'
content_hash: 99fae63e061e52c564a04cf110b114560ac272278ae780cc7cc9e3bbf834429f
breadcrumbs: []
parent: null
order: 33
license: null
---

# SubscribePropsWithSourceIdentity
ts

```ts
type SubscribePropsWithSourceIdentity<TSourceValue> = object;
```

Defined in: [src/Subscribe.ts:41](https://github.com/TanStack/table/blob/main/packages/react-table/src/Subscribe.ts#L41)
Subscribe to the full value of a source (e.g. table.atoms.rowSelection or
table.optionsStore). Omitting selector is equivalent to the identity
selector — children receive TSourceValue.
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TSourceValue[#](#tsourcevalue) <a id="tsourcevalue"></a>

TSourceValue
## Properties[#](#properties) <a id="properties"></a>

### children[#](#children) <a id="children"></a>
ts

```ts
children: ((state) => ReactNode) | ReactNode;
```

Defined in: [src/Subscribe.ts:44](https://github.com/TanStack/table/blob/main/packages/react-table/src/Subscribe.ts#L44)
---

### selector?[#](#selector) <a id="selector"></a>
ts

```ts
optional selector?: undefined;
```

Defined in: [src/Subscribe.ts:43](https://github.com/TanStack/table/blob/main/packages/react-table/src/Subscribe.ts#L43)
---

### source[#](#source) <a id="source"></a>
ts

```ts
source: SubscribeSource<TSourceValue>;
```

Defined in: [src/Subscribe.ts:42](https://github.com/TanStack/table/blob/main/packages/react-table/src/Subscribe.ts#L42)
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/type-aliases/SubscribePropsWithSourceIdentity.md)
[NextOverview](/table/latest/docs/overview)