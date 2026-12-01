---
title: SubscribePropsWithSource | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/type-aliases/SubscribePropsWithSource
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:09.329508Z'
content_hash: f902716866ee294bdf3fa69ee9de0474502646a7f88c9f56e204f7f19ba5c0c0
breadcrumbs: []
parent: null
order: 32
license: null
---

# SubscribePropsWithSource
ts

```ts
type SubscribePropsWithSource<TSourceValue, TSelected> =
  | SubscribePropsWithSourceIdentity<TSourceValue>
| SubscribePropsWithSourceWithSelector<TSourceValue, TSelected>;
```

Defined in: [src/Subscribe.ts:62](https://github.com/TanStack/table/blob/main/packages/react-table/src/Subscribe.ts#L62)
Subscribe to a single source — atom or store (identity or projected). Prefer
[SubscribePropsWithSourceIdentity](/table/latest/docs/framework/react/reference/index/type-aliases/SubscribePropsWithSourceIdentity) or [SubscribePropsWithSourceWithSelector](/table/latest/docs/framework/react/reference/index/type-aliases/SubscribePropsWithSourceWithSelector)
for clearer inference when selector is omitted.
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TSourceValue[#](#tsourcevalue) <a id="tsourcevalue"></a>

TSourceValue
### TSelected[#](#tselected) <a id="tselected"></a>

TSelected = TSourceValue
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/type-aliases/SubscribePropsWithSource.md)
[NextOverview](/table/latest/docs/overview)