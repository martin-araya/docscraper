---
title: Check access with customer state - Polar
source_url: https://polar.sh/docs/integrate/customer-state
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:56.280820Z'
content_hash: d0a0fa2040772ba6281d70cf6c0ca95256bd60e52df58109895b233cb302b9f1
breadcrumbs: []
parent: null
order: 98
license: null
---

Customers

# Check access with customer state <a id="page-title"></a>

Read a customer’s active subscriptions, granted benefits and meter balances in one call or one webhook, and gate features in your app.
The **customer state** is one object with everything you need to decide what a customer can access: their details, **active** subscriptions, **granted** benefits and **active** meters with balances. Read it by your own user ID, or receive it in the `customer.state_changed` webhook whenever it changes. See [Customers](/docs/concepts/customers#customer-state) for the concept.
The examples use the sandbox client from the [quickstart overview](/docs/quickstart/overview#prerequisites), on API version `2026-10`.
## Read the state <a id="read-the-state"></a>
TypeScript
Python
cURL

```javascript
const state = await polar.customers.getStateExternal("user_123");

const hasPro = state.active_subscriptions.some((s) => s.product_id === proProductId);
const tokens = state.active_meters.find((m) => m.meter_id === meterId);
```

```python
state = polar.customers.get_state_external("user_123")

has_pro = any(s.product_id == pro_product_id for s in state.active_subscriptions)
tokens = next((m for m in state.active_meters if m.meter_id == meter_id), None)
```

```bash
curl https://sandbox-api.polar.sh/v1/customers/external/user_123/state \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10"
```
To use Polar’s customer ID, call `getState` (`get_state` in Python), or `GET /v1/customers/{id}/state`.
To look up the same information by hand:

<!-- tab: CLI -->

```bash
polar customers get_state_external user_123
```
<!-- tab: Prompt -->

```text
Show the customer state for user_123 in my Polar sandbox.
```

## Handle `customer.state_changed` <a id="handle-customer-state_changed"></a>
The webhook’s payload is the full state, so you don’t need to fetch anything:
TypeScript
Python

```javascript
import { webhooks } from "@polar-sh/sdk/2026-10";

export async function POST(request: Request) {
  let event;
  try {
    event = await webhooks.validateEvent(
      await request.text(),
      {
        "webhook-id": request.headers.get("webhook-id") ?? "",
        "webhook-timestamp": request.headers.get("webhook-timestamp") ?? "",
        "webhook-signature": request.headers.get("webhook-signature") ?? "",
      },
      process.env.POLAR_WEBHOOK_SECRET!,
    );
  } catch (error) {
    if (error instanceof webhooks.PolarWebhookVerificationError) {
      return new Response(null, { status: 403 });
    }
    if (error instanceof webhooks.PolarWebhookUnknownTypeError) {
      return new Response(null, { status: 202 });
    }
    throw error;
  }

  if (event.type === "customer.state_changed") {
    const state = event.data;
    await saveAccess(state.external_id, {
      hasPro: state.active_subscriptions.some((s) => s.product_id === proProductId),
      features: state.granted_benefits.map((g) => g.benefit_id),
    });
  }

  return new Response(null, { status: 202 });
}
```

```python
import os

from flask import Flask, request
from polar.v2026_10.webhooks import (
    PolarWebhookUnknownTypeError,
    PolarWebhookVerificationError,
    validate_event,
)

app = Flask(__name__)

@app.post("/api/webhooks")
def webhook():
    try:
        event = validate_event(
            request.get_data(),
            dict(request.headers),
            os.environ["POLAR_WEBHOOK_SECRET"],
        )
    except PolarWebhookVerificationError:
        return "", 403
    except PolarWebhookUnknownTypeError:
        return "", 202

    if event.type == "customer.state_changed":
        state = event.data
        save_access(
            state.external_id,
            has_pro=any(s.product_id == pro_product_id for s in state.active_subscriptions),
            features=[g.benefit_id for g in state.granted_benefits],
        )

    return "", 202
```
Test it locally by forwarding your sandbox webhooks with the [CLI](/docs/integrate/cli/webhooks):
Terminal

```bash
polar webhook listen http://localhost:3000/api/webhooks
```
Without an SDK, verify signatures with a [Standard Webhooks library](/docs/integrate/webhooks/delivery#custom-validation).

## The state object <a id="the-state-object"></a>

| Field | Contents |
|---|---|
| `id`, `external_id`, `email`, `name`, `metadata`, … | The customer’s details, as on the [customer](/docs/features/customer-management#customer-fields) |
| `type` | `individual` or `team` |
| `active_subscriptions[]` | Subscriptions with `status` `active` or `trialing`. Each has `product_id`, `current_period_end`, `cancel_at_period_end`, `seats`, `units`, `metadata` and `meters[]` (usage this period: `meter_id`, `consumed_units`, `credited_units`, `amount`) |
| `granted_benefits[]` | Benefits currently granted. Each has `benefit_id`, `benefit_type`, `benefit_metadata` and `properties` (like a license key or Discord connection) |
| `active_meters[]` | Meter balances: `meter_id`, `consumed_units`, `credited_units` and `balance` (credited minus consumed) |
Common checks:

- **A plan:** a subscription in `active_subscriptions` with your `product_id`. A subscription canceled at period end stays here until it ends.
- **A feature flag:** a grant in `granted_benefits` with your `benefit_id`, or with a `benefit_metadata` key you set on the benefit. See [Feature flags](/docs/features/benefits/feature-flags).
- **Credits left:** the `balance` of your meter in `active_meters`. Polar never blocks usage, so enforce limits in your app.

> [!NOTE]
> The state is per customer, not per member. For a [team customer](/docs/concepts/customers#individuals-and-teams), it shows what the team bought. Check the member’s own benefit grants or seat to decide what an individual member can use.

## When `customer.state_changed` fires <a id="when-customer-state_changed-fires"></a>

- A customer is created, updated or deleted
- A subscription is created, updated, canceled, revoked or renewed
- A benefit is granted, updated or revoked
- A meter balance changes, from usage or credits
- A license key changes

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Customers](/docs/concepts/customers) | External IDs, teams and the customer state |
| [Sync customer state](/docs/quickstart/webhooks) | The quickstart step that builds this handler |
| [Webhook events](/docs/integrate/webhooks/events) | Every event Polar sends |
| [Get Customer State by External ID](/docs/api-reference/current/customers/get-customer-state-by-external-id) | API reference |
| [`customer.state_changed`](/docs/api-reference/current/customer_state_changed) | Webhook payload reference |
