---
title: Go live - Polar
source_url: https://polar.sh/docs/quickstart/go-live
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:14.577235Z'
content_hash: 78ba405e59df8d5f6ff38b8cafc525c71eeeb47a2064c78848ed7baa3ddfc92a
breadcrumbs: []
parent: null
order: 7
license: null
---

Quickstart

# Go live <a id="page-title"></a>

Move a working sandbox integration to production: create the production organization, catalog, access token and webhook endpoint, then pass the account review.
> [!NOTE]
> **Why now?** Production is a separate environment with its own organization, data and tokens. Nothing you built in the [sandbox](/docs/integrate/sandbox) carries over, and you can’t take payments until your account passes the [account review](/docs/merchant-of-record/account-reviews).
In this step you’ll set up the production organization and switch your application to it.

## Create the production organization <a id="create-the-production-organization"></a>
Sandbox and production are two separate environments, each with its own accounts. Sign up at [polar.sh/start](https://polar.sh/start) and create your production organization.

## Recreate your catalog <a id="recreate-your-catalog"></a>
Your production organization starts with an empty catalog. Set it up again, and expect every product, meter and benefit to get a new ID.

### With Pricing as Code Beta <a id="with-pricing-as-code-beta"></a>
A billing config doesn’t record which organization it belongs to, so the file you built in sandbox works for production as is. Switch to the production organization, turn Pricing as Code on and publish:

```bash
polar auth login --production
polar auth org
polar config init
polar config publish
```
Your code refers to the catalog by external ID, such as `pro` and `ai_tokens`, and those are the same in both organizations, so it needs no changes.
From then on, ship every pricing change from the same file to sandbox first, then to production once you’ve tested it. Pass `--org` to `polar config draft` and `polar config publish` to pick the organization, or publish from your deploy pipeline with [Run it in CI](/docs/integrate/cli/config#run-it-in-ci).
Discounts and Checkout Links aren’t part of a billing config. Recreate them under **Catalog → Discounts** and **Catalog → Checkout Links**.

### Without Pricing as Code <a id="without-pricing-as-code"></a>
Recreate the catalog in the production organization the way you created it in [step 2](/docs/quickstart/catalog), then set `POLAR_PRODUCT_ID` and `POLAR_METER_ID` in your production environment to the new IDs.

<!-- tab: CLI -->

```bash
polar auth login --production
polar auth org
polar products create --name "Pro" --recurring-interval month \
  --prices '[{ "amount_type": "fixed", "price_amount": 2000 }]'
```
<!-- tab: Prompt -->

```text
Recreate the products and meters from my Polar sandbox organization in my live Polar organization.
```

## Create a production access token <a id="create-a-production-access-token"></a>
Sandbox tokens don’t work in production. Create a new [access token](/docs/integrate/oat) in the production organization and store it in your production secrets, not in code.

<!-- tab: CLI -->

```bash
polar auth token | gh secret set POLAR_ACCESS_TOKEN
```

> [!NOTE]
> Not available from the MCP server.

## Point your client at production <a id="point-your-client-at-production"></a>
Drop `environment: "sandbox"`, or set it to `"production"`, and use `https://api.polar.sh`:
TypeScript
Python
cURL

```javascript
import { createPolar } from "@polar-sh/sdk/2026-10";

export const polar = createPolar({
  accessToken: process.env.POLAR_ACCESS_TOKEN!,
  environment: "production",
});
```

```python
import os

from polar.v2026_10 import Polar

polar = Polar(
    os.environ["POLAR_ACCESS_TOKEN"],
    environment="production",
)
```

```bash
curl https://api.polar.sh/v1/products/ \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10"
```
Keep the sandbox for development. An environment variable that selects `sandbox` or `production` per deployment works well.

## Add a webhook endpoint <a id="add-a-webhook-endpoint"></a>
`polar webhook listen` only forwards to your machine. In production, Polar delivers webhooks to a public URL. Add an endpoint for your handler, subscribe it to the events you handle, such as `customer.state_changed`, and set its secret as `POLAR_WEBHOOK_SECRET` in production.

<!-- tab: CLI -->

```bash
polar webhooks create_webhook_endpoint --url https://example.com/api/webhooks \
  --format raw --api-version 2026-10 --events customer.state_changed --fields id,secret
```
<!-- tab: Prompt -->

```text
Create a webhook endpoint for https://example.com/api/webhooks in my live Polar organization that sends customer.state_changed.
```
See [Webhook endpoints](/docs/integrate/webhooks/endpoints) for the options and [Delivery](/docs/integrate/webhooks/delivery) for retries.

## Submit your account for review <a id="submit-your-account-for-review"></a>
Your organization can’t accept payments until it passes the account review. Open **Finance → Account** in the production dashboard and complete the checklist:

- At least one product that isn’t archived
- A checkout setup: a Checkout Link that delivers something, or an access token (a webhook endpoint is recommended)
- Identity verification of the organization owner
- A payout account
- A product description, a public website and a verified support email
Then click **Submit for review**. See the [review checklist](/docs/merchant-of-record/review-checklist) for each item and common fixes, and [Account reviews](/docs/merchant-of-record/account-reviews) for what happens next.

> [!NOTE]
> Dashboard only. The account review isn’t available from the API, CLI or MCP server.

## Verify it works <a id="verify-it-works"></a>

- **Finance → Account** shows your account as submitted or approved.
- After approval, a real purchase through your production checkout creates an order under **Sales → Orders**, and your handler receives `customer.state_changed` from the production endpoint. Refund the purchase from the order if it was a test.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Review checklist](/docs/merchant-of-record/review-checklist) | Every item you need before you submit |
| [Account reviews](/docs/merchant-of-record/account-reviews) | How Polar reviews accounts, now and later |
| [Payout accounts](/docs/features/finance/accounts) | Connect the account Polar pays you into |
| [Webhook endpoints](/docs/integrate/webhooks/endpoints) | Production webhooks, formats and secrets |

## Next: Customer Portal <a id="_R_9d5dfehld74t9_"></a>
Let customers change plans, update payment methods and download invoices.
