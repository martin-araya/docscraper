---
title: Manage customers - Polar
source_url: https://polar.sh/docs/features/customer-management
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:18.889052Z'
content_hash: 3519af1a5529c6d27314aa630efebe9dfa61a42e6bb39535741dba6ba743887a
breadcrumbs: []
parent: null
order: 97
license: null
---

Customers

# Manage customers <a id="page-title"></a>

Create, find, edit, delete and anonymize customers from the dashboard, CLI, your agent or the API, and know which webhooks fire.
A **customer** is the person or team that buys from you. Polar creates one when someone completes a checkout, and you can create them ahead of time. See [Customers](/docs/concepts/customers) for how customers map to your users, and [Customer state](/docs/integrate/customer-state) to check what a customer can access.
## Create a customer <a id="create-a-customer"></a>
Create a customer when a user signs up, with your user ID as `external_id`. Usage, free plans and the [Customer Portal](/docs/features/customer-portal/introduction) then work before the first purchase.

<!-- tab: CLI -->

```bash
polar customers create --email jane@example.com --external-id user_123
```
<!-- tab: Prompt -->

```text
Create a customer jane@example.com with external ID user_123 in my Polar sandbox.
```
From your backend:
TypeScript
Python
cURL

```javascript
const customer = await polar.customers.create({
  email: "jane@example.com",
  external_id: "user_123",
  metadata: { plan_source: "signup" },
});
```

```python
customer = polar.customers.create(
    email="jane@example.com",
    external_id="user_123",
    metadata={"plan_source": "signup"},
)
```

```bash
curl -X POST https://sandbox-api.polar.sh/v1/customers/ \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "jane@example.com",
    "external_id": "user_123",
    "metadata": { "plan_source": "signup" }
  }'
```
The examples use the sandbox and API version `2026-10`. The email is unique within your organization.

