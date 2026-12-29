---
title: Webhooks on your machine - Polar
source_url: https://polar.sh/docs/integrate/cli/webhooks
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:04.583334Z'
content_hash: 5092cc024876b563f7893be9d75506c1e9fcbfce40d701b587ad01efa20f0f52
breadcrumbs: []
parent: null
order: 27
license: null
---

CLI

# Webhooks on your machine <a id="page-title"></a>

Forward your organization’s webhooks to a local server with polar webhook listen, and send sample events with polar webhook trigger.
Polar delivers webhooks to public URLs, which your local server does not have.
The CLI bridges that gap: `polar webhook listen` streams your organization’s webhook
events to a local URL, and `polar webhook trigger` sends realistic sample events
whenever you need one, without waiting for a real checkout or subscription.
## Receive webhooks locally <a id="receive-webhooks-locally"></a>
1

Sign in and choose an organization
Terminal
```bash
polar auth login --sandbox
```
Pick the organization you want to receive events for. See
[Authentication](/docs/integrate/cli/authentication) for details.
2

Start listening
Point the CLI at the URL your webhook handler listens on:
Terminal
```bash
polar webhook listen http://localhost:3000/api/webhooks
```
A port alone works too: `polar webhook listen 3000` forwards to
`http://localhost:3000`, and `polar webhook listen 3000/api/webhooks` to that route.

```text
  ● Connected  Acme
  Forwarding   http://localhost:3000/api/webhooks
  Secret       6t3c8ce2247c493a3ade20uea4484d64  use this to verify signatures locally

  Waiting for events... press Ctrl+C to stop
```
3

Set the webhook secret
Events are signed with the secret shown in the banner, exactly like
production deliveries. Configure your handler with it so signature
verification passes:
.env
```text
POLAR_WEBHOOK_SECRET=6t3c8ce2247c493a3ade20uea4484d64
```
To write it without starting a session, print the secret and exit:
Terminal

```bash
echo "POLAR_WEBHOOK_SECRET=$(polar webhook listen --print-secret)" >> .env
```
Every webhook event for the organization is now forwarded to your URL with the
same headers and body a public endpoint would receive, and each delivery is
logged with its status code and duration. The connection reconnects on its own
if it drops. Press `Ctrl+C` to stop.

> [!NOTE]
> Events follow the active organization’s environment. Listen with a sandbox
organization while developing, and switch with `polar auth org` when you need
production events.

## Trigger sample events <a id="trigger-sample-events"></a>
`polar webhook trigger` delivers through your `listen` session, so start
`polar webhook listen` in one terminal first. Without an active session, the
trigger fails. Then send a sample event from another terminal:
Terminal

```bash
polar webhook trigger order.created
```
The CLI generates a realistic payload for the event, delivers it through your
`listen` session, and reports where it went. Nothing is created in your
organization. Run it without an event name to pick one from a list, or print
the catalog:
Terminal

```bash
polar webhook trigger --list
```

### Shape the payload <a id="shape-the-payload"></a>
Override any field with `path=value`, repeating the flag as needed. Values are
sent as text unless you pass `null`, a JSON object, an array or a quoted string:
Terminal

```bash
polar webhook trigger order.created \
  --override data.customer.email=jane@example.com \
  --override data.net_amount=4900
```
Generated IDs and values are random on every run. Pass any integer as
`--seed` to make them deterministic, so the same seed always produces the same
payload, which is handy for scripted tests:
Terminal

```bash
polar webhook trigger subscription.active --seed 42
```

### Inspect without sending <a id="inspect-without-sending"></a>
Print the payload instead of delivering it:
Terminal

```bash
polar webhook trigger checkout.created --dry-run
```

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Webhook events](/docs/integrate/webhooks/events) | Every event and its payload |
| [Delivery](/docs/integrate/webhooks/delivery) | Signatures, retries and timeouts for production endpoints |
| [Webhook endpoints](/docs/integrate/webhooks/endpoints) | Add a public endpoint before you go live |
