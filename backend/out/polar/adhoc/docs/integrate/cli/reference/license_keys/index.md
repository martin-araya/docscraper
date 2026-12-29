---
title: polar license_keys - Polar
source_url: https://polar.sh/docs/integrate/cli/reference/license_keys
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:32.108338Z'
content_hash: 69b6a0fa6e8b11714015a0524d5b4631915fe0ecfbe73aba928be39683a0d633
breadcrumbs: []
parent: null
order: 49
license: null
---

API resources

# polar license\_keys <a id="page-title"></a>

Arguments and flags for every polar license\_keys command
```bash
polar license_keys <subcommand> [flags]
```
**Subcommands**

- [`polar license_keys get`](#polar-license_keys-get) Get a license key.
- [`polar license_keys get_activation`](#polar-license_keys-get_activation) Get a license key activation.
- [`polar license_keys list`](#polar-license_keys-list) Get license keys connected to the given organization & filters.
- [`polar license_keys rotate`](#polar-license_keys-rotate) Rotate a license key.
- [`polar license_keys update`](#polar-license_keys-update) Update a license key.

## polar license\_keys get <a id="polar-license_keys-get"></a>
Get a license key.

```bash
polar license_keys get [flags] <id>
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

## polar license\_keys get\_activation <a id="polar-license_keys-get_activation"></a>
Get a license key activation.

```bash
polar license_keys get_activation [flags] <id> <activation_id>
```
**Arguments**

| Argument | Type | Description |
|---|---|---|
| `id` | `string` |   |
| `activation_id` | `string` |   |
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--org` | `string` | Organization ID or slug for this invocation only |

## polar license\_keys list <a id="polar-license_keys-list"></a>
Get license keys connected to the given organization & filters.

```bash
polar license_keys list [flags]
```
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--data`, `-d` | `string` | JSON object; explicitly supplied flags override its top-level keys |
| `--organization-id`, `--org` | `string` | Filter by organization ID. Defaults to the active organization. |
| `--benefit-id` | `string` | Filter by benefit ID. |
| `--status` | `choice` | Filter by license key status. (choices: granted, revoked, disabled) |
| `--page` | `integer` | Page number, defaults to 1. |
| `--limit` | `integer` | Size of a page, defaults to 10. Maximum is 100. |

## polar license\_keys rotate <a id="polar-license_keys-rotate"></a>
Rotate a license key.

```bash
polar license_keys rotate [flags] <id>
```
**Arguments**

| Argument | Type | Description |
|---|---|---|
| `id` | `string` |   |
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--confirm`, `-c` | `boolean` | Skip the confirmation prompt for destructive requests |
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--org` | `string` | Organization ID or slug for this invocation only |

## polar license\_keys update <a id="polar-license_keys-update"></a>
Update a license key.

```bash
polar license_keys update [flags] <id>
```
**Arguments**

| Argument | Type | Description |
|---|---|---|
| `id` | `string` |   |
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--confirm`, `-c` | `boolean` | Skip the confirmation prompt for destructive requests |
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--org` | `string` | Organization ID or slug for this invocation only |
| `--data`, `-d` | `string` | JSON object; explicitly supplied flags override its top-level keys |
| `--status` | `choice` | status (choices: granted, revoked, disabled) |
| `--usage` | `integer` | usage |
| `--limit-activations` | `integer` | limit\_activations |
| `--limit-usage` | `integer` | limit\_usage |
| `--expires-at` | `string` | expires\_at |
