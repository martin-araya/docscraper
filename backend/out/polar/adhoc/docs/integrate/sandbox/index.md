---
title: Sandbox environment - Polar
source_url: https://polar.sh/docs/integrate/sandbox
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:07.695067Z'
content_hash: 37ed22967569c63394791235a7eef549b430718f6a159a25bcfc79ac36264b20
breadcrumbs: []
parent: null
order: 1
license: null
---

Get started

# Sandbox environment <a id="page-title"></a>

Use Polar’s sandbox to build and test an integration without real money: sign up, test cards, and the sandbox API, SDK, CLI and MCP settings.
The **sandbox** is a separate Polar environment for building and testing. It has its own dashboard at [sandbox.polar.sh](https://sandbox.polar.sh/start), its own API at `https://sandbox-api.polar.sh`, and its own accounts, organizations, products, customers and access tokens. Nothing in it moves real money.
> [!NOTE]
> **Why a separate environment instead of a test mode?** As the Merchant of Record, Polar tracks every money movement. Keeping test data in a separate environment means it can never mix with live data. It also lets you create as many organizations as you need to test different setups.

## Get started <a id="get-started"></a>
Open [sandbox.polar.sh](https://sandbox.polar.sh/start), or select **Go to Sandbox** in the organization switcher of the dashboard. Create a user account and an organization there, separate from your production ones. Then follow the [quickstart](/docs/quickstart/overview).

## Test payments <a id="test-payments"></a>
The sandbox runs the full customer flow, including checkout. Pay with Stripe’s [test card numbers](https://docs.stripe.com/testing#cards). For a successful payment, use this card with any future expiration date and any CVC:

```text
4242 4242 4242
```

## API and SDK <a id="api-and-sdk"></a>
Send requests to `https://sandbox-api.polar.sh` instead of `https://api.polar.sh`, with an [access token](/docs/integrate/oat) created in the sandbox. Production tokens don’t work in the sandbox, and sandbox tokens don’t work in production.
The SDKs take an `environment` option:
TypeScript
Python
cURL

```javascript
import { createPolar } from "@polar-sh/sdk/2026-10";

const polar = createPolar({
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
curl https://sandbox-api.polar.sh/v1/products/ \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10"
```
See the [API reference](/docs/api-reference/current/introduction) for every endpoint.

## CLI <a id="cli"></a>
Sign in to the sandbox and choose a sandbox organization. Commands then talk to the sandbox:
Terminal

```bash
polar auth login --sandbox
polar auth org
```
The active organization decides the environment, and you can be signed in to sandbox and production at once. With an access token instead of a session, set `POLAR_ENVIRONMENT=sandbox`. See [CLI authentication](/docs/integrate/cli/authentication).

## MCP server <a id="mcp-server"></a>
Connect your agent to the sandbox server, `https://mcp.polar.sh/mcp/polar-sandbox`, next to the production one. Prompts that say “in my Polar sandbox” use it. See [MCP server](/docs/integrate/mcp).

## Limitations <a id="limitations"></a>
These apply only to the sandbox:

- Customer-facing emails, such as order confirmations and renewal reminders, are only delivered to members of your organization. Manage them in [**Settings → Members**](https://polar.sh/to/dashboard/settings/members). Sub-addressing aliases like `you+test@example.com` work.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Quickstart](/docs/quickstart/overview) | Build a full integration in the sandbox |
| [Access tokens](/docs/integrate/oat) | Create a token for the sandbox API |
| [Go live](/docs/quickstart/go-live) | Move your integration to production |
