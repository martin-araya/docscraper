---
title: Python SDK - Polar
source_url: https://polar.sh/docs/integrate/sdk/python
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:35:51.165342Z'
content_hash: 214a3ea3dc426a92b2f5e8fb32a3a19b349eb53c6a3b3d64a2fd2a12faf0c7fa
breadcrumbs: []
parent: null
order: 138
license: null
---

SDKs & Frameworks

# Python SDK <a id="page-title"></a>

Install and configure polar-sdk: create a versioned sync or async client, switch between sandbox and production, page through lists, handle errors and batch usage events.
`polar-sdk` is the official Python client for the Polar API, with synchronous and asynchronous clients. It requires Python 3.11 or later.
## Install <a id="install"></a>

<!-- tab: uv -->

```bash
uv add polar-sdk
```
<!-- tab: pip -->

```bash
pip install polar-sdk
```

## Create a client <a id="create-a-client"></a>
Create an [organization access token](/docs/integrate/oat) in **Settings → Access Tokens**, or run `polar auth token`, and store it in `POLAR_ACCESS_TOKEN`. Then make your first request:
main.py

```python
import os

from polar.v2026_10 import Polar

polar = Polar(os.environ["POLAR_ACCESS_TOKEN"], environment="sandbox")

state = polar.customers.get_state_external("user_123")
print(state.active_subscriptions)
```
The import path pins the client to API version `2026-10`: its types and the `Polar-Version` header it sends. See [SDKs](/docs/integrate/sdk/introduction#api-versions).

### Async client <a id="async-client"></a>
Use `PolarAsync` in asynchronous applications:
async\_main.py

```python
import asyncio
import os

from polar.v2026_10 import PolarAsync

async def main() -> None:
    async with PolarAsync(os.environ["POLAR_ACCESS_TOKEN"], environment="sandbox") as polar:
        state = await polar.customers.get_state_external("user_123")
        print(state.active_subscriptions)

asyncio.run(main())
```
Both clients work as context managers, `with Polar(...)` and `async with PolarAsync(...)`, and close their HTTP connections when the block exits.

### Options <a id="options"></a>

| Argument | Default | Description |
|---|---|---|
| `access_token` | Required | An organization access token, or a user’s [OAuth 2.0](/docs/integrate/oauth2/introduction) access token |
| `environment` | `"production"` | `"sandbox"` calls `https://sandbox-api.polar.sh`. A token only works in the environment it was created in. |
| `timeout` | `5.0` | Request timeout in seconds. Override it per call with `request_timeout=`. |
| `organization_id` | `None` | The organization to act on, for tokens that can access more than one |

## List resources <a id="list-resources"></a>
List methods return one page. `iter_list` yields every item across pages:

```python
for product in polar.products.iter_list(is_archived=False):
    print(product.name)
```

## Handle errors <a id="handle-errors"></a>
Every SDK error extends `polar.PolarError`. Errors the API documents, such as `ResourceNotFound`, have their own classes in `polar.v2026_10.errors`:

```python
from polar import PolarRateLimitError
from polar.v2026_10.errors import ResourceNotFound

try:
    polar.customers.get_state_external("user_123")
except ResourceNotFound:
    ...  # No customer with this external ID
except PolarRateLimitError:
    ...  # Back off and retry
```

## Verify webhooks <a id="verify-webhooks"></a>
`validate_event` checks the signature and returns a typed event:

```python
from polar.v2026_10.webhooks import validate_event

event = validate_event(request_body, request_headers, os.environ["POLAR_WEBHOOK_SECRET"])
```
See [Handle deliveries](/docs/integrate/webhooks/delivery) for a full handler.

## Send usage events <a id="send-usage-events"></a>
`polar.track` on `PolarAsync` adds an event to the SDK’s queue and returns. The SDK sends queued events in batches in the background, and leaving the `async with` block sends what’s left:

```text
async with PolarAsync(os.environ["POLAR_ACCESS_TOKEN"], environment="sandbox") as polar:
    await polar.track(
        name="ai_usage",
        external_customer_id="user_123",
        metadata={"total_tokens": 77},
    )
```
In a serverless function, call `await polar.flush()` before returning. The synchronous `Polar` client has no queue: send events with `polar.events.ingest(events=[...])` instead. See [Send events](/docs/features/usage-based-billing/event-ingestion) for configuring the queue, duplicates and limits.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Source on GitHub](https://github.com/polarsource/polar/tree/main/sdk/python) | The SDK’s code |
| [API reference](/docs/api-reference/current) | Every operation, with Python samples |
| [Authentication](/docs/integrate/authentication) | Which token to use |
