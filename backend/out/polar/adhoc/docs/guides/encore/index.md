---
title: Integrate Polar with Encore - Polar
source_url: https://polar.sh/docs/guides/encore
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:09.804522Z'
content_hash: c9268f092923ff062ce1ca1d53af9adad95fe3b9f5bd07799275989ace95a466
breadcrumbs: []
parent: null
order: 145
license: null
---

Framework Guides

# Integrate Polar with Encore <a id="page-title"></a>

Follow a step-by-step Encore.ts integration: Polar secrets, an API client, a checkout endpoint and a verified webhook handler, tested locally.
[Encore](https://encore.dev) is an open source backend framework for TypeScript with built-in infrastructure automation and observability. When you define services, databases, and APIs in code, Encore automatically provisions and manages the underlying infrastructure, both locally and in the cloud.
Because Encore defines infrastructure in code and traces every request, a coding agent can read your Polar integration and inspect the trace of a checkout or webhook to debug it.
This guide adds a checkout endpoint and a webhook handler to an Encore app, using the [TypeScript SDK](/docs/integrate/sdk/typescript) and API version `2026-10`. Build against the [sandbox](/docs/integrate/sandbox) first. Nothing there moves real money.
## Install the SDK <a id="install-the-sdk"></a>
Terminal

```bash
npm install @polar-sh/sdk
```

## Set the secrets <a id="set-the-secrets"></a>
Encore manages secrets the same way locally and in the cloud.

### Access token and environment <a id="access-token-and-environment"></a>
Create an [organization access token](/docs/integrate/oat) in your sandbox organization’s **Settings → Access Tokens**, or run `polar auth token`. Add it to Encore, along with `POLAR_MODE` set to `sandbox`:
Terminal

```bash
encore secret set --type local POLAR_ACCESS_TOKEN
encore secret set --type local POLAR_MODE
```
You’ll add `POLAR_WEBHOOK_SECRET` in [Receive webhooks](#receive-webhooks). When you deploy to Encore Cloud, set production secrets in its dashboard or your CI pipeline.

## Create an API client <a id="create-an-api-client"></a>
Create the client with `createPolar`, reading the token and environment from Encore’s secrets:
payments/polar.ts

```javascript
import { createPolar } from "@polar-sh/sdk/2026-10";
import { secret } from "encore.dev/config";

const POLAR_MODE = secret("POLAR_MODE");
const POLAR_ACCESS_TOKEN = secret("POLAR_ACCESS_TOKEN");

export const polar = createPolar({
  accessToken: POLAR_ACCESS_TOKEN(),
  environment: POLAR_MODE() as "sandbox" | "production",
});
```
Set `POLAR_MODE` to `production`, with a production token, when you go live.

## Add a checkout endpoint <a id="add-a-checkout-endpoint"></a>
This endpoint creates a Checkout Session and redirects the customer to it:
payments/payments.ts

```javascript
import { api, APIError } from "encore.dev/api";
import { polar } from "./polar";

export const checkout = api.raw(
  { expose: true, path: "/checkout", method: "GET" },
  async (req, resp) => {
    const url = new URL(req.url!, `http://${req.headers.host}`);
    const productId = url.searchParams.get("product");

    if (!productId) {
      resp.writeHead(400);
      resp.end("Missing product query parameter");
      return;
    }

    try {
      const result = await polar.checkouts.create({
        products: [productId],
        success_url: "https://your-app.com/confirmation?checkout_id={CHECKOUT_ID}",
      });

      resp.writeHead(302, { Location: result.url });
      resp.end();
    } catch (error) {
      console.error("[Polar] Checkout error:", error);
      resp.writeHead(500);
      resp.end("Failed to create checkout session");
    }
  }
);
```
Visit `/checkout?product=<product_id>` to start a checkout. To link the customer to your user, also pass `external_customer_id` to `checkouts.create`.

## Receive webhooks <a id="receive-webhooks"></a>
Webhooks keep your app in sync with checkouts, orders and subscriptions.

### Forward webhooks locally <a id="forward-webhooks-locally"></a>
The [Polar CLI](/docs/integrate/cli/webhooks) forwards your sandbox organization’s webhooks to your Encore app:
Terminal

```bash
polar auth login --sandbox
polar webhook listen http://localhost:4000/webhooks/polar
```
Set the secret it prints as `POLAR_WEBHOOK_SECRET`:
Terminal

```bash
encore secret set --type local POLAR_WEBHOOK_SECRET
```
When you deploy, [create a webhook endpoint](/docs/integrate/webhooks/endpoints) in **Settings → Webhooks** for `https://<your-domain>/webhooks/polar` and set that endpoint’s secret in Encore Cloud.

### Add the webhook handler <a id="add-the-webhook-handler"></a>
Use `api.raw()` so the handler gets the raw request body, which signature verification needs. `webhooks.validateEvent` verifies the signature and returns a typed event:
payments/webhooks.ts

```javascript
import { api } from "encore.dev/api";
import { secret } from "encore.dev/config";
import { webhooks } from "@polar-sh/sdk/2026-10";

const POLAR_WEBHOOK_SECRET = secret("POLAR_WEBHOOK_SECRET");

export const polarWebhooks = api.raw(
  { expose: true, path: "/webhooks/polar", method: "POST" },
  async (req, resp) => {
    const chunks: Buffer[] = [];
    for await (const chunk of req) {
      chunks.push(chunk);
    }
    const body = Buffer.concat(chunks).toString("utf-8");

    const headers: Record<string, string> = {};
    for (const [key, value] of Object.entries(req.headers)) {
      headers[key] = Array.isArray(value) ? value[0] : (value ?? "");
    }

    let event: webhooks.WebhookPayload;
    try {
      event = await webhooks.validateEvent(body, headers, POLAR_WEBHOOK_SECRET());
    } catch (error) {
      if (error instanceof webhooks.PolarWebhookVerificationError) {
        resp.writeHead(403);
        resp.end();
        return;
      }
      if (error instanceof webhooks.PolarWebhookUnknownTypeError) {
        resp.writeHead(202);
        resp.end();
        return;
      }
      throw error;
    }

    switch (event.type) {
      case "order.paid":
        console.log("[Polar] Order paid:", event.data.id);
        break;
      case "customer.state_changed":
        console.log("[Polar] Customer state changed:", event.data.id);
        break;
    }

    resp.writeHead(202);
    resp.end();
  }
);
```
See [Handle deliveries](/docs/integrate/webhooks/delivery) for retries and timeouts, and [Webhook events](/docs/integrate/webhooks/events) for every event type.

## Run it locally <a id="run-it-locally"></a>
Start your Encore app:
Terminal

```text
encore run
```
Encore’s local development dashboard at `localhost:9400` lets you:

- View traces for every request, including checkout redirects and webhook deliveries
- Inspect API calls between services
- Query local databases
- View logs and errors as they happen

## Deploy to production <a id="deploy-to-production"></a>
Deploy to Encore Cloud or your own cloud account:
Terminal

```bash
git push encore
```
Encore provisions the infrastructure your app needs. Then:

1. Set production secrets in the Encore Cloud dashboard, with `POLAR_MODE` set to `production`
2. Create a webhook endpoint in your production organization for your production domain
3. Update `success_url` to your production URL
