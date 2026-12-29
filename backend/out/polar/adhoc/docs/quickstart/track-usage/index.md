---
title: Track usage - Polar
source_url: https://polar.sh/docs/quickstart/track-usage
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:14.046300Z'
content_hash: 71a0fddc532ceb33212b3e775131c7b0ff6935f01190557e6ed9bb5999800519
breadcrumbs: []
parent: null
order: 3
license: null
---

Quickstart

# Track usage <a id="page-title"></a>

Send usage events from your application and aggregate them with a meter.
> [!NOTE]
> **Why start here?** Events are the raw record of what customers do. Send them early and you’ll have real usage data, whether you charge for it or not. See [Usage](/docs/concepts/usage).
In this step you’ll send events for an AI feature and create a meter that sums the tokens each customer uses.
The examples use the sandbox client from the [quickstart overview](/docs/quickstart/overview#prerequisites), on API version `2026-10`.

## Send your first event <a id="send-your-first-event"></a>
Send an event whenever a customer does something you want to measure, whether you’ll bill for it, limit it or just track it. Identify the customer with your own user ID as `external_customer_id` (see [External IDs](/docs/integrate/external-ids)):
TypeScript
Python
cURL

```javascript
import { polar } from "./polar";

await polar.track({
  name: "ai_usage",
  external_customer_id: "user_123",
  metadata: {
    model: "gpt-4.1-nano",
    total_tokens: 77,
  },
});

await polar.flush();
```

```python
import asyncio
import os

from polar.v2026_10 import PolarAsync

async def main() -> None:
    async with PolarAsync(os.environ["POLAR_ACCESS_TOKEN"], environment="sandbox") as polar:
        await polar.track(
            name="ai_usage",
            external_customer_id="user_123",
            metadata={
                "model": "gpt-4.1-nano",
                "total_tokens": 77,
            },
        )

asyncio.run(main())
```

```bash
curl -X POST https://sandbox-api.polar.sh/v1/events/ingest \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{
    "events": [
      {
        "name": "ai_usage",
        "external_customer_id": "user_123",
        "metadata": { "model": "gpt-4.1-nano", "total_tokens": 77 }
      }
    ]
  }'
```
`track()` adds the event to the SDK’s queue and returns. The SDK sends queued events in batches in the background. `flush()` waits until they’re delivered, and in Python leaving the `async with` block does the same. In Python, `track()` is only on the async client, `PolarAsync`. See [Send events](/docs/features/usage-based-billing/event-ingestion) for running the queue in a server or serverless function.
You don’t need to create the customer first. Polar accepts the event now, and links it to the customer once one exists with `external_id` set to `user_123`. You’ll do that in [step 3](/docs/quickstart/checkout).

> [!NOTE]
> Send raw facts, like the tokens used by one request, not running totals. Polar does the aggregation, so the same events can feed several meters later.
For LLM calls, streams and S3 uploads, an [ingestion strategy](/docs/features/usage-based-billing/ingestion-strategies/ingestion-strategy) can send these events for you.

## Create a meter <a id="create-a-meter"></a>
A meter selects events with a filter and aggregates them into usage. Create one that sums `total_tokens` across `ai_usage` events:

<!-- tab: CLI -->

```bash
export POLAR_METER_ID=$(polar meters create --name "AI tokens" \
  --filter '{"conjunction":"and","clauses":[{"property":"name","operator":"eq","value":"ai_usage"}]}' \
  --aggregation '{"func":"sum","property":"total_tokens"}' | jq -r .id)
```
<!-- tab: Prompt -->

```text
Create a meter called AI tokens in my Polar sandbox that sums total_tokens across ai_usage events.
```
<!-- tab: Pricing as Code Beta -->

```bash
polar auth login --sandbox
polar config init
```
<!-- tab: Pricing as Code Beta -->

```javascript
import { defineConfig } from '@polar-sh/config'
import { z } from 'zod'

export default defineConfig({
  events: ({ event }) => ({
    ai_usage: event(z.object({ model: z.string(), total_tokens: z.number() })),
  }),
  meters: ({ meter, events }) => ({
    ai_tokens: meter('AI tokens').on(events.ai_usage).sum('total_tokens'),
  }),
})
```
<!-- tab: Pricing as Code Beta -->

```bash
polar config draft
polar config publish
```
Metadata keys are used directly as properties, without a `metadata.` prefix.
Polar backfills a new meter from events you’ve already sent, so your first event counts.
Save the meter’s ID as `POLAR_METER_ID` in your application’s environment. You’ll use it in [step 2](/docs/quickstart/catalog) and to check balances in [step 4](/docs/quickstart/webhooks). In the dashboard, open the **AI tokens** meter and click **Copy meter ID**. The CLI example exports it already.

> [!NOTE]
> Using [Pricing as Code](/docs/features/pricing-as-code/overview)? Skip this and refer to the meter by its external ID, `ai_tokens`. A Polar ID changes when a new [catalog version](/docs/features/pricing-as-code/versioning) changes the meter, but the external ID stays the same across versions.

## Verify it works <a id="verify-it-works"></a>
Read the meter’s usage for `user_123`. It includes the 77 tokens from your event.

<!-- tab: CLI -->

```bash
polar meters quantities $POLAR_METER_ID --external-customer-id user_123 \
  --start-timestamp 2026-11-01T00:00:00Z --end-timestamp 2026-12-01T00:00:00Z --interval month
```
<!-- tab: Prompt -->

```text
Show this month's usage of the AI tokens meter for customer user_123 in my Polar sandbox.
```

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Send events](/docs/features/usage-based-billing/event-ingestion) | The event queue, duplicates, limits and backdated events |
| [Meters](/docs/features/usage-based-billing/meters) | Filters, aggregations and units |
| [Cost insights](/docs/features/cost-insights/introduction) | Track what each customer costs you on the same events |

## Next: Set up your catalog <a id="_R_5l5dfehld74t9_"></a>
Turn this meter into a price, and include credits in a plan.
