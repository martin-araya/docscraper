---
title: Feature Flag benefit - Polar
source_url: https://polar.sh/docs/features/benefits/feature-flags
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:15.408849Z'
content_hash: cd9337206b8a3d9f382efb446b0c9f112a5e3b7dba52a84a64ee2b205172ea4f
breadcrumbs: []
parent: null
order: 78
license: null
---

Benefits

# Feature Flag benefit <a id="page-title"></a>

Gate features in your application on what a customer bought, and read the flag and its metadata from the customer state.
A **Feature Flag benefit** is an entitlement your application checks. Polar grants it when a customer buys a product that includes it and revokes it when access ends. Your code decides what the flag unlocks.
Use it to gate premium features, give beta access, or set plan limits through metadata, without checking product IDs in your code.
## What the customer gets <a id="what-the-customer-gets"></a>
Access to whatever your application unlocks for the flag. Polar delivers nothing on its own, and the flag is hidden from the customer by default.

## Create it <a id="create-it"></a>
A feature flag has no properties. Configure it through `metadata`, which your application reads back with the grant.

<!-- tab: CLI -->

```bash
polar benefits create --data '{
  "type": "feature_flag",
  "description": "Pro features",
  "properties": {},
  "metadata": { "tier": "pro", "max_projects": 10 }
}'
```
<!-- tab: Prompt -->

```text
Create a Feature Flag benefit called "Pro features" with metadata tier=pro and max_projects=10 in my Polar sandbox organization.
```
Then attach it to a product. See [Manage benefits](/docs/features/benefits/introduction#attach-a-benefit-to-a-product).

## Options <a id="options"></a>

| Dashboard | API property | Default |
|---|---|---|
| **Metadata** | `metadata` | None |
| **Visibility** | `visibility` | **Hidden** (`private`) |
`properties` is always an empty object.

## Check access in your application <a id="check-access-in-your-application"></a>
Read the customer’s `granted_benefits` from the [customer state](/docs/integrate/customer-state) by your own user ID. Match on the benefit’s `id`, or read `benefit_metadata` for its configuration. These examples use API version `2026-10`.
TypeScript
Python
cURL

```javascript
const state = await polar.customers.getStateExternal("user_123");

const pro = state.granted_benefits.find(
  (grant) => grant.benefit_id === process.env.PRO_FEATURES_BENEFIT_ID,
);
const hasPro = pro !== undefined;
const maxProjects = Number(pro?.benefit_metadata.max_projects ?? 1);
```

```python
import os

state = polar.customers.get_state_external("user_123")

pro = next(
    (g for g in state.granted_benefits if g.benefit_id == os.environ["PRO_FEATURES_BENEFIT_ID"]),
    None,
)
has_pro = pro is not None
max_projects = int(pro.benefit_metadata.get("max_projects", 1)) if pro else 1
```

```bash
curl -s https://sandbox-api.polar.sh/v1/customers/external/user_123/state \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  | jq '.granted_benefits[] | select(.benefit_id == "'"$BENEFIT_ID"'")'
```
From your terminal: `polar customers get_state_external user_123`, or ask your agent “Does user\_123 have the Pro features benefit in my Polar sandbox organization?” (the `customers_get_state_external` operation).
Don’t call the API on every request. Cache the result and refresh it when the `customer.state_changed` webhook arrives. Its payload is the same customer state. See [Sync customer state](/docs/quickstart/webhooks).

## Customer experience <a id="customer-experience"></a>
Nothing changes for the customer in Polar. Hidden by default, the flag doesn’t appear at checkout, in emails or in the [Customer Portal](/docs/features/customer-portal/introduction). They see the feature in your application.

## Revocation <a id="revocation"></a>

- **Subscriptions:** granted while the subscription is `active` or `trialing`, including after the customer cancels, until the period ends. Revoked when the subscription ends.
- **One-time purchases:** granted for good, unless you revoke it when refunding the order.
On revocation, the grant disappears from `granted_benefits` and Polar sends `customer.state_changed`.

## Visibility <a id="visibility"></a>
Configurable, and hidden (`private`) by default. Set it to **Visible** if you want the flag’s description listed on the product and in the Customer Portal. Hidden flags are still in the customer state.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Customer state](/docs/integrate/customer-state) | Everything a customer has access to, in one object |
| [Sync customer state](/docs/quickstart/webhooks) | Handle `customer.state_changed` and gate features |
| [Manage benefits](/docs/features/benefits/introduction) | Attach, update, delete and grant benefits |
| [Get Customer State by External ID API](/docs/api-reference/current/customers/get-customer-state-by-external-id) | Response schema for `granted_benefits` |
