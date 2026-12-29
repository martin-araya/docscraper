---
title: Integrate Polar with Next.js - Polar
source_url: https://polar.sh/docs/guides/nextjs
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:21.440142Z'
content_hash: b0555056dafe75d9d9f88eb142b700f282a60351a247ee83005b2010ac4e49fd
breadcrumbs: []
parent: null
order: 147
license: null
---

Framework Guides

# Integrate Polar with Next.js <a id="page-title"></a>

Follow a step-by-step Next.js App Router integration: an API client, a checkout route and a verified webhook handler, tested locally against the sandbox.
This guide adds Polar to a Next.js App Router project: a client for the API, a route that sends customers to checkout, and a route that receives webhooks. It uses the [`@polar-sh/nextjs` adapter](/docs/integrate/sdk/adapters/nextjs) and API version `2026-10`.
Build against the [sandbox](/docs/integrate/sandbox) first. Nothing there moves real money. The complete code is in the [polar-next example](https://github.com/polarsource/polar-next) on GitHub.
To scaffold the routes in an existing Next.js project instead, run:
Terminal
```bash
npx polar-init
```

## Install the packages <a id="install-the-packages"></a>
Terminal

```bash
pnpm add @polar-sh/sdk @polar-sh/nextjs
```

## Set the access token <a id="set-the-access-token"></a>
Create an [organization access token](/docs/integrate/oat) in your sandbox organization’s **Settings → Access Tokens**, or run `polar auth token`, and add it to `.env.local`:
.env.local

```text
POLAR_ACCESS_TOKEN="polar_oat_..."
```

## Create an API client <a id="create-an-api-client"></a>
Use the client for any API call your app makes, such as listing products:
src/polar.ts

```javascript
import { createPolar } from "@polar-sh/sdk/2026-10";

export const polar = createPolar({
  accessToken: process.env.POLAR_ACCESS_TOKEN!,
  environment: "sandbox",
});
```
When you go live, remove `environment` or set it to `"production"`, and use a production token.

## Add a checkout route <a id="add-a-checkout-route"></a>
The `Checkout` handler creates a Checkout Session and redirects the customer to it:
src/app/checkout/route.ts

```javascript
import { Checkout } from "@polar-sh/nextjs";

export const GET = Checkout({
  accessToken: process.env.POLAR_ACCESS_TOKEN!,
  successUrl: "https://example.com/confirmation",
  environment: "sandbox",
});
```
Link to `/checkout?products=<product_id>`. Add `&external_customer_id=<your user ID>` so Polar links the customer to your user. The handler appends `checkout_id={CHECKOUT_ID}` to `successUrl`. See the [adapter reference](/docs/integrate/sdk/adapters/nextjs#checkout) for every query parameter.

## Receive webhooks <a id="receive-webhooks"></a>
Webhooks keep your database in sync with checkouts, orders and subscriptions.

### Forward webhooks locally <a id="forward-webhooks-locally"></a>
The [Polar CLI](/docs/integrate/cli/webhooks) forwards your sandbox organization’s webhooks to your dev server:
Terminal

```bash
polar auth login --sandbox
polar webhook listen http://localhost:3000/api/webhook/polar
```
Copy the secret it prints into `.env.local`:
.env.local

```text
POLAR_WEBHOOK_SECRET="..."
```
When you deploy, [create a webhook endpoint](/docs/integrate/webhooks/endpoints) in **Settings → Webhooks** for `https://<your-domain>/api/webhook/polar` and use that endpoint’s secret instead.

### Add the webhook route <a id="add-the-webhook-route"></a>
The `Webhooks` handler verifies the signature, then calls your handlers with a typed payload:
src/app/api/webhook/polar/route.ts

```javascript
import { Webhooks } from "@polar-sh/nextjs";

export const POST = Webhooks({
  webhookSecret: process.env.POLAR_WEBHOOK_SECRET!,
  onOrderPaid: async (payload) => {
    // Fulfill the order in payload.data
  },
  onCustomerStateChanged: async (payload) => {
    // Grant or revoke access from payload.data
  },
});
```
`onCustomerStateChanged` is often all you need for access control. See [Customer state](/docs/integrate/customer-state) and [Webhook events](/docs/integrate/webhooks/events).

## Verify it works <a id="verify-it-works"></a>

- Start your dev server and `polar webhook listen`
- Open `/checkout?products=<product_id>` and pay with the test card `4242 4242 4242 4242`
- You land on your success URL, and the CLI logs `order.paid` and `customer.state_changed` deliveries to your route
The checkout’s status reaches `succeeded` shortly after payment. Polar sends `checkout.updated` when it does, so a confirmation page that waits for it can update its UI then.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Next.js adapter](/docs/integrate/sdk/adapters/nextjs) | Checkout query parameters, Customer Portal route and webhook handlers |
| [Handle deliveries](/docs/integrate/webhooks/delivery) | Retries, timeouts and the delivery log |
| [Customer Portal](/docs/features/customer-portal/introduction) | Let customers manage subscriptions and invoices |
