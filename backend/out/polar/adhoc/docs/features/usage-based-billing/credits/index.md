---
title: Credits - Polar
source_url: https://polar.sh/docs/features/usage-based-billing/credits
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:22.949219Z'
content_hash: 2108a9ca0b03184c89b1e256fb4936fc3222b19ac36bc9b22bf2811a8049f634
breadcrumbs: []
parent: null
order: 62
license: null
---

Usage

# Credits <a id="page-title"></a>

Include prepaid usage in a product with the Meter Credits benefit, grant or reverse credits by hand, and track each customer’s balance.
**Credits** are prepaid units on a meter. Usage draws the balance down before anything is billed, so a customer can buy 1M tokens up front instead of getting a bill at the end of the month. See [Usage](/docs/concepts/usage) for how credits and metered prices fit together.
There are two ways to credit a customer:
- The **Meter Credits** benefit, attached to a product. Credits are granted on purchase, and on every cycle for subscriptions.
- **Manual credits**, granted to one customer from the dashboard or API, for example as a goodwill gesture.

## How the balance works <a id="how-the-balance-works"></a>
A customer’s **balance** on a meter is credited units minus consumed units. Usage draws from it first. What happens when it runs out depends on the product:

- **With a metered price** on the same meter, usage beyond the credits is billed as overage on the next invoice.
- **Without one**, usage is never charged. The balance goes negative and you decide what to do.

> [!NOTE]
> Polar doesn’t block usage when a balance runs out. Events are always accepted. Check the balance in your application and stop serving requests when you need to. See [Track the balance](#track-the-balance).

## The Meter Credits benefit <a id="the-meter-credits-benefit"></a>
Attach a **Meter Credits** benefit to a product to include credits in it.

| Field | API property | Description |
|---|---|---|
| **Meter** | `meter_id` | The meter to credit |
| **Number of credited units** | `units` | A whole number greater than 0 |
| **Rollover unused credits** | `rollover` | Carry unused units into the next period. Off by default. |
| **Prorate credits on plan changes** | `prorate` | Grant and remove units in proportion to the time left in the billing cycle when the customer changes plan. Off by default. API version `2027-01` and later. |

<!-- tab: CLI -->

```bash
polar benefits create --type meter_credit --description "1M tokens per month" \
  --properties '{"meter_id": "<meter-id>", "units": 1000000, "rollover": false}'
```
<!-- tab: Prompt -->

```text
Create a Meter Credits benefit in my Polar sandbox organization that grants 1,000,000 units on the AI tokens meter each period, without rollover, and add it to the Pro product.
```
From your code:
TypeScript
Python
cURL

```javascript
const benefit = await polar.benefits.create({
  type: "meter_credit",
  description: "1M tokens per month",
  properties: {
    meter_id: meter.id,
    units: 1_000_000,
    rollover: false,
  },
});
```

```python
benefit = polar.benefits.create(
    type="meter_credit",
    description="1M tokens per month",
    properties={
        "meter_id": meter.id,
        "units": 1_000_000,
        "rollover": False,
    },
)
```

```bash
export BENEFIT_ID=$(curl -s -X POST https://sandbox-api.polar.sh/v1/benefits/ \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{
    "type": "meter_credit",
    "description": "1M tokens per month",
    "properties": { "meter_id": "'"$METER_ID"'", "units": 1000000, "rollover": false }
  }' | jq -r .id)
```
The examples use the sandbox client on API version `2026-10`.

### When credits are granted <a id="when-credits-are-granted"></a>

- **One-time products:** once, at purchase.
- **Subscriptions:** at the start of every billing cycle, whatever its interval: daily, weekly, monthly or yearly.
- **Subscriptions with a [meter cycle](/docs/features/usage-based-billing/billing#meter-cycle):** at the start of every meter period instead. A yearly plan with a monthly meter cycle grants credits every month.
No credits are granted while a subscription is `past_due`. When the benefit is revoked, for example because the subscription ended, its credits are removed.

### Rollover <a id="rollover"></a>
With **Rollover unused credits** on, units left at the end of a period are added to the next one. Without it, they expire. Changing the setting only affects credits granted after the change.

### Plan changes <a id="plan-changes"></a>
When a customer changes plan in the middle of a cycle, the old plan’s credits are removed and the new plan’s credits are granted in full.
With **Prorate credits on plan changes** on, both follow the time left in the cycle. A customer who moves from 1,000 to 10,000 credits halfway through the cycle loses 500 and gains 5,000. A change that resets the billing cycle grants full credits.

## Grant credits manually <a id="grant-credits-manually"></a>
Manual credits are added on top of any credits from a benefit. Use them for goodwill, a top-up outside a purchase, or a correction.

> [!NOTE]
> Granting and reversing manual credits through the API is available from API version 2027-01. The dashboard works on every version.

<!-- tab: CLI -->

```bash
polar customer_meters credits --customer-id <customer-id> --meter-id <meter-id> \
  --units 100 --external-id goodwill-2026-11-25
```
<!-- tab: Prompt -->

```text
Give customer user_123 100 extra credits on the AI tokens meter in my Polar sandbox organization, as a goodwill gesture.
```
From your code, with the `2027-01` SDK:
TypeScript
Python
cURL

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: process.env.POLAR_ACCESS_TOKEN!,
  environment: "sandbox",
});