## External ID <a id="external-id"></a>
Set `external_id` to your user’s ID, so you never need to store Polar’s customer ID. It’s unique within your organization and can’t be changed once set. Every customer endpoint has an `_external` variant that takes it, like `polar customers get_external user_123`. See [External ID](/docs/concepts/customers#external-id).

## Individuals and teams <a id="individuals-and-teams"></a>
A customer’s `type` is `individual` (the default) or `team`. A team separates who pays from who uses the product, through **members** with the roles **Owner** (`owner`), **Billing Manager** (`billing_manager`) and **Member** (`member`).

- Creating a customer also creates its `owner` member, from the customer’s email and name, or from the `owner` you pass.
- A team customer can be created without an email if you pass an `owner` with one.
- An individual can be upgraded to a team. A team can’t go back.
Members are managed under the customer’s **Members** tab, with `polar customers members`, or the [members API](/docs/api-reference/current/customers/list-members). See [Seat-based pricing](/docs/features/seat-based-pricing).

## Customer fields <a id="customer-fields"></a>
**Name**, **Email**, **External ID** and **Metadata** are editable in the dashboard. The rest are set at checkout or over the API.

| Dashboard | API field | Notes |
|---|---|---|
| **Email** | `email` | Unique within your organization. Optional for teams with an owner. |
| **External ID** | `external_id` | Your user ID. Set once. |
| **Name** | `name`, `billing_name` | `billing_name` appears on invoices and falls back to `name`. |
|   | `billing_address`, `tax_id` | Usually collected at checkout. |
|   | `locale` | The customer’s language, used by [localization](/docs/features/checkout/localization). |
| **Metadata** | `metadata` | Your own key-value data. Up to 50 keys, keys up to 40 characters, string values up to 500 characters. |
|   | `type` | `individual` or `team`. |
|   | `email_verified` | Whether the customer verified their email. |
|   | `default_payment_method_id` | The saved method used for renewals. |
|   | `first_user_event_at` | When the first usage event arrived for this customer. |
To set metadata on customers created by checkout, pass `customer_metadata` on the [Checkout Session](/docs/features/checkout/session#metadata).

## Find and edit customers <a id="find-and-edit-customers"></a>

<!-- tab: CLI -->

```bash
polar customers list --query jane
polar customers update_external user_123 --name "Jane Doe" --metadata '{"plan_source":"signup"}'
```
<!-- tab: Prompt -->

```text
Rename the customer with external ID user_123 to Jane Doe in my Polar sandbox.
```
**Active** customers have at least one **Trialing**, **Active** or **Past due** subscription (`--active=true` in the CLI).

## The customer page <a id="the-customer-page"></a>
The customer page has these tabs:

- **Overview**: subscriptions, orders, payments and benefit grants
- **Usage**: consumption per meter. Open a meter for its credit history
- **Events**: the customer’s usage events
- **Members**: shown for team customers
The **⋮** menu in the header has:

| Action | What it does |
|---|---|
| **Copy Customer Portal** | Copies a pre-authenticated [portal link](/docs/features/customer-portal/navigate-customers), valid for one hour |
| **Contact Customer** | Opens an email to the customer |
| **Edit Customer** | Changes **Name**, **Email**, **External ID** and **Metadata** |
| **Add Credits** | Credits units to a meter. See [Credits](/docs/features/usage-based-billing/credits) |
| **Delete Customer** | Deletes the customer. See below |
On the **Overview** tab, **Grant benefit** grants a benefit outside of a purchase.
To export every customer as CSV, open the menu above the customer list and click **Export Customers**. Exporting is dashboard only.

## Delete a customer <a id="delete-a-customer"></a>
Deleting a customer can’t be undone. It immediately:

- Cancels their active subscriptions
- Revokes their benefits
- Clears their `external_id`
Their information is kept on past orders and subscriptions.
**Anonymize** to also remove personal data, for example for a GDPR erasure request. Polar replaces the email with a hash, hashes the name and billing name, clears the billing address and removes connected OAuth accounts. For a business with a tax ID, the name is kept.

> [!NOTE]
> The dashboard’s **Delete Customer** doesn’t anonymize. To anonymize, use the API, the CLI or your agent with `anonymize=true`.

<!-- tab: CLI -->

```bash
polar customers delete_external user_123 --anonymize
```
<!-- tab: Prompt -->

```text
Delete and anonymize the customer with external ID user_123 in my Polar sandbox.
```
TypeScript
Python
cURL

```javascript
await polar.customers.deleteExternal("user_123", { anonymize: true });
```

```python
polar.customers.delete_external("user_123", anonymize=True)
```

```bash
curl -X DELETE "https://sandbox-api.polar.sh/v1/customers/external/user_123?anonymize=true" \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10"
```

## Webhooks <a id="webhooks"></a>

| Event | When |
|---|---|
| `customer.created` | A customer is created, by you or by a checkout |
| `customer.updated` | A customer’s details change |
| `customer.deleted` | A customer is deleted |
| `customer.state_changed` | Also sent with each of the three above, and whenever subscriptions, benefits or meters change. See [Customer state](/docs/integrate/customer-state) |
| `member.created`, `member.updated`, `member.deleted` | A team member changes |

## From the CLI or your agent <a id="from-the-cli-or-your-agent"></a>

| Task | CLI | MCP operation |
|---|---|---|
| Create a customer | `polar customers create` | `customers_create` |
| List or search | `polar customers list` | `customers_list` |
| Get by external ID | `polar customers get_external <external_id>` | `customers_get_external` |
| Update by external ID | `polar customers update_external <external_id>` | `customers_update_external` |
| Delete (and anonymize) | `polar customers delete_external <external_id> --anonymize` | `customers_delete_external` |
| Read the customer state | `polar customers get_state_external <external_id>` | `customers_get_state_external` |
| List saved payment methods | `polar customers list_payment_methods_external <external_id>` | `customers_list_payment_methods_external` |
| Manage team members | `polar customers members list <customer_id>` | `customers_members_list` |
Each command also has a variant that takes Polar’s customer ID: `get`, `update`, `delete`, `get_state`, `list_payment_methods`.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Customers](/docs/concepts/customers) | External IDs, customer state, individuals and teams |
| [Customer state](/docs/integrate/customer-state) | Check what a customer can access |
| [Customer analytics](/docs/features/customer-analytics) | Top customers, at-risk customers and cost drivers |
| [Customers API](/docs/api-reference/current/customers/list-customers) | API reference |
