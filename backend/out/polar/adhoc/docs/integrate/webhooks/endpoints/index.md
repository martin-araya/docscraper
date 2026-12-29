---
title: Set up a webhook endpoint - Polar
source_url: https://polar.sh/docs/integrate/webhooks/endpoints
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:32.904361Z'
content_hash: 1c14e9487920e0b74fa9f3aaee1163a9231ec37877a5c75fe26f7202332d603b
breadcrumbs: []
parent: null
order: 306
license: null
---

Webhooks

# Set up a webhook endpoint <a id="page-title"></a>

Create a webhook endpoint from the dashboard, CLI, an agent or the API, pick its events, format and API version, and test it locally.
A **webhook endpoint** is a URL on your server that Polar sends events to, such as `order.paid` or `customer.state_changed`. Polar posts each event as soon as it happens, so you don’t have to poll the API.
Every request is signed with the endpoint’s secret. The TypeScript and Python SDKs verify the signature and return a typed payload. See [Handle deliveries](/docs/integrate/webhooks/delivery).
> [!NOTE]
> Build against the [sandbox](/docs/integrate/sandbox) first. Test purchases, renewals, cancellations and refunds there trigger the same events without real money.

## Create an endpoint <a id="create-an-endpoint"></a>
The URL must use `https://` and be publicly reachable. Polar rejects `localhost` and private IP addresses. To receive events on your machine, use [`polar webhook listen`](#test-locally) instead.

<!-- tab: CLI -->

```bash
polar webhooks create_webhook_endpoint \
  --url https://example.com/api/webhooks \
  --format raw \
  --api-version 2026-10 \
  --events customer.state_changed \
  --events order.paid
```
<!-- tab: Prompt -->

```text
Create a webhook endpoint in my Polar sandbox organization for https://example.com/api/webhooks
that receives customer.state_changed and order.paid, and show me its secret.
```
To create endpoints from code, for example when you provision environments:
TypeScript
Python
cURL

```javascript
const endpoint = await polar.webhooks.createWebhookEndpoint({
  url: "https://example.com/api/webhooks",
  format: "raw",
  events: ["customer.state_changed", "order.paid"],
});

console.log(endpoint.secret);
```

```python
endpoint = polar.webhooks.create_webhook_endpoint(
    url="https://example.com/api/webhooks",
    format="raw",
    events=["customer.state_changed", "order.paid"],
)

print(endpoint.secret)
```

```bash
curl -X POST https://sandbox-api.polar.sh/v1/webhooks/endpoints \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{
    "url": "https://example.com/api/webhooks",
    "format": "raw",
    "events": ["customer.state_changed", "order.paid"]
  }'
```
The examples use the sandbox client from [Authentication](/docs/integrate/authentication#send-a-token), on API version `2026-10`. See [Create Webhook Endpoint](/docs/api-reference/current/webhooks/create-webhook-endpoint).

### Format <a id="format"></a>

- **Raw** sends the event as JSON. Use it for your own handlers.
- **Discord** and **Slack** turn the event into a chat message for a channel. Paste the channel’s incoming webhook URL. When the URL starts with `https://discord.com/api/webhooks` or `https://hooks.slack.com/services/`, the dashboard selects the format for you.

### API version <a id="api-version"></a>
Each endpoint has an API version, which sets the shape of its payloads. It defaults to the current version, `2026-10`. Use the same version as your SDK import (`@polar-sh/sdk/2026-10`, `polar.v2026_10`), so the SDK parses the payloads it receives. Every delivery carries the version in the `webhook-api-version` header.

### Events <a id="events"></a>
Subscribe only to the events your handler acts on. For access control, `customer.state_changed` alone is often enough. See [Webhook events](/docs/integrate/webhooks/events) for the full list.

## Copy the secret <a id="copy-the-secret"></a>
Polar generates the secret when it creates the endpoint. You can’t set your own.

- Open the endpoint in **Settings → Webhooks**
- Click **Copy Secret**
- Store it on your server as `POLAR_WEBHOOK_SECRET`
To rotate it, click **Reset Secret**, or run `polar webhooks reset_webhook_endpoint_secret <id>`. The old secret stops working immediately, so update your server right away.
Secrets generated on or after 8 September 2026, 00:00 UTC are signed with [Standard Webhooks](https://www.standardwebhooks.com/). Older secrets use Polar’s original HMAC scheme. The endpoint page shows which one applies. See [Custom validation](/docs/integrate/webhooks/delivery#custom-validation).

## Verify signature <a id="verify-signature"></a>
Verify every request before you trust it. The SDKs do it in one call:
TypeScript
Python

```javascript
import { webhooks } from "@polar-sh/sdk/2026-10";

const event = await webhooks.validateEvent(body, headers, process.env.POLAR_WEBHOOK_SECRET!);
```

```python
import os

from polar.v2026_10.webhooks import validate_event

event = validate_event(body, headers, os.environ["POLAR_WEBHOOK_SECRET"])
```
`body` is the raw request body, before any JSON parsing. See [Handle deliveries](/docs/integrate/webhooks/delivery#validate-and-parse-webhooks) for full handlers and error handling.

## Test locally <a id="test-locally"></a>
The [Polar CLI](/docs/integrate/cli/webhooks) forwards your organization’s webhooks to a URL on your machine, so you can test handlers before you deploy them:
Terminal

```bash
curl -fsSL https://polar.sh/install.sh | bash
polar auth login --sandbox
polar webhook listen http://localhost:3000/api/webhooks
```
The CLI prints the secret it signs events with. Use it as `POLAR_WEBHOOK_SECRET` while you develop. To send a sample event on demand, run `polar webhook trigger order.created` in another terminal.

## From the CLI or your agent <a id="from-the-cli-or-your-agent"></a>

| Action | CLI | MCP operation |
|---|---|---|
| List endpoints | `polar webhooks list_webhook_endpoints` | `webhooks_list_webhook_endpoints` |
| Update URL, events or format | `polar webhooks update_webhook_endpoint <id>` | `webhooks_update_webhook_endpoint` |
| Disable or enable | `polar webhooks update_webhook_endpoint <id> --enabled=false` | `webhooks_update_webhook_endpoint` |
| Reset the secret | `polar webhooks reset_webhook_endpoint_secret <id>` | `webhooks_reset_webhook_endpoint_secret` |
| Delete | `polar webhooks delete_webhook_endpoint <id>` | `webhooks_delete_webhook_endpoint` |
See the [CLI reference](/docs/integrate/cli/reference/webhooks) and [MCP operations](/docs/agents/mcp-operations).

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Handle deliveries](/docs/integrate/webhooks/delivery) | Verify signatures, retries, timeouts and the delivery log |
| [Webhook events](/docs/integrate/webhooks/events) | Every event Polar sends, and when |
| [Webhooks on your machine](/docs/integrate/cli/webhooks) | `polar webhook listen` and `polar webhook trigger` |
| [Customer state](/docs/integrate/customer-state) | Grant access from one webhook |
