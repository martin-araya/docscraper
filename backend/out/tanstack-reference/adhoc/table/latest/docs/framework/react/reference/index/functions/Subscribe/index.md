---
title: Subscribe | TanStack Table React Docs
source_url: https://tanstack.com/table/latest/docs/framework/react/reference/index/functions/Subscribe
tech: tanstack-reference
version: adhoc
scraped_at: '2026-12-01T01:35:02.617515Z'
content_hash: 58801c95b224142b50e97090903a8c3109d46696a9f84d72c2276df598d755ee
breadcrumbs: []
parent: null
order: 3
license: null
---

# Subscribe

## Call Signature[#](#call-signature) <a id="call-signature"></a>
ts

```ts
function Subscribe<TSourceValue>(props): ReactNode | Promise<ReactNode>;
```

Defined in: [src/Subscribe.ts:122](https://github.com/TanStack/table/blob/main/packages/react-table/src/Subscribe.ts#L122)
A React component that allows you to subscribe to the table state.
This is useful for opting into state re-renders for specific parts of the table state.
For table.Subscribe from useTable, prefer that API — it uses overloads so JSX
contextual typing works. This standalone component uses a union props type.
### Type Parameters[#](#type-parameters) <a id="type-parameters"></a>

#### TSourceValue[#](#tsourcevalue) <a id="tsourcevalue"></a>

TSourceValue
### Parameters[#](#parameters) <a id="parameters"></a>

#### props[#](#props) <a id="props"></a>

[SubscribePropsWithSourceIdentity](/table/latest/docs/framework/react/reference/index/type-aliases/SubscribePropsWithSourceIdentity)\<TSourceValue\>
### Returns[#](#returns) <a id="returns"></a>

ReactNode | Promise\<ReactNode\>
### Examples[#](#examples) <a id="examples"></a>
tsx

```tsx
// As a standalone component — full store
<Subscribe source={table.store} selector={(state) => ({ rowSelection: state.rowSelection })}>
  {({ rowSelection }) => (
    <div>Selected rows: {Object.keys(rowSelection).length}</div>
  )}
</Subscribe>
```
tsx

```tsx
// Entire source (atom or store) — no selector
<Subscribe source={table.atoms.rowSelection}>
  {(rowSelection) => <div>...</div>}
</Subscribe>
```
tsx

```tsx
// Project source value (e.g. one row’s selection)
<Subscribe
  source={table.atoms.rowSelection}
  selector={(rowSelection) => rowSelection?.[row.id]}
>
  {(selected) => <tr data-selected={!!selected}>...</tr>}
</Subscribe>
```
tsx

```tsx
// As table.Subscribe (table instance method)
<table.Subscribe selector={(state) => ({ rowSelection: state.rowSelection })}>
  {({ rowSelection }) => (
    <div>Selected rows: {Object.keys(rowSelection).length}</div>
  )}
</table.Subscribe>
```

## Call Signature[#](#call-signature-2) <a id="call-signature-2"></a>
ts

```ts
function Subscribe<TSourceValue, TSelected>(props): ReactNode | Promise<ReactNode>;
```

Defined in: [src/Subscribe.ts:125](https://github.com/TanStack/table/blob/main/packages/react-table/src/Subscribe.ts#L125)
A React component that allows you to subscribe to the table state.
This is useful for opting into state re-renders for specific parts of the table state.
For table.Subscribe from useTable, prefer that API — it uses overloads so JSX
contextual typing works. This standalone component uses a union props type.
### Type Parameters[#](#type-parameters-2) <a id="type-parameters-2"></a>

#### TSourceValue[#](#tsourcevalue-2) <a id="tsourcevalue-2"></a>

TSourceValue
#### TSelected[#](#tselected) <a id="tselected"></a>

TSelected
### Parameters[#](#parameters-2) <a id="parameters-2"></a>

#### props[#](#props-2) <a id="props-2"></a>

[SubscribePropsWithSourceWithSelector](/table/latest/docs/framework/react/reference/index/type-aliases/SubscribePropsWithSourceWithSelector)\<TSourceValue, TSelected\>
### Returns[#](#returns-2) <a id="returns-2"></a>

ReactNode | Promise\<ReactNode\>
### Examples[#](#examples-2) <a id="examples-2"></a>
tsx

```tsx
// As a standalone component — full store
<Subscribe source={table.store} selector={(state) => ({ rowSelection: state.rowSelection })}>
  {({ rowSelection }) => (
    <div>Selected rows: {Object.keys(rowSelection).length}</div>
  )}
</Subscribe>
```
tsx

```tsx
// Entire source (atom or store) — no selector
<Subscribe source={table.atoms.rowSelection}>
  {(rowSelection) => <div>...</div>}
</Subscribe>
```
tsx

```tsx
// Project source value (e.g. one row’s selection)
<Subscribe
  source={table.atoms.rowSelection}
  selector={(rowSelection) => rowSelection?.[row.id]}
>
  {(selected) => <tr data-selected={!!selected}>...</tr>}
</Subscribe>
```
tsx

```tsx
// As table.Subscribe (table instance method)
<table.Subscribe selector={(state) => ({ rowSelection: state.rowSelection })}>
  {({ rowSelection }) => (
    <div>Selected rows: {Object.keys(rowSelection).length}</div>
  )}
</table.Subscribe>
```

## Call Signature[#](#call-signature-3) <a id="call-signature-3"></a>
ts

```ts
function Subscribe<TFeatures, TSelected>(props): ReactNode | Promise<ReactNode>;
```

Defined in: [src/Subscribe.ts:128](https://github.com/TanStack/table/blob/main/packages/react-table/src/Subscribe.ts#L128)
A React component that allows you to subscribe to the table state.
This is useful for opting into state re-renders for specific parts of the table state.
For table.Subscribe from useTable, prefer that API — it uses overloads so JSX
contextual typing works. This standalone component uses a union props type.
### Type Parameters[#](#type-parameters-3) <a id="type-parameters-3"></a>

#### TFeatures[#](#tfeatures) <a id="tfeatures"></a>

TFeatures *extends* TableFeatures
#### TSelected[#](#tselected-2) <a id="tselected-2"></a>

TSelected
### Parameters[#](#parameters-3) <a id="parameters-3"></a>

#### props[#](#props-3) <a id="props-3"></a>

[SubscribePropsWithStore](/table/latest/docs/framework/react/reference/index/type-aliases/SubscribePropsWithStore)\<TFeatures, TSelected\>
### Returns[#](#returns-3) <a id="returns-3"></a>

ReactNode | Promise\<ReactNode\>
### Examples[#](#examples-3) <a id="examples-3"></a>
tsx

```tsx
// As a standalone component — full store
<Subscribe source={table.store} selector={(state) => ({ rowSelection: state.rowSelection })}>
  {({ rowSelection }) => (
    <div>Selected rows: {Object.keys(rowSelection).length}</div>
  )}
</Subscribe>
```
tsx

```tsx
// Entire source (atom or store) — no selector
<Subscribe source={table.atoms.rowSelection}>
  {(rowSelection) => <div>...</div>}
</Subscribe>
```
tsx

```tsx
// Project source value (e.g. one row’s selection)
<Subscribe
  source={table.atoms.rowSelection}
  selector={(rowSelection) => rowSelection?.[row.id]}
>
  {(selected) => <tr data-selected={!!selected}>...</tr>}
</Subscribe>
```
tsx

```tsx
// As table.Subscribe (table instance method)
<table.Subscribe selector={(state) => ({ rowSelection: state.rowSelection })}>
  {({ rowSelection }) => (
    <div>Selected rows: {Object.keys(rowSelection).length}</div>
  )}
</table.Subscribe>
```
[Edit on GitHub](https://github.com/tanstack/table/edit/main/docs/framework/react/reference/index/functions/Subscribe.md)
[PreviousCreateTableHookOptions](/table/latest/docs/framework/react/reference/index/type-aliases/CreateTableHookOptions)
[NextFlexRender](/table/latest/docs/framework/react/reference/index/functions/FlexRender-1)