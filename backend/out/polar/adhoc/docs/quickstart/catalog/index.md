---
title: Set up your catalog - Polar
source_url: https://polar.sh/docs/quickstart/catalog
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:26.518993Z'
content_hash: b96aa0efb01f3460e4a44b4c749257e775fbb6e4511e6602465a846371bfe518
breadcrumbs: []
parent: null
order: 4
license: null
---

Quickstart

# Set up your catalog <a id="page-title"></a>

Create a plan with a base fee, metered usage and included credits.
> [!NOTE]
> **Why now?** With usage flowing, you can price against real numbers. A product holds both what customers pay (prices) and what they get (benefits). See [Products & prices](/docs/concepts/products).
In this step you’ll create a **Pro** plan: $20 a month, including 100,000 tokens, with usage beyond that billed per token.

## Create the credits benefit <a id="create-the-credits-benefit"></a>
A [Meter Credits benefit](/docs/features/usage-based-billing/credits) adds units to a customer’s meter balance at the start of every billing cycle. Usage draws the balance down before anything is billed.

<!-- tab: CLI -->

```bash
export POLAR_BENEFIT_ID=$(polar benefits create --type meter_credit \
  --description "100,000 AI tokens per month" \
  --properties '{"meter_id": "'"$POLAR_METER_ID"'", "units": 100000, "rollover": false}' | jq -r .id)
```
<!-- tab: Prompt -->

```text
In my Polar sandbox, create a Meter Credits benefit that grants 100,000 units of the AI tokens meter per month, without rollover.
```
<!-- tab: Pricing as Code Beta -->

```text
benefits: ({ credits }) => ({
  ai_tokens_monthly: credits('100,000 AI tokens per month')
    .meter('ai_tokens')
    .units(100_000),
}),
```

## Create the product <a id="create-the-product"></a>
Create a monthly product with two prices: a fixed base fee and a metered price on the **AI tokens** meter, then attach the credits benefit.

<!-- tab: CLI -->

```bash
export POLAR_PRODUCT_ID=$(polar products create --name "Pro" --recurring-interval month \
  --prices '[
    { "amount_type": "fixed", "price_amount": 2000 },
    { "amount_type": "metered_unit", "meter_id": "'"$POLAR_METER_ID"'", "unit_amount": "0.002" }
  ]' | jq -r .id)

polar products update_benefits $POLAR_PRODUCT_ID --data '{ "benefits": ["'"$POLAR_BENEFIT_ID"'"] }'
```
<!-- tab: Prompt -->

```text
In my Polar sandbox, create a monthly product called Pro for $20, with a metered price of $0.00002 per unit on the AI tokens meter, and attach the 100,000 AI tokens credits benefit.
```
<!-- tab: Pricing as Code Beta -->

```javascript
import { defineConfig, perMillion, usd } from '@polar-sh/config'
import { z } from 'zod'

export default defineConfig({
  events: ({ event }) => ({
    ai_usage: event(z.object({ model: z.string(), total_tokens: z.number() })),
  }),
  meters: ({ meter, events }) => ({
    ai_tokens: meter('AI tokens').on(events.ai_usage).sum('total_tokens'),
  }),
  benefits: ({ credits }) => ({
    ai_tokens_monthly: credits('100,000 AI tokens per month')
      .meter('ai_tokens')
      .units(100_000),
  }),
  products: ({ product, fixed, meter }) => ({
    pro: product('Pro')
      .prices(
        fixed().amount(usd(20)),
        meter('ai_tokens').flat().amount(perMillion(usd(20))),
      )
      .recurring('monthly')
      .grants(['ai_tokens_monthly']),
  }),
})
```
<!-- tab: Pricing as Code Beta -->

```bash
polar config draft
polar config publish
```
Customers now pay $20 a month. The first 100,000 tokens each month are covered by credits, and every token after that costs $0.00002.

> [!NOTE]
> To protect customers from surprise bills, set a `cap_amount` on the metered price. To never bill for usage at all, leave out the metered price and sell credits only. See [Usage-based pricing](/docs/features/usage-based-billing/billing).

## Verify it works <a id="verify-it-works"></a>
**Pro** has a $20 monthly price, a metered price on **AI tokens**, and the credits benefit.

<!-- tab: CLI -->

```bash
polar products get $POLAR_PRODUCT_ID
```
<!-- tab: Prompt -->

```text
Show the Pro product in my Polar sandbox with its prices and benefits.
```
Save the product’s ID as `POLAR_PRODUCT_ID` in your application’s environment for [step 3](/docs/quickstart/checkout). In the dashboard, open **Pro**’s menu and click **Copy Product ID**. The CLI example exports it already.

> [!NOTE]
> Using [Pricing as Code](/docs/features/pricing-as-code/overview)? Skip this and refer to the product by its external ID, `pro`. A Polar ID changes when a new [catalog version](/docs/features/pricing-as-code/versioning) changes the product, but the external ID stays the same across versions.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Products](/docs/features/products) | Billing cycles, currencies, trials and archiving |
| [Usage-based pricing](/docs/features/usage-based-billing/billing) | Unit, volume and graduated rates, caps and meter cycles |
| [Credits](/docs/features/usage-based-billing/credits) | Credits-only spending and manual grants |
| [Benefits](/docs/concepts/benefits) | License keys, feature flags, file downloads and more |
| [Pricing as Code](/docs/features/pricing-as-code/overview) | Manage your catalog from a billing config in your repository |

## Next: Integrate checkout & customers <a id="_R_4d5dfehld74t9_"></a>
Link customers to your users and let them buy Pro.
