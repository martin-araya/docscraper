---
title: Manage benefits - Polar
source_url: https://polar.sh/docs/features/benefits/introduction
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:05.023907Z'
content_hash: f51a99f1b32168536d8e0a7e98ca1119fa3cb3804d860ed5248514bb04f8e175
breadcrumbs: []
parent: null
order: 77
license: null
---

Benefits

# Manage benefits <a id="page-title"></a>

Create benefits, attach them to products, control their visibility, grant or revoke them manually, and react to grant webhooks.
A **benefit** is what a customer receives from you: credits on a meter, a feature flag, a shared Slack channel, a license key. You create a benefit once and attach it to any number of products. Polar grants it on purchase and revokes it when access ends. You can also [grant a benefit to a customer directly](#grant-or-revoke-a-benefit-manually), without a purchase. See [Benefits](/docs/concepts/benefits) for grants and their lifecycle.
This page covers the tasks every benefit type shares. Code examples use API version `2026-10`.
## Benefit types <a id="benefit-types"></a>

| Type | API `type` | What the customer gets |
|---|---|---|
| [Meter Credits](/docs/features/usage-based-billing/credits) | `meter_credit` | Units credited to a meter balance |
| [Feature Flag](/docs/features/benefits/feature-flags) | `feature_flag` | A flag, with metadata, that your application checks |
| [Shared Slack Channel](/docs/features/benefits/slack-shared-channel) | `slack_shared_channel` | A Slack Connect channel with your team |
| [Custom](/docs/features/benefits/custom) | `custom` | A private note, for anything else you deliver |
| [License Keys](/docs/features/benefits/license-keys) | `license_keys` | A unique key, with optional expiry, activations and usage limit |
| [File Downloads](/docs/features/benefits/file-downloads) | `downloadables` | Files to download |
| [GitHub Repository Access](/docs/features/benefits/github-access) | `github_repository` | An invitation to a private repository |
| [Discord Invite](/docs/features/benefits/discord-access) | `discord` | An invitation to a Discord server, with a role |

## Create a benefit <a id="create-a-benefit"></a>
Every benefit has a `type`, a `description` of 3 to 42 characters, and `properties` that depend on the type. The description is what customers see on the product, at checkout and in the [Customer Portal](/docs/features/customer-portal/introduction).

<!-- tab: CLI -->

```bash
polar benefits create --data '{
  "type": "feature_flag",
  "description": "Beta access",
  "properties": {}
}'
```
<!-- tab: Prompt -->

```text
Create a Feature Flag benefit called "Beta access" in my Polar sandbox organization.
```
TypeScript
Python
cURL

```javascript
const benefit = await polar.benefits.create({
  type: "feature_flag",
  description: "Beta access",
  properties: {},
  metadata: { tier: "pro" },
});
```

```python
benefit = polar.benefits.create(
    type="feature_flag",
    description="Beta access",
    properties={},
    metadata={"tier": "pro"},
)
```

```bash
export BENEFIT_ID=$(curl -s -X POST https://sandbox-api.polar.sh/v1/benefits/ \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{
    "type": "feature_flag",
    "description": "Beta access",
    "properties": {},
    "metadata": { "tier": "pro" }
  }' | jq -r .id)
```
Each type page lists its `properties`. Discord, GitHub and Slack benefits need a connection made in the dashboard first.

## Attach a benefit to a product <a id="attach-a-benefit-to-a-product"></a>
A product grants every benefit attached to it. Setting a product’s benefits replaces the whole list, so send every benefit the product should keep.

<!-- tab: CLI -->

```bash
polar products update_benefits <product_id> --data '{ "benefits": ["<benefit_id>"] }'
```
<!-- tab: Prompt -->

```text
Attach the "Beta access" benefit to my Pro product in my Polar sandbox organization.
```
TypeScript
Python
cURL

```javascript
await polar.products.updateBenefits(product.id, {
  benefits: [benefit.id],
});
```

```python
polar.products.update_benefits(product.id, benefits=[benefit.id])
```

```bash
curl -X POST https://sandbox-api.polar.sh/v1/products/$PRODUCT_ID/benefits \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{ "benefits": ["'"$BENEFIT_ID"'"] }'
```
Existing customers of the product get the new benefit too. Removing a benefit from a product revokes it from the product’s customers.

## Visibility <a id="visibility"></a>
`visibility` decides whether customers see a benefit after purchase: in order confirmations, emails, the Customer Portal and the product’s public benefit list.

| Dashboard | API value | Effect |
|---|---|---|
| **Visible** | `public` | Shown to customers |
| **Hidden** | `private` | Granted, but never shown to customers |
Hidden benefits still appear in the customer’s `granted_benefits` in the [customer state](/docs/integrate/customer-state), so your application can read them.
You can only change visibility on **Custom**, **License Keys**, **Meter Credits** and **Feature Flag** benefits. Feature flags default to hidden, the others to visible. Discord, GitHub, file download and Slack benefits are always visible, because the customer has to act in the portal to receive them.

## Metadata <a id="metadata"></a>
`metadata` is a key-value object on the benefit. It’s returned as `benefit_metadata` on each entry of the customer state’s `granted_benefits`, so your application can read configuration such as a plan tier or a limit without hardcoding benefit IDs. Feature flags rely on it. See [Feature flags](/docs/features/benefits/feature-flags).

## Update or delete a benefit <a id="update-or-delete-a-benefit"></a>
Updating a benefit’s properties updates existing grants: changing a Discord role, for example, moves every customer to the new role.
Deleting a benefit revokes it from every customer who holds it. Detach it from products instead if existing customers should keep it.

> [!NOTE]
> Deleting a benefit can’t be undone, and customers lose access right away.
In the dashboard:

- Open **Catalog → Benefits** and select the benefit
- Click **Edit Benefit** to change it
- Open the **…** menu and click **Delete Benefit** to delete it
The benefit’s page also lists its **Benefit Grants**: who holds it and each grant’s status.

| Task | CLI | MCP operation |
|---|---|---|
| Update a benefit | `polar benefits update <id>` | `benefits_update` |
| Delete a benefit | `polar benefits delete <id>` | `benefits_delete` |
| List who holds a benefit | `polar benefits grants <id>` | `benefits_grants` |
| List grants across benefits | `polar benefit_grants list` | `benefit_grants_list` |

## Grant or revoke a benefit manually <a id="grant-or-revoke-a-benefit-manually"></a>

> [!NOTE]
> Available from API version 2027-01.
Benefits aren’t tied to orders. You can grant a benefit to any customer without a purchase: to unlock a feature for a trial, compensate a customer, or deliver a deal agreed outside checkout. A manual grant lasts until you revoke it. You can also revoke any grant, including one from a purchase, and undo a manual revocation. Meter Credits benefits can’t be granted this way. Credit the meter directly instead, see [Credits](/docs/features/usage-based-billing/credits).

<!-- tab: CLI -->

```bash
polar benefit_grants list --external-customer-id user_123
```
<!-- tab: Prompt -->

```text
Grant the "Beta access" benefit to the customer with external ID user_123 in my Polar sandbox organization.
```
Through the API, use [`POST /v1/benefit-grants/`](/docs/api-reference/next/benefit-grants/create-benefit-grant) to grant, [`DELETE /v1/benefit-grants/{id}`](/docs/api-reference/next/benefit-grants/revoke-benefit-grant) to revoke and [`PATCH /v1/benefit-grants/{id}`](/docs/api-reference/next/benefit-grants/update-benefit-grant) to undo a revocation.
Granting and revoking are asynchronous. The returned grant may not be granted yet. A manually revoked grant stays revoked through renewals until you undo the revocation.

## Grant errors <a id="grant-errors"></a>
When Polar can’t deliver a benefit, for example because the GitHub App lost access to the repository, the grant’s `error` field holds the reason. Find failed grants under **Benefit Grants** on the benefit’s page in **Catalog → Benefits**, or list them with `polar benefits grants <id>`.

## Webhooks <a id="webhooks"></a>

| Event | When |
|---|---|
| `benefit.created` | A benefit was created |
| `benefit.updated` | A benefit was updated |
| `benefit_grant.created` | A customer was granted a benefit |
| `benefit_grant.updated` | A grant changed, for example a license key was updated |
| `benefit_grant.cycled` | A subscription renewed and the grant was renewed with it |
| `benefit_grant.revoked` | A grant was revoked |
Each grant change also fires `customer.state_changed`, which is usually all you need. See [Webhook events](/docs/integrate/webhooks/events).

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Benefits](/docs/concepts/benefits) | Grants, revocation and how benefits relate to orders and subscriptions |
| [Customer state](/docs/integrate/customer-state) | Read a customer’s granted benefits in one call |
| [Create Benefit API](/docs/api-reference/current/benefits/create-benefit) | Request and response schema for every benefit type |
| [Update Product Benefits API](/docs/api-reference/current/products/update-product-benefits) | Attach benefits to a product |
| [`polar benefits`](/docs/integrate/cli/reference/benefits) | CLI reference |
