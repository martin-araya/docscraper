---
title: Fixed pricing - Polar
source_url: https://polar.sh/docs/features/fixed-pricing
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:27.869345Z'
content_hash: f870f0cc318d2bf8114833c4d5c99b87424f3d2b44e0a4ea0babe90dbc4aa192
breadcrumbs: []
parent: null
order: 73
license: null
---

Pricing models

# Fixed pricing <a id="page-title"></a>

Sell a one-time purchase or a flat recurring plan at a set amount, offer free products, and change prices without affecting existing subscribers.
A **fixed price** charges the same amount every time: once for a one-time purchase, or on every cycle for a subscription. It’s the simplest price type on Polar and the base of most plans: a $49 license, a $20/month SaaS plan, a free tier.
In the API, it’s a price with `amount_type: "fixed"` and a `price_amount` in cents. See [Products & prices](/docs/concepts/products) for the other price types and how they combine.
The code examples use API version `2026-10` and the sandbox. See [Sandbox](/docs/integrate/sandbox) to get an access token.
## Sell a one-time purchase <a id="sell-a-one-time-purchase"></a>
A one-time product is charged once and grants its [benefits](/docs/concepts/benefits) for good. Use it for licenses, downloads, lifetime deals and credit packs.

<!-- tab: CLI -->

```bash
polar products create --name "Lifetime license" \
  --prices '[{ "amount_type": "fixed", "price_amount": 4900 }]'
```
<!-- tab: Prompt -->

```text
Create a one-time product called Lifetime license for $49 in my Polar sandbox organization.
```
TypeScript
Python
cURL

```javascript
const product = await polar.products.create({
  name: "Lifetime license",
  prices: [{ amount_type: "fixed", price_amount: 4900 }],
});
```

```python
product = polar.products.create(
    name="Lifetime license",
    prices=[{"amount_type": "fixed", "price_amount": 4900}],
)
```

```bash
export PRODUCT_ID=$(curl -s -X POST https://sandbox-api.polar.sh/v1/products/ \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Lifetime license",
    "prices": [{ "amount_type": "fixed", "price_amount": 4900 }]
  }' | jq -r .id)
```
Each purchase creates a paid [order](/docs/concepts/orders-and-subscriptions).

## Sell a subscription <a id="sell-a-subscription"></a>
Add a billing cycle and the same fixed price renews on every cycle. Buying the product creates a [subscription](/docs/concepts/orders-and-subscriptions), with one order per cycle.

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
`recurring_interval` is `day`, `week`, `month` or `year`. Set `recurring_interval_count` (1 to 999) to bill every *n* intervals, such as every 3 months. The billing cycle can’t change after creation.
A recurring product can start with a free trial. See [Trials](/docs/features/subscriptions/trials).

### Monthly and yearly plans <a id="monthly-and-yearly-plans"></a>
A product has one billing cycle, so each billing option is its own product. To sell monthly and yearly, create Pro Monthly at $20 and Pro Yearly at $200, then add both to one [Checkout Link](/docs/features/checkout/links) or [Checkout Session](/docs/features/checkout/session). The customer picks one at checkout and can switch later. See [Variants](/docs/features/products#variants) and [Manage subscriptions](/docs/features/subscriptions/manage).

## Free products <a id="free-products"></a>
A free product is a fixed price of 0. The dashboard lists it as **Free**. In the API, it’s `amount_type: "fixed"` with `price_amount: 0`.
Use it for a free tier, a lead magnet or a free download. The customer still goes through checkout, becomes a [customer](/docs/concepts/customers) and receives the product’s benefits. Checkout doesn’t ask for payment details when nothing is due now or later.
A free price stands alone. It can’t be combined with seat-based or unit-based prices.

## Amounts and currencies <a id="amounts-and-currencies"></a>
`price_amount` is in the currency’s smallest unit, so `2000` is $20.00. Each currency has a minimum, such as $0.50 in USD and €0.50 in EUR, and a maximum of 999,999.99 in most currencies. 0 is always allowed. The per-currency limits are listed under `price_amount` in the [Create Product](/docs/api-reference/current/products/create-product) reference.
A product can have one fixed price per currency. See [Multiple payment currencies](/docs/features/products#multiple-payment-currencies). Whether the amount includes tax depends on your [tax behavior](/docs/features/tax-inclusive-pricing).

## Combine with other prices <a id="combine-with-other-prices"></a>
A fixed price works as a base fee next to other price types:

| Add | The customer pays | See |
|---|---|---|
| A seat-based price | The fixed fee plus a charge per seat | [Seat-based pricing](/docs/features/seat-based-pricing) |
| A unit-based price | The fixed fee plus a charge per unit | [Unit-based pricing](/docs/features/unit-based-pricing) |
| One or more metered prices | The fixed fee plus usage, billed after the period. Recurring products only | [Usage-based pricing](/docs/features/usage-based-billing/billing) |
In the dashboard, click **Add base price** next to a seat-based or unit-based price, or **Add metered price** next to a fixed price. To include usage in a plan instead of billing it, attach a [Meter Credits benefit](/docs/features/usage-based-billing/credits). See [Pricing models](/docs/features/pricing-models) for common setups.

## Change the price <a id="change-the-price"></a>
Change the amount under **Pricing** on the product, or send a new `prices` list with `PATCH /v1/products/{id}`. Polar archives the old price and creates a new one.

- **New purchases** pay the new amount.
- **Existing subscribers** keep the price they signed up at. To move them, [update their subscription](/docs/features/subscriptions/manage).
- **Past one-time orders** don’t change.

## From the CLI or your agent <a id="from-the-cli-or-your-agent"></a>

| Task | CLI | MCP operation |
|---|---|---|
| Create a product | `polar products create` | `products_create` |
| Change prices | `polar products update <id> --prices '[…]'` | `products_update` |
| List products | `polar products list` | `products_list` |
See [`polar products`](/docs/integrate/cli/reference/products) and [MCP operations](/docs/agents/mcp-operations).

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Pricing models](/docs/features/pricing-models) | Every pricing model and how to combine them |
| [Products](/docs/features/products) | Create, configure and archive products |
| [Trials](/docs/features/subscriptions/trials) | Start subscriptions with a free trial |
| [Discounts](/docs/features/discounts) | Percentage and fixed-amount discounts |
| [Create Product API](/docs/api-reference/current/products/create-product) | Price fields and per-currency limits |
