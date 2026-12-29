---
title: Access tokens - Polar
source_url: https://polar.sh/docs/integrate/oat
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:35.786850Z'
content_hash: 070659cbbb5446a8cb7844b004005ba54016f306fdacc19f33926afadd746484
breadcrumbs: []
parent: null
order: 133
license: null
---

Get Started

# Access tokens <a id="page-title"></a>

Create, scope, store and revoke an organization access token so your server, scripts or CI can call the Polar API.
An **organization access token** (OAT) lets your server call the Polar API for **one** organization. Tokens start with `polar_oat_` and carry the scopes you choose when you create them.
> [!NOTE]
> Anyone with a token can act on behalf of your organization within its scopes. Keep tokens on your server or in a secret store. Never put them in client-side code or commit them.
A token belongs to one environment. Create it in the [sandbox](/docs/integrate/sandbox) for `https://sandbox-api.polar.sh`, and again in production for `https://api.polar.sh`.

## Create a token <a id="create-a-token"></a>

<!-- tab: CLI -->

```bash
echo "POLAR_ACCESS_TOKEN=$(polar auth token)" >> .env.local
```

> [!NOTE]
> Not available from the MCP server.

## Use a token <a id="use-a-token"></a>
Send it as a bearer token:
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
Because a token belongs to one organization, you don’t pass an organization ID when you create resources with it.
The same token works for the [Polar CLI](/docs/integrate/cli/authentication#ci-and-headless-use) in CI (`POLAR_ACCESS_TOKEN`) and for [headless MCP clients](/docs/integrate/mcp#headless-agents-and-ci).

## Scopes <a id="scopes"></a>
Give each token only the scopes it needs. Scopes come in `read` and `write` pairs per resource, such as `products:read` and `products:write`. A request outside the token’s scopes fails with `403`.
You can change a token’s name and scopes later from **Settings → Access Tokens**.

## Revoke or replace a token <a id="revoke-or-replace-a-token"></a>
To revoke a token, open **Settings → Access Tokens** and click **Revoke** next to it. Requests with it fail right away.
Tokens can’t be rotated in place. To replace one, create a new token, deploy it, then revoke the old one.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Sandbox](/docs/integrate/sandbox) | Test with a sandbox token before production |
| [CLI authentication](/docs/integrate/cli/authentication) | Sessions, `polar auth token` and CI |
| [API reference](/docs/api-reference/current/introduction) | Every endpoint and the scope it needs |
