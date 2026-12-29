---
title: Create and manage products - Polar
source_url: https://polar.sh/docs/features/products
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:49.152243Z'
content_hash: 1e3423e901761598d181b45003f03c3c738ced109ac28ae4906c11023510dc6f
breadcrumbs: []
parent: null
order: 69
license: null
---

Catalog

# Create and manage products <a id="page-title"></a>

Create a product, set its prices, currencies, trial and visibility, and update, archive or delete it.
A **product** is anything you sell on Polar: a subscription plan or a one-time purchase. Its prices decide what the customer pays and its [benefits](/docs/concepts/benefits) decide what they get. Read [Products & prices](/docs/concepts/products) for price types and how they combine. This page covers creating and managing products.
The code examples use API version `2026-10` and the sandbox. See [Sandbox](/docs/integrate/sandbox) to get an access token.
## Create a product <a id="create-a-product"></a>
A product needs a name, at least one price, and a billing cycle if it’s recurring. Amounts are in cents.

<!-- tab: CLI -->

```bash
polar products create --name "Pro" --recurring-interval month \
  --prices '[{ "amount_type": "fixed", "price_amount": 2000 }]'
```
<!-- tab: Prompt -->

```text
Create a monthly product called Pro for $20 in my Polar sandbox organization.
```
TypeScript
Python
cURL

```javascript
const product = await polar.products.create({
  name: "Pro",
  recurring_interval: "month",
  prices: [{ amount_type: "fixed", price_amount: 2000 }],
});
```

```python
product = polar.products.create(
    name="Pro",
    recurring_interval="month",
    prices=[{"amount_type": "fixed", "price_amount": 2000}],
)
```

```bash
export PRODUCT_ID=$(curl -s -X POST https://sandbox-api.polar.sh/v1/products/ \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Pro",
    "recurring_interval": "month",
    "prices": [{ "amount_type": "fixed", "price_amount": 2000 }]
  }' | jq -r .id)
```
Leave out `recurring_interval` to create a one-time product.

## Billing cycle <a id="billing-cycle"></a>
A product is a **One-time purchase** or a **Recurring subscription**. A recurring product bills **Every** *n* days, weeks, months or years, where *n* is 1 to 999. In the API, that’s `recurring_interval` and `recurring_interval_count`.
The billing cycle is fixed once the product is created. To change it, create a new product.

## Pricing <a id="pricing"></a>
Under **Pricing**, add one or more prices. See [Pricing models](/docs/features/pricing-models) for how they combine into one-time purchases, subscriptions, credits and usage. The dashboard offers these price types:

