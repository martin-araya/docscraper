---
title: OAuth 2.0 - Polar
source_url: https://polar.sh/docs/integrate/oauth2/introduction
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:31.228656Z'
content_hash: 0cac5b56c0130db3463a5dffcf6bf06c09eff0297cece0b3d6ea3f004d41ef26
breadcrumbs: []
parent: null
order: 358
license: null
---

OAuth 2.0

# OAuth 2.0 <a id="page-title"></a>

Decide whether you need OAuth 2.0: read when you build an app or service that calls the Polar API on behalf of other Polar users.
Polar is an **OpenID Connect** provider. OpenID Connect is a standard layer on top of OAuth 2.0: a Polar user signs in to your app, approves the scopes you ask for, and your app gets an access token to call the Polar API on their behalf.
**Do you need it?** Only if you build an app or service for other Polar users, such as an analytics tool or an integration that manages their products. To integrate Polar into your own product, use an [organization access token](/docs/integrate/oat) instead. It’s one token, with no sign-in flow.
## How it works <a id="how-it-works"></a>

1. [Create an OAuth 2.0 client](/docs/integrate/oauth2/setup) to get a Client ID and Client Secret.
2. [Connect users](/docs/integrate/oauth2/connect): redirect them to Polar, exchange the returned code for tokens, and call the API.

## Discovery <a id="discovery"></a>
The discovery endpoint describes Polar’s OpenID Connect server, so compatible client libraries can configure themselves:

| Environment | Discovery URL |
|---|---|
| Production | [`https://api.polar.sh/.well-known/openid-configuration`](https://api.polar.sh/.well-known/openid-configuration) |
| Sandbox | [`https://sandbox-api.polar.sh/.well-known/openid-configuration`](https://sandbox-api.polar.sh/.well-known/openid-configuration) |
Clients, users and tokens are separate per environment. Build against the [sandbox](/docs/integrate/sandbox) first.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Create a client](/docs/integrate/oauth2/setup) | Register your app and get its credentials |
| [Connect users](/docs/integrate/oauth2/connect) | Authorize, exchange the code and refresh tokens |
| [Authentication](/docs/integrate/authentication) | Compare OAuth 2.0 with organization access tokens |
