---
title: SubscribeProps | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/type-aliases/SubscribeProps
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:08.232921Z'
content_hash: 7c8bf6d269fc7082fe962e894f663e29c56de21b28dbdf3f7c86865990b96a48
breadcrumbs: []
parent: null
order: 31
license: null
---

# SubscribeProps
ts

```ts
type SubscribeProps<TFeatures, TSelected, TSourceValue> =
  | SubscribePropsWithStore<TFeatures, TSelected>
  | SubscribePropsWithSourceIdentity<TSourceValue>
| SubscribePropsWithSourceWithSelector<TSourceValue, TSelected>;
```

Defined in: [src/Subscribe.ts:66](https://github.com/TanStack/table/blob/main/packages/react-table/src/Subscribe.ts#L66)
## Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

### TFeatures[#](#tfeatures) <a id="tfeatures"></a>

TFeatures *extends* TableFeatures
### TSelected[#](#tselected) <a id="tselected"></a>

TSelected = unknown
### TSourceValue[#](#tsourcevalue) <a id="tsourcevalue"></a>

TSourceValue = unknown
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/type-aliases/SubscribeProps.md)
[NextOverview](/table/latest/docs/overview)