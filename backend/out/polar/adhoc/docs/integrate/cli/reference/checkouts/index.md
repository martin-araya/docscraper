---
title: polar checkouts - Polar
source_url: https://polar.sh/docs/integrate/cli/reference/checkouts
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:22.973316Z'
content_hash: 77156dbf5a319c19f677cd805d2b2b3bac58ebeaf30a89845ddc35c2a5cafd87
breadcrumbs: []
parent: null
order: 40
license: null
---

API resources

# polar checkouts <a id="page-title"></a>

Arguments and flags for every polar checkouts command
```bash
polar checkouts <subcommand> [flags]
```
**Subcommands**

- [`polar checkouts get`](#polar-checkouts-get) Get a checkout session by ID.
- [`polar checkouts list`](#polar-checkouts-list) List checkout sessions.

## polar checkouts get <a id="polar-checkouts-get"></a>
Get a checkout session by ID.

```bash
polar checkouts get [flags] <id>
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

## polar checkouts list <a id="polar-checkouts-list"></a>
List checkout sessions.

```bash
polar checkouts list [flags]
```
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--data`, `-d` | `string` | JSON object; explicitly supplied flags override its top-level keys |
| `--organization-id`, `--org` | `string` | Filter by organization ID. Defaults to the active organization. |
| `--product-id` | `string` | Filter by product ID. |
| `--external-product-id` | `string` | Filter by product external ID. |
| `--customer-id` | `string` | Filter by customer ID. |
| `--external-customer-id` | `string` | Filter by customer external ID. |
| `--status` | `choice` | Filter by checkout session status. (choices: open, expired, confirmed, succeeded, failed) |
| `--query` | `string` | Filter by customer email. |
| `--created-after` | `string` | Only include checkout sessions created after this date. |
| `--created-before` | `string` | Only include checkout sessions created before this date. |
| `--page` | `integer` | Page number, defaults to 1. |
| `--limit` | `integer` | Size of a page, defaults to 10. Maximum is 100. |
| `--sorting` | `choice` | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. (choices: created\_at, -created\_at, expires\_at, -expires\_at, status, -status) |
