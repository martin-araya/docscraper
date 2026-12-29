---
title: Quickstart - Polar
source_url: https://polar.sh/docs/quickstart/overview
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:18.735487Z'
content_hash: 3e830e934ddbe3ff4a1a78a3e25d8949eee5f9c7a19e4fc3957dca255ad11979
breadcrumbs: []
parent: null
order: 2
license: null
---

Quickstart

# Quickstart <a id="page-title"></a>

Track usage, sell a usage-based plan, and keep your application in sync with Polar.
In this quickstart you’ll build a complete usage-based billing integration. You’ll follow the same path as data through Polar: usage first, then pricing, then customers buying and your application reacting.
## What you’ll build <a id="what-you’ll-build"></a>

- Usage events flowing from your application into a meter
- A subscription product with a base fee, metered usage and included credits
- A checkout that links each purchase to the user in your application
- A webhook handler that keeps your application in sync with each customer’s access

## Prerequisites <a id="prerequisites"></a>

- **A sandbox organization.** Sign up at [sandbox.polar.sh](https://sandbox.polar.sh/start). The [sandbox](/docs/integrate/sandbox) is fully isolated from production, so nothing here moves real money.
- **An organization access token** from the sandbox, created under **Settings → Access Tokens**. See [Organization access tokens](/docs/integrate/oat).
- **The [TypeScript SDK](/docs/integrate/sdk/typescript), the [Python SDK](/docs/integrate/sdk/python) or any HTTP client.** Every example has a tab for each.
TypeScript
Python
cURL

```bash
npm install @polar-sh/sdk
```

```bash
pip install polar-sdk
```

```text
# Requires jq to read IDs from responses
export POLAR_ACCESS_TOKEN="polar_oat_..."
```
Every example uses this client:
TypeScript
Python
cURL

```javascript
import { createPolar } from "@polar-sh/sdk/2026-10";

export const polar = createPolar({
  accessToken: process.env.POLAR_ACCESS_TOKEN!,
  environment: "sandbox",
});
```

```python
import os

from polar.v2026_10 import Polar

polar = Polar(
    os.environ["POLAR_ACCESS_TOKEN"],
    environment="sandbox",
)
```

```bash
# Every request goes to the sandbox API, pinned to API version 2026-10
curl https://sandbox-api.polar.sh/v1/... \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10"
```

> [!NOTE]
> Prefer to let your agent do it? Run `polar agent setup` to connect Claude Code, Codex or Cursor to Polar, then ask it to follow this quickstart. See [MCP](/docs/integrate/mcp).

> [!NOTE]
> **Use your own user IDs.** Every Polar customer can carry an `external_id`, set to the user’s ID in your application. The quickstart uses `user_123` this way throughout, so you never store Polar’s customer IDs or map them back to your users. See [External IDs](/docs/integrate/external-ids).

## The path <a id="the-path"></a>
1

Track usage
Send events from your application and aggregate them with a meter. Start here, even before you’ve decided on pricing.
[Track usage →](/docs/quickstart/track-usage)
2
Set up your catalog
Create a product that bills a base fee and metered usage, and includes credits.
[Set up your catalog →](/docs/quickstart/catalog)
3
Integrate checkout & customers
Link Polar customers to your users and send them to checkout.
[Integrate checkout →](/docs/quickstart/checkout)
4
Sync customer state
Listen to webhooks and read the customer state to grant access in your application.
[Sync customer state →](/docs/quickstart/webhooks)
## Why usage comes first <a id="why-usage-comes-first"></a>
Events are raw facts about what customers do in your product. Polar stores every event and computes usage from them when you ask, so:

- You can start sending events **before** you’ve settled on pricing, and decide later what to charge for, if anything.
- Events sent with your own user ID are linked to the customer as soon as a customer with that external ID exists, even if the events came first.
- New meters work on events you’ve already sent, so you see real usage the moment you create them.
The sooner events flow, the more real data you have when you set your prices.

## Manage your Pricing as Code Beta <a id="manage-your-pricing-as-code-beta"></a>
Every step that creates part of your catalog has a **Pricing as Code** tab. We recommend it: your meters, benefits and products live in a billing config in your repository, change through a pull request and ship as a new catalog version, while existing customers keep the version they bought. See [Pricing as Code](/docs/features/pricing-as-code/overview).
With Pricing as Code, your code refers to products, benefits and meters by external ID, such as `pro` or `ai_tokens`, and never by Polar ID, which changes when you publish a new version. Looking them up by external ID needs API version `2027-01`, so the checkout and customer state steps show a `2027-01` example for it.
Read [Before you adopt](/docs/features/pricing-as-code/overview#before-you-adopt) first. The config becomes the only way to change your catalog, it can’t be turned off once a publish has replaced your live catalog, and some benefit types and prices aren’t supported yet.

## Start with usage <a id="_R_5d5dfehld74t9_"></a>
Send your first event and create a meter.