| Dashboard | API `amount_type` | See |
|---|---|---|
| **Fixed price** | `fixed` | [Fixed pricing](/docs/features/fixed-pricing) |
| **Pay what you want** | `custom` | `minimum_amount`, `maximum_amount`, `preset_amount` |
| **Free** | `fixed` with `price_amount: 0` | [Free products](/docs/features/fixed-pricing#free-products) |
| **Seats** | `seat_based` | [Seat-based pricing](/docs/features/seat-based-pricing) |
| **Units** | `unit_based` | [Unit-based pricing](/docs/features/unit-based-pricing) |
| **Metered price** | `metered_unit` or `metered_tiers` | [Usage-based pricing](/docs/features/usage-based-billing/billing). Recurring products only |
Not every combination is allowed. A fixed price combines with a seat-based or a unit-based price, pay what you want and free stand alone, and metered prices stack on top. See [Combining prices](/docs/concepts/products#combining-prices).
Whether an amount includes tax depends on your [tax behavior](/docs/features/tax-inclusive-pricing).

### Variants <a id="variants"></a>
In Polar, each variant is its own product. A monthly and a yearly plan, or a Basic and a Pro tier, are separate products, each with its own prices and benefits. There’s no parent product holding several pricing options.
To let customers pick a variant, add all of them to one [Checkout Link](/docs/features/checkout/links) or [Checkout Session](/docs/features/checkout/session). The checkout shows each product, and the customer can switch between them before paying. After purchase, they can move to another variant by [changing their subscription](/docs/features/subscriptions/manage).

## Multiple payment currencies <a id="multiple-payment-currencies"></a>
A product can have prices in several currencies so customers pay in their local one. Your organization’s **Default payment currency** (**Settings → Payments**) is the fallback, and every product needs a price in it. To price a product only in another currency, change the default first.
Every currency on a product must have the same set of price types. If the monthly plan has a fixed and a metered price in USD, it needs both in EUR too. The supported currencies are listed under `price_currency` in the [Create Product](/docs/api-reference/current/products/create-product) reference.
Polar picks the currency from the customer’s location at checkout. If that currency isn’t on the product, it falls back to the default.

> [!NOTE]
> **Creating Checkout Sessions from a server?** Polar reads the location from the IP address of the request that creates the session. From your backend or a worker, that’s your server’s IP, and the customer may see the wrong currency. Pass the customer’s IP as `customer_ip_address`. See [Checkout Sessions](/docs/features/checkout/session).

## Visibility <a id="visibility"></a>
`visibility` controls where a product can be bought. Set it under **Customer Portal → Visibility** on the product.

| Value | Dashboard | Effect |
|---|---|---|
| `public` | **Public** | Shown in the [Customer Portal](/docs/features/customer-portal/introduction) and available at checkout. The default |
| `private` | **Private** | Only purchasable through a direct Checkout Link or Checkout Session |
| `draft` |   | Can’t be checked out |
Visibility also limits which products a customer can switch to in a plan change.

## Trial period <a id="trial-period"></a>
A recurring product can start with a free trial. Under **Free Trial Configuration**, click **Configure Trial**, set the **Trial duration** and choose whether to **Require credit card up front**. In the API, set `trial_interval` and `trial_interval_count`.

> [!NOTE]
> Trials without a card (`trial_payment_setup_required: false`) are available from API version 2027-01. See [Create Product](/docs/api-reference/next/products/create-product).
See [Trials](/docs/features/subscriptions/trials) for how trials start, convert and end.

## Benefits <a id="benefits"></a>
Benefits are what customers get: license keys, file downloads, Discord roles, GitHub access, feature flags, credits or a custom benefit. Polar grants them on purchase and revokes them when access ends.
In the dashboard, select benefits under **Automated Benefits** on the product form, or click **Create Benefit** there to make a new one. From the CLI, run `polar products update_benefits <id> --benefits '["<benefit_id>"]'`. Over the API, it’s `POST /v1/products/{id}/benefits`. See [Manage benefits](/docs/features/benefits/introduction#attach-a-benefit-to-a-product).

## Checkout page <a id="checkout-page"></a>
These fields shape how the product appears at checkout:

- **Description**: shown on the checkout page. Markdown is supported.
- **Product images**: JPEG, PNG, GIF, WebP or SVG, up to 10 MB each.
- **Checkout Fields**: [custom fields](/docs/features/custom-fields) you define once for the organization and attach per product, each optional or required. Collected values land on the order or subscription.

## Metadata <a id="metadata"></a>
Attach key-value `metadata` to a product to store your own IDs or categories. Customers don’t see it. It’s returned on the product in the API and in webhooks.

## Update a product <a id="update-a-product"></a>
Everything except the billing cycle can change after creation, including the price types.
In the dashboard, open **Catalog**, select the product, click **Edit Product**, make your changes and click **Update Product**. From the CLI, run `polar products update <product_id>`. With your agent, ask for the change; it uses the `products_update` operation.

- **Prices.** Send a new `prices` list to replace them. To keep an existing price, include it as `{ "id": "<price_id>" }`. Replaced prices are archived. Existing subscribers stay on the price they signed up at, so a change only affects new purchases. To move a subscriber, [update their subscription](/docs/features/subscriptions/manage).
- **Meter cycle.** A `meter_interval` can’t be changed once set. See [Meter cycle](/docs/features/usage-based-billing/billing#meter-cycle).
- **Benefits.** Adding a benefit grants it to existing customers. Removing one revokes it.
To start from a copy, use **Duplicate Product** in the product menu. Duplicating is dashboard only.

## Archive a product <a id="archive-a-product"></a>
Archive a product to stop selling it. It disappears from new checkouts and its Checkout Links are archived too. Existing customers keep their benefits and subscriptions keep renewing. Unarchive it to sell it again.

<!-- tab: CLI -->

```bash
polar products update <product_id> --is-archived true
```
<!-- tab: Prompt -->

```text
Archive the Pro product in my Polar sandbox organization.
```

## Delete a product <a id="delete-a-product"></a>
A product with no orders, subscriptions, trials or discounts can be deleted for good. Otherwise, archive it.
In the dashboard, archive the product first. Then open its **…** menu and click **Delete Permanently**. The option only shows when the product can be deleted. From the CLI, run `polar products delete <product_id>`.

## From the CLI or your agent <a id="from-the-cli-or-your-agent"></a>

| Task | CLI | MCP operation |
|---|---|---|
| List products | `polar products list` | `products_list` |
| Create a product | `polar products create` | `products_create` |
| Get a product | `polar products get <id>` | `products_get` |
| Update, archive or change visibility | `polar products update <id>` | `products_update` |
| Attach benefits | `polar products update_benefits <id>` | `products_update_benefits` |
| Delete a product | `polar products delete <id>` | `products_delete` |
The MCP server calls API version 2027-01. See [MCP operations](/docs/agents/mcp-operations).

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Products & prices](/docs/concepts/products) | Price types and how they combine |
| [Usage-based pricing](/docs/features/usage-based-billing/billing) | Metered prices, tiers, caps and meter cycles |
| [Discounts](/docs/features/discounts) | Percentage and fixed-amount discounts |
| [Products API](/docs/api-reference/current/products/list-products) | Create, update and archive products programmatically |
