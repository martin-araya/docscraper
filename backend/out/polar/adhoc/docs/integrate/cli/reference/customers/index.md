---
title: polar customers - Polar
source_url: https://polar.sh/docs/integrate/cli/reference/customers
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:20.675408Z'
content_hash: 7e72b1b4bb3cbddcddd2ec972c42598e76c32a2b25a532cddaad74510f12dd8e
breadcrumbs: []
parent: null
order: 44
license: null
---

API resources

# polar customers <a id="page-title"></a>

Arguments and flags for every polar customers command
```bash
polar customers <subcommand> [flags]
```
**Subcommands**

- [`polar customers create`](#polar-customers-create) Create a customer.
- [`polar customers delete`](#polar-customers-delete) Delete a customer.
- [`polar customers delete_external`](#polar-customers-delete_external) Delete a customer by external ID.
- [`polar customers get`](#polar-customers-get) Get a customer by ID.
- [`polar customers get_external`](#polar-customers-get_external) Get a customer by external ID.
- [`polar customers get_state`](#polar-customers-get_state) Get a customer state by ID.
- [`polar customers get_state_external`](#polar-customers-get_state_external) Get a customer state by external ID.
- [`polar customers list`](#polar-customers-list) List customers.
- [`polar customers list_payment_methods`](#polar-customers-list_payment_methods) Get saved payment methods of a customer.
- [`polar customers list_payment_methods_external`](#polar-customers-list_payment_methods_external) Get saved payment methods of a customer by external ID.
- [`polar customers update`](#polar-customers-update) Update a customer.
- [`polar customers update_external`](#polar-customers-update_external) Update a customer by external ID.
- [`polar customers members`](#polar-customers-members)

## polar customers create <a id="polar-customers-create"></a>
Create a customer.

```bash
polar customers create [flags]
```
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--data`, `-d` | `string` | JSON object; explicitly supplied flags override its top-level keys |
| `--metadata` | `string` | Key-value object allowing you to store additional information. JSON: \{“\<key\>”: string \| integer \| number \| boolean\} |
| `--external-id` | `string` | The ID of the customer in your system. This must be unique within the organization. Once set, it can’t be updated. |
| `--name` | `string` | name |
| `--billing-address` | `string` | billing\_address JSON: \{“country”: “AD” \| “AE” \| “AF” \| “AG” \| “AI” \| …, …\} |
| `--tax-id` | `string` | tax\_id |
| `--locale` | `string` | locale |
| `--organization-id`, `--org` | `string` | The ID of the organization owning the customer. Defaults to the active organization. |
| `--owner` | `string` | Optional owner member to create with the customer. If not provided, an owner member will be automatically created using the customer’s email and name. JSON: \{“email”: string, …\} |
| `--type` | `choice` | type (choices: individual, team) |
| `--email` | `string` | The email address of the customer. This must be unique within the organization. The email address of the team customer. Optional for team customers — if omitted, an owner with an email must be provided. |

## polar customers delete <a id="polar-customers-delete"></a>
Delete a customer.

```bash
polar customers delete [flags] <id>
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
| `--data`, `-d` | `string` | JSON object; explicitly supplied flags override its top-level keys |
| `--anonymize` | `boolean` | If true, also anonymize the customer’s personal data for GDPR compliance. This replaces email with a hashed version, hashes name and billing name (name preserved for businesses with tax\_id), clears billing address, and removes OAuth account data. |

## polar customers delete\_external <a id="polar-customers-delete_external"></a>
Delete a customer by external ID.

```bash
polar customers delete_external [flags] <external_id>
```
**Arguments**

| Argument | Type | Description |
|---|---|---|
| `external_id` | `string` |   |
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--confirm`, `-c` | `boolean` | Skip the confirmation prompt for destructive requests |
| `--org` | `string` | Organization ID or slug for this invocation only |
| `--data`, `-d` | `string` | JSON object; explicitly supplied flags override its top-level keys |
| `--anonymize` | `boolean` | If true, also anonymize the customer’s personal data for GDPR compliance. |

## polar customers get <a id="polar-customers-get"></a>
Get a customer by ID.

```bash
polar customers get [flags] <id>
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

## polar customers get\_external <a id="polar-customers-get_external"></a>
Get a customer by external ID.

```bash
polar customers get_external [flags] <external_id>
```
**Arguments**

| Argument | Type | Description |
|---|---|---|
| `external_id` | `string` |   |
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--org` | `string` | Organization ID or slug for this invocation only |

## polar customers get\_state <a id="polar-customers-get_state"></a>
Get a customer state by ID.

```bash
polar customers get_state [flags] <id>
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

## polar customers get\_state\_external <a id="polar-customers-get_state_external"></a>
Get a customer state by external ID.

```bash
polar customers get_state_external [flags] <external_id>
```
**Arguments**

| Argument | Type | Description |
|---|---|---|
| `external_id` | `string` |   |
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--org` | `string` | Organization ID or slug for this invocation only |

## polar customers list <a id="polar-customers-list"></a>
List customers.

```bash
polar customers list [flags]
```
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--data`, `-d` | `string` | JSON object; explicitly supplied flags override its top-level keys |
| `--organization-id`, `--org` | `string` | Filter by organization ID. Defaults to the active organization. |
| `--email` | `string` | Filter by exact email. |
| `--query` | `string` | Filter by name, email, or external ID. |
| `--active` | `boolean` | Filter by active customers, i.e. customers with at least one trialing, active or past\_due subscription. |
| `--page` | `integer` | Page number, defaults to 1. |
| `--limit` | `integer` | Size of a page, defaults to 10. Maximum is 100. |
| `--sorting` | `choice` | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. (choices: created\_at, -created\_at, email, -email, name, -name) |
| `--metadata` | `string` | Filter by metadata key-value pairs. JSON: \{“\<key\>”: string \| integer \| boolean \| array of string \| array of integer \| array of boolean\} |

## polar customers list\_payment\_methods <a id="polar-customers-list_payment_methods"></a>
Get saved payment methods of a customer.

```bash
polar customers list_payment_methods [flags] <id>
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

## polar customers list\_payment\_methods\_external <a id="polar-customers-list_payment_methods_external"></a>
Get saved payment methods of a customer by external ID.

```bash
polar customers list_payment_methods_external [flags] <external_id>
```
**Arguments**

| Argument | Type | Description |
|---|---|---|
| `external_id` | `string` |   |
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--org` | `string` | Organization ID or slug for this invocation only |
| `--data`, `-d` | `string` | JSON object; explicitly supplied flags override its top-level keys |
| `--page` | `integer` | Page number, defaults to 1. |
| `--limit` | `integer` | Size of a page, defaults to 10. Maximum is 100. |

## polar customers update <a id="polar-customers-update"></a>
Update a customer.

```bash
polar customers update [flags] <id>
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
| `--metadata` | `string` | Key-value object allowing you to store additional information. JSON: \{“\<key\>”: string \| integer \| number \| boolean\} |
| `--email` | `string` | The email address of the customer. This must be unique within the organization. |
| `--name` | `string` | name |
| `--billing-address` | `string` | billing\_address JSON: \{“country”: “AD” \| “AE” \| “AF” \| “AG” \| “AI” \| …, …\} |
| `--tax-id` | `string` | tax\_id |
| `--locale` | `string` | locale |
| `--external-id` | `string` | The ID of the customer in your system. This must be unique within the organization. Once set, it can’t be updated. |
| `--type` | `choice` | The customer type. Can only be upgraded from ‘individual’ to ‘team’, never downgraded. (choices: individual, team) |

## polar customers update\_external <a id="polar-customers-update_external"></a>
Update a customer by external ID.

```bash
polar customers update_external [flags] <external_id>
```
**Arguments**

| Argument | Type | Description |
|---|---|---|
| `external_id` | `string` |   |
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--confirm`, `-c` | `boolean` | Skip the confirmation prompt for destructive requests |
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--org` | `string` | Organization ID or slug for this invocation only |
| `--data`, `-d` | `string` | JSON object; explicitly supplied flags override its top-level keys |
| `--metadata` | `string` | Key-value object allowing you to store additional information. JSON: \{“\<key\>”: string \| integer \| number \| boolean\} |
| `--email` | `string` | The email address of the customer. This must be unique within the organization. |
| `--name` | `string` | name |
| `--billing-address` | `string` | billing\_address JSON: \{“country”: “AD” \| “AE” \| “AF” \| “AG” \| “AI” \| …, …\} |
| `--tax-id` | `string` | tax\_id |
| `--locale` | `string` | locale |

## polar customers members <a id="polar-customers-members"></a>

```bash
polar customers members <subcommand> [flags]
```
**Subcommands**

- [`polar customers members create`](#polar-customers-members-create) Create a new member for a customer.
- [`polar customers members create_external`](#polar-customers-members-create_external) Create a new member for a customer identified by its external ID.
- [`polar customers members delete`](#polar-customers-members-delete) Delete a member of a customer.
- [`polar customers members delete_external`](#polar-customers-members-delete_external) Delete a member by external ID for a customer identified by its external ID.
- [`polar customers members get`](#polar-customers-members-get) Get a member of a customer by its ID.
- [`polar customers members get_external`](#polar-customers-members-get_external) Get a member by external ID for a customer identified by its external ID.
- [`polar customers members list`](#polar-customers-members-list) List the members of a customer.
- [`polar customers members list_external`](#polar-customers-members-list_external) List the members of a customer identified by its external ID.
- [`polar customers members update`](#polar-customers-members-update) Update a member of a customer.
- [`polar customers members update_external`](#polar-customers-members-update_external) Update a member by external ID for a customer identified by its external ID.

## polar customers members create <a id="polar-customers-members-create"></a>
Create a new member for a customer.

```bash
polar customers members create [flags] <id>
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
| `--email` | `string` | Required. The email address of the member. |
| `--name` | `string` | name |
| `--external-id` | `string` | The ID of the member in your system. This must be unique within the customer. |
| `--role` | `choice` | The role of the member within the customer. To assign or transfer ownership, use the member update endpoint. (choices: member, billing\_manager) |

## polar customers members create\_external <a id="polar-customers-members-create_external"></a>
Create a new member for a customer identified by its external ID.

```bash
polar customers members create_external [flags] <external_id>
```
**Arguments**

| Argument | Type | Description |
|---|---|---|
| `external_id` | `string` |   |
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--org` | `string` | Organization ID or slug for this invocation only |
| `--data`, `-d` | `string` | JSON object; explicitly supplied flags override its top-level keys |
| `--email` | `string` | Required. The email address of the member. |
| `--name` | `string` | name |
| `--external-id` | `string` | The ID of the member in your system. This must be unique within the customer. |
| `--role` | `choice` | The role of the member within the customer. To assign or transfer ownership, use the member update endpoint. (choices: member, billing\_manager) |

## polar customers members delete <a id="polar-customers-members-delete"></a>
Delete a member of a customer.

```bash
polar customers members delete [flags] <id> <member_id>
```
**Arguments**

| Argument | Type | Description |
|---|---|---|
| `id` | `string` |   |
| `member_id` | `string` |   |
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--confirm`, `-c` | `boolean` | Skip the confirmation prompt for destructive requests |
| `--org` | `string` | Organization ID or slug for this invocation only |

## polar customers members delete\_external <a id="polar-customers-members-delete_external"></a>
Delete a member by external ID for a customer identified by its external ID.

```bash
polar customers members delete_external [flags] <external_id> <member_external_id>
```
**Arguments**

| Argument | Type | Description |
|---|---|---|
| `external_id` | `string` |   |
| `member_external_id` | `string` |   |
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--confirm`, `-c` | `boolean` | Skip the confirmation prompt for destructive requests |
| `--org` | `string` | Organization ID or slug for this invocation only |

## polar customers members get <a id="polar-customers-members-get"></a>
Get a member of a customer by its ID.

```bash
polar customers members get [flags] <id> <member_id>
```
**Arguments**

| Argument | Type | Description |
|---|---|---|
| `id` | `string` |   |
| `member_id` | `string` |   |
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--org` | `string` | Organization ID or slug for this invocation only |

## polar customers members get\_external <a id="polar-customers-members-get_external"></a>
Get a member by external ID for a customer identified by its external ID.

```bash
polar customers members get_external [flags] <external_id> <member_external_id>
```
**Arguments**

| Argument | Type | Description |
|---|---|---|
| `external_id` | `string` |   |
| `member_external_id` | `string` |   |
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--org` | `string` | Organization ID or slug for this invocation only |

## polar customers members list <a id="polar-customers-members-list"></a>
List the members of a customer.

```bash
polar customers members list [flags] <id>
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
| `--role` | `choice` | Filter by member role. (choices: owner, billing\_manager, member) |
| `--page` | `integer` | Page number, defaults to 1. |
| `--limit` | `integer` | Size of a page, defaults to 10. Maximum is 100. |
| `--sorting` | `choice` | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. (choices: created\_at, -created\_at) |

## polar customers members list\_external <a id="polar-customers-members-list_external"></a>
List the members of a customer identified by its external ID.

```bash
polar customers members list_external [flags] <external_id>
```
**Arguments**

| Argument | Type | Description |
|---|---|---|
| `external_id` | `string` |   |
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--org` | `string` | Organization ID or slug for this invocation only |
| `--data`, `-d` | `string` | JSON object; explicitly supplied flags override its top-level keys |
| `--role` | `choice` | Filter by member role. (choices: owner, billing\_manager, member) |
| `--page` | `integer` | Page number, defaults to 1. |
| `--limit` | `integer` | Size of a page, defaults to 10. Maximum is 100. |
| `--sorting` | `choice` | Sorting criterion. Several criteria can be used simultaneously and will be applied in order. Add a minus sign `-` before the criteria name to sort by descending order. (choices: created\_at, -created\_at) |

## polar customers members update <a id="polar-customers-members-update"></a>
Update a member of a customer.

```bash
polar customers members update [flags] <id> <member_id>
```
**Arguments**

| Argument | Type | Description |
|---|---|---|
| `id` | `string` |   |
| `member_id` | `string` |   |
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--confirm`, `-c` | `boolean` | Skip the confirmation prompt for destructive requests |
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--org` | `string` | Organization ID or slug for this invocation only |
| `--data`, `-d` | `string` | JSON object; explicitly supplied flags override its top-level keys |
| `--name` | `string` | name |
| `--email` | `string` | email |
| `--role` | `choice` | The role of the member within the customer. (choices: owner, billing\_manager, member) |

## polar customers members update\_external <a id="polar-customers-members-update_external"></a>
Update a member by external ID for a customer identified by its external ID.

```bash
polar customers members update_external [flags] <external_id> <member_external_id>
```
**Arguments**

| Argument | Type | Description |
|---|---|---|
| `external_id` | `string` |   |
| `member_external_id` | `string` |   |
**Flags**

| Flag | Type | Description |
|---|---|---|
| `--confirm`, `-c` | `boolean` | Skip the confirmation prompt for destructive requests |
| `--fields` | `string` | Only print these fields, comma-separated; use dots for nested ones, e.g. id,name,prices.price\_amount |
| `--org` | `string` | Organization ID or slug for this invocation only |
| `--data`, `-d` | `string` | JSON object; explicitly supplied flags override its top-level keys |
| `--name` | `string` | name |
| `--email` | `string` | email |
| `--role` | `choice` | The role of the member within the customer. (choices: owner, billing\_manager, member) |
