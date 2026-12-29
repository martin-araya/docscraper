---
title: Create an OAuth 2.0 client - Polar
source_url: https://polar.sh/docs/integrate/oauth2/setup
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:19.366322Z'
content_hash: 0a4364ac5ed8105f48d63413b92fa70128ab2f4293493eb0fddfbf85b1d71ea1
breadcrumbs: []
parent: null
order: 359
license: null
---

OAuth 2.0

# Create an OAuth 2.0 client <a id="page-title"></a>

Register an OAuth 2.0 client in Polar to get the Client ID and Client Secret your app needs before it can connect users.
An **OAuth 2.0 client** identifies your app to Polar and to the users who connect it. Create one before you [connect users](/docs/integrate/oauth2/connect).
Clients belong to your user account, not to an organization. Create a separate client in the [sandbox](/docs/integrate/sandbox) for development.
## Create a client <a id="create-a-client"></a>

- Open [**Account Settings → OAuth Apps**](https://polar.sh/dashboard/account/developer)
- Click **Create OAuth App**
- Fill in the fields below
- Click **Create**

| Field | Description |
|---|---|
| **Application Name** | Shown to users on the consent screen. |
| **Client Type** | **Confidential Client** for apps with a server that can keep a secret. **Public Client** for single-page, mobile and desktop apps. See [Public clients](/docs/integrate/oauth2/connect#public-clients). |
| **Redirect URIs** | Where Polar sends users after they approve access. Must use `https://`, except on `localhost`, so `http://localhost` works during development. |
| **Scopes** | The scopes your app may request. Select only the ones it needs. |
| **Homepage URL** | Your app’s URL, shown on the consent screen. |
| **Terms of Service**, **Privacy Policy** | Optional links, shown on the consent screen. |

> [!NOTE]
> Dashboard or API only. Not available from the CLI or MCP server.
You can also register clients from code with [Create Client](/docs/api-reference/current/oauth2/create-client), which follows the OAuth 2.0 Dynamic Client Registration standard.

## Store the credentials <a id="store-the-credentials"></a>
After you create the client, Polar shows its **Client ID** (`polar_ci_…`) and **Client Secret** (`polar_cs_…`).
To find them later, open the app in **Account Settings → OAuth Apps** and click **Reveal client secret**. The same page lets you edit the client’s fields or delete it.

> [!NOTE]
> The Client Secret lets anyone request tokens as your app. Keep it on your server, never in a browser or mobile app, and never commit it. A public client has no secret to protect, which is why it must use PKCE.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Connect users](/docs/integrate/oauth2/connect) | Authorize users and exchange codes for tokens |
| [OAuth 2.0 overview](/docs/integrate/oauth2/introduction) | When to use OAuth 2.0 instead of an access token |
