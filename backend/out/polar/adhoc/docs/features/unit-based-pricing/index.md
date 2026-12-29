---
title: Unit-based pricing - Polar
source_url: https://polar.sh/docs/features/unit-based-pricing
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:10.957405Z'
content_hash: 9c1dd96b8e0e17f226b575a3f371ec0776a9555c0df0474ecd4e85f916c8e832
breadcrumbs: []
parent: null
order: 75
license: null
---

Pricing models

# Unit-based pricing <a id="page-title"></a>

Sell a quantity the buyer picks at checkout, such as devices or gigabytes, paid up front with optional tiers.
**Unit-based pricing** lets a customer buy a quantity of something and pay for it up front: devices, licenses, gigabytes, servers. You name the unit and set the rate. The buyer picks how many at checkout.
Use it for per-device licensing, prepaid capacity, or any quantity that isn’t a person and isn’t measured after the fact. For people, use [seat-based pricing](/docs/features/seat-based-pricing). For usage you record, use [metered pricing](/docs/features/usage-based-billing/billing). See [Choosing a quantity-based model](/docs/concepts/products#choosing-a-quantity-based-model).
The code examples use API version `2026-10` and the sandbox.
## How it works <a id="how-it-works"></a>
The buyer chooses a quantity at checkout and pays for it immediately. The price comes from your tiers and the quantity.
On a subscription, the quantity carries across billing periods and can be changed later. Polar prorates the difference. On a one-time purchase, the quantity is fixed at the moment of sale.

## Create a unit-based product <a id="create-a-unit-based-product"></a>
1

Create a product
Open **Catalog** and click **New Product**. Set the name, description and images as usual.
2
Choose the price type
Under **Pricing**, pick **One-time purchase** or **Recurring subscription** (with its **Every** interval), then choose **Units** as the price type.
3
Name the unit
Under **Label**, set the singular and plural nouns, such as `device` and `devices`. They appear at checkout, in the Customer Portal and on invoices. Left empty, Polar uses “unit” and “units”.
4
Choose a tiering model
Under **Tiering model**, pick how the quantity is priced:
| Model | Description |
|---|---|
| **Fixed price per unit** | Every unit costs the same rate |
| **Volume** | The total quantity sets the rate, and that rate applies to every unit |
| **Graduated** | Each tier’s range is priced at its own rate, and the total is the sum |
A tier has an upper bound and a rate. The bound is inclusive, and each tier starts where the previous one ended. Leave the last bound empty for an open-ended top range.
With tiers of up to 10 units at $10 and beyond at $8, 14 units cost:

- Volume: 14 × $8 = $112. Every unit gets the lower rate.
- Graduated: 10 × $10 + 4 × $8 = $132. Each range keeps its own rate.
5

Set a minimum and maximum
The fields use your unit noun, like **Minimum devices** and **Maximum devices**. The minimum is the smallest quantity a customer can buy and defaults to 1. The maximum caps the quantity. Leave it empty for no limit.
6
Add benefits
Attach the benefits the customer receives on purchase.
In the API, a unit-based price has `amount_type: "unit_based"`, `tiers` with a `type` of `volume` or `graduated`, and an optional `minimum_units`. Rates are whole cents. `unit_label` holds the nouns per locale:
TypeScript
Python
cURL
```javascript
const product = await polar.products.create({
  name: "Device license",
  recurring_interval: "month",
  prices: [
    {
      amount_type: "unit_based",
      unit_label: { en: { "=1": "device", other: "devices" } },
      tiers: {
        type: "volume",
        tiers: [
          { bound: 10, unit_amount: 1000 },
          { bound: null, unit_amount: 800 },
        ],
      },
    },
  ],
});
```

```python
product = polar.products.create(
    name="Device license",
    recurring_interval="month",
    prices=[
        {
            "amount_type": "unit_based",
            "unit_label": {"en": {"=1": "device", "other": "devices"}},
            "tiers": {
                "type": "volume",
                "tiers": [
                    {"bound": 10, "unit_amount": 1000},
                    {"bound": None, "unit_amount": 800},
                ],
            },
        }
    ],
)
```

```bash
curl -X POST https://sandbox-api.polar.sh/v1/products/ \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Device license",
    "recurring_interval": "month",
    "prices": [{
      "amount_type": "unit_based",
      "unit_label": { "en": { "=1": "device", "other": "devices" } },
      "tiers": {
        "type": "volume",
        "tiers": [
          { "bound": 10, "unit_amount": 1000 },
          { "bound": null, "unit_amount": 800 }
        ]
      }
    }]
  }'
```
The CLI takes the same `prices` JSON: `polar products create --name "Device license" --recurring-interval month --prices '[…]'`.

### Combining with other prices <a id="combining-with-other-prices"></a>
Add a fixed price next to the unit-based one for a base fee plus a per-unit rate. Metered prices can sit on top of both, so a subscription can charge a flat monthly amount, a rate per device and usage on a meter. See [Combining prices](/docs/concepts/products#combining-prices).

## Benefits <a id="benefits"></a>
The customer receives each benefit once, whatever the quantity. Buying 40 devices grants one license key, not 40. For one grant per person, use [seat-based pricing](/docs/features/seat-based-pricing).

## Change the quantity <a id="change-the-quantity"></a>
On a subscription, update `units`. The dashboard’s **Update Subscription** dialog has no units option, so use the API, CLI or your agent:

<!-- tab: CLI -->

```bash
polar subscriptions update <subscription_id> --units 40
```
<!-- tab: Prompt -->

```text
Change the quantity on subscription <subscription_id> to 40 units in my Polar sandbox.
```
TypeScript
Python
cURL

```javascript
await polar.subscriptions.update(subscriptionId, { units: 40 });
```

```python
polar.subscriptions.update(subscription_id, units=40)
```

```bash
curl -X PATCH "https://sandbox-api.polar.sh/v1/subscriptions/$SUBSCRIPTION_ID" \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{ "units": 40 }'
```
Customers can change it themselves in the Customer Portal once you turn on **Settings → Customer Portal → Enable subscription unit changes**. It’s off by default.
To sell a quantity at checkout, pass `units` (or `min_units` and `max_units`) when you [create a Checkout Session](/docs/features/checkout/session). To charge a saved card for a quantity of a one-time unit-based product, create a draft order with `units`. See [Off-session charges](/docs/features/off-session-charges).

### Proration <a id="proration"></a>
When the quantity changes mid-period, Polar applies your [proration behavior](/docs/features/subscriptions/proration):

- **More units** charges for the added units over the rest of the period.
- **Fewer units** credits the removed units for the unused part of the period.
The full amount applies from the next billing period.

## Limitations <a id="limitations"></a>

- The quantity is a whole number. For fractional quantities, use [metered pricing](/docs/features/usage-based-billing/billing).
- Tier rates are whole cents.
- A product has at most one unit-based price per currency.
- Unit-based can’t be combined with seat-based or pay-what-you-want prices.
- A one-time purchase can’t change quantity after the sale. The customer buys again.

## From the CLI or your agent <a id="from-the-cli-or-your-agent"></a>

| Task | CLI | MCP operation |
|---|---|---|
| Create a unit-based product | `polar products create --prices '[…]'` | `products_create` |
| Change a subscription’s quantity | `polar subscriptions update <id> --units <n>` | `subscriptions_update` |

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Products & prices](/docs/concepts/products) | Price types and how they combine |
| [Seat-based pricing](/docs/features/seat-based-pricing) | Per-person pricing with seat assignment |
| [Proration](/docs/features/subscriptions/proration) | How mid-period changes are charged |
| [Update Subscription API](/docs/api-reference/current/subscriptions/update-subscription) | Change units on a subscription |
