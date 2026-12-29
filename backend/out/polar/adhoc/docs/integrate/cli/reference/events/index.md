---
title: polar events - Polar
source_url: https://polar.sh/docs/integrate/cli/reference/events
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:14.645848Z'
content_hash: 202883da36dd6d527fa34696fc6cbcbef062dea684e0503b814d348970dea434
breadcrumbs: []
parent: null
order: 47
license: null
---

API resources

# polar events <a id="page-title"></a>

Arguments and flags for every polar events command
```bash
polar events <subcommand> [flags]
```
**Subcommands**

- [`polar events get`](#polar-events-get) Get an event by ID.
- [`polar events list_names`](#polar-events-list_names) List event names.

## polar events get <a id="polar-events-get"></a>
Get an event by ID.

```bash
polar events get [flags] <id>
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

## polar events list\_names <a id="polar-events-list_names"></a>
List event names.

```bash
polar events list_names [flags]
```
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--data`, `-d` | `string` | JSON object; explicitly supplied flags override its top-level keys |
| `--organization-id`, `--org` | `string` | Filter by organization ID. Defaults to the active organization. |
| `--customer-id` | `string` | Filter by customer ID. |
| `--external-customer-id` | `string` | Filter by external customer ID. |
| `--source` | `choice` | Filter by event source. (choices: system, user) |
| `--query` | `string` | Query to filter event names. |
| `--page` | `integer` | Page number, defaults to 1. |
| `--limit` | `integer` | Size of a page, defaults to 10. Maximum is 100. |
| `--sorting` | `choice` | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. (choices: name, -name, occurrences, -occurrences, first\_seen, -first\_seen, last\_seen, -last\_seen) |
