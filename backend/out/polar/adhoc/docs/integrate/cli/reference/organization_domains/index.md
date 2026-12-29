---
title: polar organization_domains - Polar
source_url: https://polar.sh/docs/integrate/cli/reference/organization_domains
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:18.596683Z'
content_hash: c856647e885aa88cee025690f5944e49c5af2bb14221a5e6f63d4903703d0811
breadcrumbs: []
parent: null
order: 53
license: null
---

API resources

# polar organization\_domains <a id="page-title"></a>

Arguments and flags for every polar organization\_domains command
```bash
polar organization_domains <subcommand> [flags]
```
**Subcommands**

- [`polar organization_domains create`](#polar-organization_domains-create) Add a domain to an organization, pending verification. (preview, API 2027-01)
- [`polar organization_domains delete`](#polar-organization_domains-delete) Remove a domain from an organization. (preview, API 2027-01)
- [`polar organization_domains list`](#polar-organization_domains-list) List the domains of an organization, verified or pending. (preview, API 2027-01)
- [`polar organization_domains verify`](#polar-organization_domains-verify) Verify a domain by looking up its DNS TXT record. (preview, API 2027-01)

## polar organization\_domains create <a id="polar-organization_domains-create"></a>
Add a domain to an organization, pending verification. (preview, API 2027-01)

```bash
polar organization_domains create [flags] <id>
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
| `--domain` | `string` | Required. Domain name, without scheme or path. |

## polar organization\_domains delete <a id="polar-organization_domains-delete"></a>
Remove a domain from an organization. (preview, API 2027-01)

```bash
polar organization_domains delete [flags] <domain_id> <id>
```
**Arguments**

| Argument | Type | Description |
|---|---|---|
| `domain_id` | `string` |   |
| `id` | `string` |   |
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--confirm`, `-c` | `boolean` | Skip the confirmation prompt for destructive requests |
| `--org` | `string` | Organization ID or slug for this invocation only |

## polar organization\_domains list <a id="polar-organization_domains-list"></a>
List the domains of an organization, verified or pending. (preview, API 2027-01)

```bash
polar organization_domains list [flags] <id>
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
| `--page` | `integer` | Page number, defaults to 1. |
| `--limit` | `integer` | Size of a page, defaults to 10. Maximum is 100. |

## polar organization\_domains verify <a id="polar-organization_domains-verify"></a>
Verify a domain by looking up its DNS TXT record. (preview, API 2027-01)

```bash
polar organization_domains verify [flags] <domain_id> <id>
```
**Arguments**

| Argument | Type | Description |
|---|---|---|
| `domain_id` | `string` |   |
| `id` | `string` |   |
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--org` | `string` | Organization ID or slug for this invocation only |
