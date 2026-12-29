---
title: polar orders - Polar
source_url: https://polar.sh/docs/integrate/cli/reference/orders
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:15.648926Z'
content_hash: d1878684d0051938ea6d0e32f8807ff04616bd0a8afba5f279523d5b201948c0
breadcrumbs: []
parent: null
order: 52
license: null
---

API resources

# polar orders <a id="page-title"></a>

Arguments and flags for every polar orders command
```bash
polar orders <subcommand> [flags]
```
**Subcommands**

- [`polar orders generate_invoice`](#polar-orders-generate_invoice) Trigger generation of an order’s invoice.
- [`polar orders get`](#polar-orders-get) Get an order by ID.
- [`polar orders invoice`](#polar-orders-invoice) Get an order’s invoice data.
- [`polar orders list`](#polar-orders-list) List orders.
- [`polar orders receipt`](#polar-orders-receipt) Get a presigned URL to download an order’s receipt PDF.
- [`polar orders update`](#polar-orders-update) Update an order.

## polar orders generate\_invoice <a id="polar-orders-generate_invoice"></a>
Trigger generation of an order’s invoice.

```bash
polar orders generate_invoice [flags] <id>
```
**Arguments**

| Argument | Type | Description |
|---|---|---|
| `id` | `string` |   |
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--org` | `string` | Organization ID or slug for this invocation only |

## polar orders get <a id="polar-orders-get"></a>
Get an order by ID.

```bash
polar orders get [flags] <id>
```
**Arguments**

| Argument | Type | Description |
|---|---|---|
| `id` | `string` |   |
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--org` | `string` | Organization ID or slug for this invocation only |

## polar orders invoice <a id="polar-orders-invoice"></a>
Get an order’s invoice data.

```bash
polar orders invoice [flags] <id>
```
**Arguments**

| Argument | Type | Description |
|---|---|---|
| `id` | `string` |   |
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--org` | `string` | Organization ID or slug for this invocation only |

## polar orders list <a id="polar-orders-list"></a>
List orders.

```bash
polar orders list [flags]
```
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--data`, `-d` | `string` | JSON object; explicitly supplied flags override its top-level keys |
| `--organization-id`, `--org` | `string` | Filter by organization ID. Defaults to the active organization. |
| `--product-id` | `string` | Filter by product ID. |
| `--external-product-id` | `string` | Filter by product external ID. |
| `--product-billing-type` | `choice` | Filter by product billing type. `recurring` will filter data corresponding to subscriptions creations or renewals. `one_time` will filter data corresponding to one-time purchases. (choices: one\_time, recurring) |
| `--discount-id` | `string` | Filter by discount ID. |
| `--customer-id` | `string` | Filter by customer ID. |
| `--external-customer-id` | `string` | Filter by customer external ID. |
| `--checkout-id` | `string` | Filter by checkout ID. |
| `--subscription-id` | `string` | Filter by subscription ID. |
| `--status` | `choice` | Filter by order status. (choices: draft, pending, paid, refunded, partially\_refunded, void) |
| `--query` | `string` | Filter by customer name, email or external ID, invoice number, or an order, customer, subscription or checkout ID. |
| `--created-after` | `string` | Only include orders created after this date |
| `--created-before` | `string` | Only include orders created before this date |
| `--page` | `integer` | Page number, defaults to 1. |
| `--limit` | `integer` | Size of a page, defaults to 10. Maximum is 100. |
| `--sorting` | `choice` | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. (choices: created\_at, -created\_at, status, -status, invoice\_number, -invoice\_number, amount, -amount, net\_amount, -net\_amount, customer, -customer, product, -product, discount, -discount, subscription, -subscription) |
| `--metadata` | `string` | Filter by metadata key-value pairs. JSON: \{“\<key\>”: string \| integer \| boolean \| array of string \| array of integer \| array of boolean\} |

## polar orders receipt <a id="polar-orders-receipt"></a>
Get a presigned URL to download an order’s receipt PDF.

```bash
polar orders receipt [flags] <id>
```
**Arguments**

| Argument | Type | Description |
|---|---|---|
| `id` | `string` |   |
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--org` | `string` | Organization ID or slug for this invocation only |

## polar orders update <a id="polar-orders-update"></a>
Update an order.

```bash
polar orders update [flags] <id>
```
**Arguments**

| Argument | Type | Description |
|---|---|---|
| `id` | `string` |   |
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--org` | `string` | Organization ID or slug for this invocation only |
| `--data`, `-d` | `string` | JSON object; explicitly supplied flags override its top-level keys |
| `--billing-name` | `string` | The name of the customer that should appear on the invoice. |
| `--billing-address` | `string` | The address of the customer that should appear on the invoice. Address fields used for tax calculation can only be updated on draft orders. JSON: \{“country”: “AD” \| “AE” \| “AF” \| “AG” \| “AI” \| …, …\} |
