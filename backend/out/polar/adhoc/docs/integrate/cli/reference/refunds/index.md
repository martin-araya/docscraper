---
title: polar refunds - Polar
source_url: https://polar.sh/docs/integrate/cli/reference/refunds
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:49.138756Z'
content_hash: a5a26623b39d4d1f9be460314db55ca1ed876bebf51aa5157093ba4af8b90b5e
breadcrumbs: []
parent: null
order: 57
license: null
---

API resources

# polar refunds <a id="page-title"></a>

Arguments and flags for every polar refunds command
```bash
polar refunds <subcommand> [flags]
```
**Subcommands**

- [`polar refunds create`](#polar-refunds-create) Create a refund.
- [`polar refunds list`](#polar-refunds-list) List refunds.

## polar refunds create <a id="polar-refunds-create"></a>
Create a refund.

```bash
polar refunds create [flags]
```
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--confirm`, `-c` | `boolean` | Skip the confirmation prompt for destructive requests |
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--org` | `string` | Organization ID or slug for this invocation only |
| `--data`, `-d` | `string` | JSON object; explicitly supplied flags override its top-level keys |
| `--metadata` | `string` | Key-value object allowing you to store additional information. JSON: \{“\<key\>”: string \| integer \| number \| boolean\} |
| `--order-id` | `string` | Required. order\_id |
| `--reason` | `choice` | Required. Reason for the refund. (choices: duplicate, fraudulent, customer\_request, service\_disruption, satisfaction\_guarantee, other) |
| `--amount` | `integer` | Required. Amount to refund in cents. Minimum is 1. |
| `--comment` | `string` | An internal comment about the refund. |
| `--revoke-benefits` | `boolean` | Should this refund trigger the associated customer benefits to be revoked? |

## polar refunds list <a id="polar-refunds-list"></a>
List refunds.

```bash
polar refunds list [flags]
```
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--data`, `-d` | `string` | JSON object; explicitly supplied flags override its top-level keys |
| `--id` | `string` | Filter by refund ID. |
| `--organization-id`, `--org` | `string` | Filter by organization ID. Defaults to the active organization. |
| `--order-id` | `string` | Filter by order ID. |
| `--subscription-id` | `string` | Filter by subscription ID. |
| `--customer-id` | `string` | Filter by customer ID. |
| `--external-customer-id` | `string` | Filter by customer external ID. |
| `--succeeded` | `boolean` | Filter by `succeeded`. |
| `--page` | `integer` | Page number, defaults to 1. |
| `--limit` | `integer` | Size of a page, defaults to 10. Maximum is 100. |
| `--sorting` | `choice` | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. (choices: created\_at, -created\_at, amount, -amount) |
