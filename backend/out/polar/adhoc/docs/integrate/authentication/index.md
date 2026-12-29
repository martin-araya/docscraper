---
title: Authentication - Polar
source_url: https://polar.sh/docs/integrate/authentication
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:27.861370Z'
content_hash: 3738b684e4385c375bfaaa977a2274213fc3bb8238622cdbe0dbd59c2b530813
breadcrumbs: []
parent: null
order: 132
license: null
---

Get Started

# Authentication <a id="page-title"></a>

Choose how to authenticate Polar API requests: an organization access token for your own integration, or OAuth 2.0 to act for other Polar users.
Every Polar API request carries a bearer token in the `Authorization` header. Which token you use depends on whose data you’re acting on.
| Token | Prefix | Use it when |
|---|---|---|
| [Organization access token](/docs/integrate/oat) (OAT) | `polar_oat_` | Your server, scripts or CI call the API for your own organization. Use this in almost every integration. |
| [OAuth 2.0 access token](/docs/integrate/oauth2/introduction) | `polar_at_u_` | You build an app or service that acts on behalf of other Polar users. |
| [Customer session token](/docs/features/customer-portal/custom-portal) | `polar_cst_` | One of your customers calls the Customer Portal API from your app. |

> [!NOTE]
> A token can act on your organization’s data within its scopes. Keep tokens on your server or in a secret store. Never put them in client-side code or commit them.

## Send a token <a id="send-a-token"></a>
Pass the token as a bearer token. The SDKs do this for you:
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

polar = Polar(os.environ["POLAR_ACCESS_TOKEN"], environment="sandbox")
```

```bash
curl https://sandbox-api.polar.sh/v1/products/ \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10"
```
Tokens belong to one environment. A sandbox token only works against `https://sandbox-api.polar.sh`, and a production token only against `https://api.polar.sh`. See [Sandbox](/docs/integrate/sandbox).
Create an organization access token under **Settings → Access Tokens** in the dashboard, or from the terminal with `polar auth token`. See [Access tokens](/docs/integrate/oat#create-a-token).

## Leaked tokens <a id="leaked-tokens"></a>
Polar is part of the [GitHub Secret Scanning Program](https://docs.github.com/en/code-security/secret-scanning/about-secret-scanning). When GitHub finds a Polar token in a public repository or discussion, Polar is notified and revokes the token immediately.
If you received an email about a leaked token, that’s what happened. The email says which token leaked and where it was found. Create a new token, update your application and check the source of the leak. The [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) covers good practices for storing secrets.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Access tokens](/docs/integrate/oat) | Create, scope and revoke organization access tokens |
| [OAuth 2.0](/docs/integrate/oauth2/introduction) | Act on behalf of other Polar users |
| [Sandbox](/docs/integrate/sandbox) | Build and test without real money |
| [CLI authentication](/docs/integrate/cli/authentication) | Log in the Polar CLI and use it in CI |
