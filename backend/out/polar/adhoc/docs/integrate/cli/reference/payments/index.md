---
title: polar payments - Polar
source_url: https://polar.sh/docs/integrate/cli/reference/payments
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:57.558972Z'
content_hash: 283b0da30d623d6a6fcb2441eace89014374729323f46673bba29ce9ec34d1df
breadcrumbs: []
parent: null
order: 55
license: null
---

API resources

# polar payments <a id="page-title"></a>

Arguments and flags for every polar payments command
```bash
polar payments <subcommand> [flags]
```
**Subcommands**

- [`polar payments get`](#polar-payments-get) Get a payment by ID.
- [`polar payments list`](#polar-payments-list) List payments.

## polar payments get <a id="polar-payments-get"></a>
Get a payment by ID.

```bash
polar payments get [flags] <id>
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

## polar payments list <a id="polar-payments-list"></a>
List payments.

```bash
polar payments list [flags]
```
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--data`, `-d` | `string` | JSON object; explicitly supplied flags override its top-level keys |
| `--organization-id`, `--org` | `string` | Filter by organization ID. Defaults to the active organization. |
| `--checkout-id` | `string` | Filter by checkout ID. |
| `--order-id` | `string` | Filter by order ID. |
| `--customer-id` | `string` | Filter by customer ID. |
| `--status` | `choice` | Filter by payment status. (choices: pending, succeeded, failed) |
| `--method` | `string` | Filter by payment method. |
| `--customer-email` | `string` | Filter by customer email. |
| `--page` | `integer` | Page number, defaults to 1. |
| `--limit` | `integer` | Size of a page, defaults to 10. Maximum is 100. |
| `--sorting` | `choice` | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. (choices: created\_at, -created\_at, status, -status, amount, -amount, method, -method) |