const credit = await polar.customerMeters.credits({
  customer_id: customer.id,
  meter_id: meter.id,
  units: 100,
  rollover: false,
  external_id: "goodwill-2026-11-25",
});
```

```python
import os

from polar.v2027_01 import Polar

polar = Polar(os.environ["POLAR_ACCESS_TOKEN"], environment="sandbox")

credit = polar.customer_meters.credits(
    customer_id=customer.id,
    meter_id=meter.id,
    units=100,
    rollover=False,
    external_id="goodwill-2026-11-25",
)
```

```bash
export CREDIT_ID=$(curl -s -X POST https://sandbox-api.polar.sh/v1/customer-meters/credits \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2027-01" \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": "'"$CUSTOMER_ID"'",
    "meter_id": "'"$METER_ID"'",
    "units": 100,
    "rollover": false,
    "external_id": "goodwill-2026-11-25"
  }' | jq -r .id)
```

- `units` is a whole number from 1 to 1,000,000,000.
- `rollover` defaults to `false` in the API: unused credits expire at the end of the meter period.
- `external_id` is optional. Retrying with the same `external_id` and the same request returns the original credit instead of granting it twice. Reusing it for a different credit returns a `409`.
- The meter must belong to the customer’s organization and can’t be archived.
- The access token needs the `customers:write` scope.
The response is the `meter.credited` event that was recorded. The balance is updated before the response returns. If the meter is being updated at the same moment, it catches up shortly after.
A Meter Credits benefit can’t be granted by hand through the benefit grants API. Use this endpoint instead.

### Reverse a manual credit <a id="reverse-a-manual-credit"></a>
Reverse a credit added by mistake with **Reverse** on the credit in the customer meter’s history, or from the API with the ID of the `meter.credited` event:
TypeScript
Python
cURL

```javascript
await polar.customerMeters.reverseCredit(credit.id);
```

```python
polar.customer_meters.reverse_credit(credit.id)
```

```bash
curl -X POST "https://sandbox-api.polar.sh/v1/customer-meters/credits/$CREDIT_ID/reverse" \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2027-01"
```
Your agent can do it with the `customer_meters_reverse_credit` MCP operation. There’s no CLI command for it.
A reversal removes only the units the customer hasn’t used. Units already consumed stay consumed. Usage draws from non-rollover credits before rollover credits. A reversal is rejected when:

- The credit is older than 7 days.
- The credit was granted in a period that has already been invoiced.
- The credit has already been reversed. Each credit can be reversed once.
- All of its units have been used.
Only manual credits can be reversed. To remove credits from a Meter Credits benefit, revoke the benefit.

## Credit history <a id="credit-history"></a>
Every credit, reversal and revocation is recorded as a `meter.credited` system event on the customer. Its metadata contains:

| Key | Description |
|---|---|
| `meter_id` | The credited meter |
| `units` | The number of units. Negative for revocations and reversals. |
| `rollover` | Whether unused units carry over to the next meter period |
| `reason` | `benefit` for the Meter Credits benefit, including rolled-over units, or `manual` for the dashboard or API |
A reversal has `parent_id` set to the ID of the credit it reverses. The history is on the customer’s meter page in the dashboard.

## Track the balance <a id="track-the-balance"></a>

- **In the dashboard**: open **Customers**, select the customer and open **Usage** to see **Consumed**, **Credited**, **Balance** and **Overage** per meter. See [Monitor usage in the dashboard](/docs/features/usage-based-billing/monitor-dashboard#per-customer-usage).
- **In your application**: read the meter with `actor.meter()` or `polar.meter()`, or read `active_meters` from the [customer state](/docs/integrate/customer-state). See [Monitor usage in your application](/docs/features/usage-based-billing/monitor-application#read-a-meter).

## From the CLI or your agent <a id="from-the-cli-or-your-agent"></a>

| Task | CLI | MCP operation |
|---|---|---|
| Create a Meter Credits benefit | `polar benefits create --type meter_credit` | `benefits_create` |
| Grant credits manually | `polar customer_meters credits` | `customer_meters_credits` |
| Reverse a manual credit | Not available | `customer_meters_reverse_credit` |
| Read balances | `polar customer_meters list` | `customer_meters_list` |

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Usage](/docs/concepts/usage) | How credits and metered prices combine |
| [Meters](/docs/features/usage-based-billing/meters) | The meter credits are granted on |
| [Usage-based pricing](/docs/features/usage-based-billing/billing) | Bill overage beyond the credits |
| [Benefits](/docs/concepts/benefits) | How benefits are granted and revoked |
| [Credit Customer Meter API](/docs/api-reference/next/customer_meters/credit-customer-meter) | API reference (2027-01) |
| [Reverse Customer Meter Credit API](/docs/api-reference/next/customer_meters/reverse-customer-meter-credit) | API reference (2027-01) |
