---
title: Monitor usage in your application - Polar
source_url: https://polar.sh/docs/features/usage-based-billing/monitor-application
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:59.444325Z'
content_hash: df22215c3f34cdb5eddfa41c5135196b1a01992537fd7b89bbc2d905ecf68d09
breadcrumbs: []
parent: null
order: 68
license: null
---

Monitor usage

# Monitor usage in your application <a id="page-title"></a>

Read a customer’s meter with actor.meter() or polar.meter(), gate features on credit balances, query usage over time, and show usage to customers.
Read a customer’s meter in your application to check credit balances, enforce limits, render usage charts or display consumption to customers. To inspect usage by hand in the Polar UI or CLI, see [Monitor usage in the dashboard](/docs/features/usage-based-billing/monitor-dashboard).
The examples on this page use the sandbox and API version `2026-10`.
> [!NOTE]
> Polar never blocks usage when a customer runs out of credits. Events are always accepted, and the balance goes negative. Check the balance in your application before serving requests if you want to enforce a limit.

## Choose how to read usage <a id="choose-how-to-read-usage"></a>

| Goal | What to use |
|---|---|
| Read a customer’s usage and balance, or gate features | `actor.meter()` or `polar.meter()` |
| Build usage charts over a time range | [Get Meter Quantities API](/docs/api-reference/current/meters/get-meter-quantities) |
| Show usage to customers in your own UI | [Customer Portal API](/docs/api-reference/current/customer_portal/list-meters) with a customer session token |
| Let Polar host the usage page | Hosted [Customer Portal](/docs/features/customer-portal/introduction) |

## Read a meter <a id="read-a-meter"></a>
Bind a customer once with `polar.actor()` and read any meter with `actor.meter()`. You can then track events on the same actor without repeating the customer ID:
TypeScript
Python
cURL

```javascript
import { createPolar } from "@polar-sh/sdk/2026-10";

const polar = createPolar({
  accessToken: process.env.POLAR_ACCESS_TOKEN!,
  environment: "sandbox",
});

const actor = polar.actor({ external_customer_id: "user_123" });
const usage = await actor.meter({ meter_id: meterId });

if (!usage || usage.balance <= 0) {
  throw new Error("No token credits remaining");
}

await actor.track({
  name: "ai_usage",
  metadata: { model: "gpt-4.1-nano", total_tokens: 77 },
});
```

```python
import os

from polar.v2026_10 import PolarAsync

async with PolarAsync(
    os.environ["POLAR_ACCESS_TOKEN"],
    environment="sandbox",
) as polar:
    actor = polar.actor(external_customer_id="user_123")
    usage = await actor.meter(meter_id=meter_id)

    if not usage or usage.balance <= 0:
        raise RuntimeError("No token credits remaining")

    await actor.track(
        name="ai_usage",
        metadata={"model": "gpt-4.1-nano", "total_tokens": 77},
    )
```

```bash
curl -G "https://sandbox-api.polar.sh/v1/customer-meters/" \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  --data-urlencode "external_customer_id=user_123" \
  --data-urlencode "meter_id=$METER_ID" \
  --data-urlencode "limit=1"
```
To read a meter in a single call without creating an actor, pass the customer ID directly to `polar.meter()`:
TypeScript
Python

```javascript
const usage = await polar.meter({
  meter_id: meterId,
  external_customer_id: "user_123",
});
```

```text
usage = await polar.meter(
    meter_id=meter_id,
    external_customer_id="user_123",
)
```
`meter()` returns a `CustomerMeter` object with `consumed_units`, `credited_units` and `balance` (credited minus consumed), or `null` (`None` in Python) if the customer has no meter record yet.
Create one shared client outside your request handlers and reuse it across requests. Member IDs (`external_member_id` or `member_id`) passed to `actor()` attach to tracked events; meter reads are always customer-wide.

