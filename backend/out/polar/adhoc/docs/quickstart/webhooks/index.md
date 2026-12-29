---
title: Sync customer state - Polar
source_url: https://polar.sh/docs/quickstart/webhooks
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:16.332210Z'
content_hash: ebbbfcb0cc4fe131f78f20aa9deb5ce87a501ff30ff52932b0e9284df91c5acf
breadcrumbs: []
parent: null
order: 6
license: null
---

Quickstart

# Sync customer state <a id="page-title"></a>

Listen to webhooks and read the customer state to grant access in your application.
> [!NOTE]
> **Why this matters:** Subscriptions renew, payments fail, customers upgrade and credits run out, often while the customer isn’t in your app. One webhook and one object tell you everything that changed. See [Customer state](/docs/integrate/customer-state).
In this step you’ll listen for state changes, then gate your AI feature on the customer’s subscription and credit balance.
The examples use the sandbox client from the [quickstart overview](/docs/quickstart/overview#prerequisites), on API version `2026-10`.

## Forward webhooks to your machine <a id="forward-webhooks-to-your-machine"></a>
Use the [Polar CLI](/docs/integrate/cli/webhooks) to receive your sandbox organization’s webhooks on your local server:
Terminal

```bash
curl -fsSL https://polar.sh/install.sh | bash
polar auth login --sandbox
polar webhook listen http://localhost:3000/api/webhooks
```
The CLI prints a webhook secret. Put it in your environment as `POLAR_WEBHOOK_SECRET`.

## Handle `customer.state_changed` <a id="handle-customer-state_changed"></a>
Polar sends `customer.state_changed` whenever a customer’s subscriptions, benefits or details change. The payload is the full customer state, so you don’t need to fetch anything else.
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
      hasPro: state.active_subscriptions.length > 0,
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
        save_access(state.external_id, has_pro=len(state.active_subscriptions) > 0)

    return "", 202
```
`validateEvent` (`validate_event` in Python) throws if the signature is invalid, and the handler answers `403`. Event types your SDK version doesn’t know yet get a `202`, so Polar doesn’t retry them. Without an SDK, verify the signature with a [Standard Webhooks library](/docs/integrate/webhooks/delivery#custom-validation). See [Webhook delivery](/docs/integrate/webhooks/delivery) for error handling and retries. If you use Next.js, Nuxt or Better Auth, an [adapter](/docs/integrate/sdk/adapters/introduction) gives you this handler in a few lines.

## Guard usage with the customer state <a id="guard-usage-with-the-customer-state"></a>
Before running an expensive action, read the customer state by your user ID and check the `balance` of the **AI tokens** meter in `active_meters`:
TypeScript
Python
cURL

```javascript
const state = await polar.customers.getStateExternal("user_123");

const tokens = state.active_meters.find(
  (m) => m.meter_id === process.env.POLAR_METER_ID,
);
if (!tokens || tokens.balance <= 0) {
  // Upsell, or block the request if you don't bill overage
}
```

```python
state = polar.customers.get_state_external("user_123")

tokens = next(
    (m for m in state.active_meters if m.meter_id == os.environ["POLAR_METER_ID"]), None
)
if tokens is None or tokens.balance <= 0:
    # Upsell, or block the request if you don't bill overage
    ...
```

```bash
curl https://sandbox-api.polar.sh/v1/customers/external/user_123/state \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10"
```

### With Pricing as Code Beta <a id="with-pricing-as-code-beta"></a>

> [!NOTE]
> Available from API version 2027-01.
If you manage your catalog with [Pricing as Code](/docs/features/pricing-as-code/overview), skip `POLAR_METER_ID` and match the meter by its external ID. A Polar ID changes when a new [catalog version](/docs/features/pricing-as-code/versioning) changes the meter, but the external ID matches across versions. On API version `2027-01`, each entry in `active_meters` has an `external_meter_id`:
TypeScript
Python

```javascript
const tokens = state.active_meters.find(
  (m) => m.external_meter_id === "ai_tokens",
);
```

```text
tokens = next(
    (m for m in state.active_meters if m.external_meter_id == "ai_tokens"), None
)
```
Use a client on `@polar-sh/sdk/2027-01` or `polar.v2027_01`. Over HTTP, send `Polar-Version: 2027-01`.
Polar never blocks events, so a guardrail like this lives in your application. Then [send the usage event](/docs/quickstart/track-usage) for the action, and the loop is complete.

## Verify it works <a id="verify-it-works"></a>
With `polar webhook listen` running, cancel Jane’s subscription immediately. From the CLI or API, its ID is in `active_subscriptions` of her customer state. The CLI logs a `customer.state_changed` delivery, and your handler records that Jane no longer has Pro.

<!-- tab: CLI -->

```bash
polar subscriptions revoke <subscription_id>
```
<!-- tab: Prompt -->

```text
Revoke user_123's Pro subscription in my Polar sandbox.
```
Canceling immediately (a revoke in the API) ends the subscription now. A subscription canceled at **End of current period** stays active until then, so access correctly continues.

## You’re done <a id="you’re-done"></a>
You’ve built the full loop: usage flows into a meter, a plan bills and credits that usage, customers buy through checkout, and your application stays in sync.

## Next: Go live <a id="_R_et5dfehld74t9_"></a>
Set up production, add a webhook endpoint and pass the account review.

## Customer portal <a id="_R_mt5dfehld74t9_"></a>
Let customers change plans, update payment methods and download invoices.

## Webhook events <a id="_R_ut5dfehld74t9_"></a>
Every event Polar sends, and when.

## How Polar works <a id="_R_16t5dfehld74t9_"></a>
The concepts behind everything you just built.
