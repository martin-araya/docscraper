---
title: polar files - Polar
source_url: https://polar.sh/docs/integrate/cli/reference/files
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:35:58.908440Z'
content_hash: 66aedaf6df87a243d8d40b25e80a7cf0d064a14ad3ff18864fb64acab8cba10b
breadcrumbs: []
parent: null
order: 48
license: null
---

API resources

# polar files <a id="page-title"></a>

Arguments and flags for every polar files command
```bash
polar files <subcommand> [flags]
```
**Subcommands**

- [`polar files delete`](#polar-files-delete) Delete a file.
- [`polar files list`](#polar-files-list) List files.

## polar files delete <a id="polar-files-delete"></a>
Delete a file.

```bash
polar files delete [flags] <id>
```
**Arguments**

| Argument | Type | Description |
|---|---|---|
| `id` | `string` |   |
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--confirm`, `-c` | `boolean` | Skip the confirmation prompt for destructive requests |
| `--org` | `string` | Organization ID or slug for this invocation only |

## polar files list <a id="polar-files-list"></a>
List files.

```bash
polar files list [flags]
```
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--data`, `-d` | `string` | JSON object; explicitly supplied flags override its top-level keys |
| `--organization-id`, `--org` | `string` | Filter by organization ID. Defaults to the active organization. |
| `--ids` | `string` | Filter by file ID. |
| `--page` | `integer` | Page number, defaults to 1. |
| `--limit` | `integer` | Size of a page, defaults to 10. Maximum is 100. |