> [!NOTE]
> In Python, `actor()`, `track()` and `meter()` are on `PolarAsync`. With the synchronous `Polar` client, call `polar.customer_meters.list(external_customer_id="user_123", meter_id=meter_id)`.

## Query usage over time <a id="query-usage-over-time"></a>
Call `meters.quantities` to read a meter’s aggregated usage bucketed by `hour`, `day`, `week`, `month` or `year` for charts and reporting. Pass `external_customer_id` or `customer_id` to scope it to one customer, or omit both for organization-wide totals:
TypeScript
Python
cURL

```javascript
const quantities = await polar.meters.quantities(meterId, {
  start_timestamp: "2026-11-01T00:00:00Z",
  end_timestamp: "2026-12-01T00:00:00Z",
  interval: "day",
  external_customer_id: "user_123",
});
```

```text
quantities = await polar.meters.quantities(
    meter_id,
    start_timestamp="2026-11-01T00:00:00Z",
    end_timestamp="2026-12-01T00:00:00Z",
    interval="day",
    external_customer_id="user_123",
)
```

```bash
curl -G "https://sandbox-api.polar.sh/v1/meters/$METER_ID/quantities" \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  --data-urlencode "start_timestamp=2026-11-01T00:00:00Z" \
  --data-urlencode "end_timestamp=2026-12-01T00:00:00Z" \
  --data-urlencode "interval=day" \
  --data-urlencode "external_customer_id=user_123"
```
The response contains `quantities` (an array of `{ timestamp, quantity }` buckets) and `total` for the whole range.

## Show usage to customers <a id="show-usage-to-customers"></a>
You can let Polar display usage in the hosted portal or render it yourself inside your own app.

### Hosted Customer Portal <a id="hosted-customer-portal"></a>
Turn on **Settings → Customer Portal → Show metered usage** to show each customer’s consumed units, credit balances and estimated charges on their **Usage** page in the [Customer Portal](/docs/features/customer-portal/introduction).

### Custom in-app UI <a id="custom-in-app-ui"></a>
To display balances inside your own frontend without exposing your organization access token, create a [customer session](/docs/features/customer-portal/custom-portal#create-a-customer-session) on your backend and call the Customer Portal API with the returned `polar_mst_` session token:
TypeScript
Python
cURL

```javascript
import { createPolar } from "@polar-sh/sdk/2026-10";

// Create on your server with your organization access token:
const session = await polar.customerSessions.create({
  external_customer_id: "user_123",
});

// Safe to call with the customer session token:
const portal = createPolar({
  accessToken: session.token,
  environment: "sandbox",
});

const meters = await portal.customerPortal.customerMeters.list();
```

```python
from polar.v2026_10 import Polar

# Create on your server with your organization access token:
session = polar.customer_sessions.create(external_customer_id="user_123")

# Safe to call with the customer session token:
portal = Polar(session.token, environment="sandbox")
meters = portal.customer_portal.customer_meters.list()
```

```bash
curl "https://sandbox-api.polar.sh/v1/customer-portal/meters/" \
  -H "Authorization: Bearer $CUSTOMER_TOKEN" \
  -H "Polar-Version: 2026-10"
```
The Customer Portal meters endpoints keep working even if **Show metered usage** is turned off in your portal settings.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Send events](/docs/features/usage-based-billing/event-ingestion) | Queueing, batching and `RedisEventQueue` for event delivery |
| [Monitor usage in the dashboard](/docs/features/usage-based-billing/monitor-dashboard) | Inspect meters, events and balances in the Polar UI or CLI |
| [Build your own portal](/docs/features/customer-portal/custom-portal) | Create customer sessions and call the Customer Portal API |
| [Credits](/docs/features/usage-based-billing/credits) | How credit balances, rollover and overage work |
| [Get Meter Quantities API](/docs/api-reference/current/meters/get-meter-quantities) | API reference |
| [List Customer Meters API](/docs/api-reference/current/customer_meters/list-customer-meters) | API reference |
