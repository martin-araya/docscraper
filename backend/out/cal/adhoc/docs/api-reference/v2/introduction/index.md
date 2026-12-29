---
title: Introduction to API v2
source_url: https://cal.com/docs/api-reference/v2/introduction
tech: cal
version: adhoc
scraped_at: '2026-12-21T20:06:47.730129Z'
content_hash: 7ddaf259b14bba5bfcdc63ca6898f39583545b190d947e56da67abbbe74d7783
breadcrumbs: []
parent: null
order: 183
license: null
---

# Introduction to API v2

> Introduction to Cal.com API v2 endpoints

## Authentication

The Cal.com API has 3 authentication methods:

1. OAuth
2. API key
3. Platform (Deprecated)

### 1. Create an OAuth client and "Continue with Cal.com"

In order to be listed as an official partner and App in our App Store: cal.com/apps you need to create and get a verified OAuth client.

You can request it here: [https://cal.com/docs/api-reference/v2/oauth](https://cal.com/docs/api-reference/v2/oauth.md).

### 2. API key

While API keys can be created easily, bear in mind we almost always recommend using OAuth credentials, especially when building integrations or applications with Cal.com.

You can view and manage your API keys in your settings page under the security tab in Cal.com.

![](https://mintcdn.com/calcom/IkOoHLoQaXp2NlhX/images/i1600x899-DllqhV6w_3Vj_oxtjov.png?fit=max\&auto=format\&n=IkOoHLoQaXp2NlhX\&q=85\&s=388e2e4de928e29b7b65a699a46e96d8)

API Keys are under Settings > Security

Test mode secret keys have the prefix `cal_` and live mode secret keys have the prefix `cal_live_`.

Your API keys carry many privileges, so be sure to keep them secure! Do not share your secret API keys in publicly accessible areas such as GitHub, client-side code, and so forth.

Cal.com emails the key owner when a key is created, including when `POST /v2/api-keys/refresh` replaces an existing key. If a key has an expiration date, Cal.com sends the owner reminders about 7 days and 1 day before it expires. These emails link to your API key settings, never include the secret, and can't be turned off. If you don't recognize a key, delete it and change your password.

An API key with an expiration date remains valid through its exact expiration time (`expiresAt`). After that time, requests using the key return `401 Unauthorized`, including `POST /v2/api-keys/refresh`.

Authentication to the API is performed via the Authorization header. For example, the request would go something like:

```
'Authorization': 'Bearer YOUR_API_KEY'
```

in your request header.

All API requests must be made over HTTPS. Calls made over plain HTTP will fail. API requests without authentication will also fail.

## Teams endpoints

Teams customers have all the endpoints except the ones prefixed with "Platform" and "Orgs".

## Organizations endpoints

Organizations customers have all the endpoints except the ones prefixed with "Platform" and "Teams" and "Orgs / Orgs" because
children organizations are only allowed in the platform plan right now.

## Rate limits

There are three authentication methods for the API, and each of them has the following rate limits:

1. API Key - 120 requests per minute. This can be increased to a reasonable amount, such as 200 requests per minute. If you require a higher rate limit, such as 800 requests per minute, it is possible, but it may involve extra charges. To request this, please contact support.

If no authentication method is provided, the default rate limit is 120 requests per minute.

API v2 counts requests based on the credentials you send:

* **Platform OAuth client credentials:** On endpoints that accept them, requests count toward the client's rate limit only when you send both the client ID (`x-cal-client-id` or the client ID in the endpoint path) and its matching `x-cal-secret-key`. These credentials take precedence over an `Authorization` bearer token.
* **API keys and access tokens:** When the request uses an `Authorization` bearer token, requests are counted per API key or per access token, respectively. A bearer token that API v2 does not recognize, or an access token that has expired, does not get a separate rate limit: those requests are counted per IP address.
* **Incomplete or missing credentials:** A client ID or secret on its own does not get a separate rate limit. If you send a bearer token, requests are counted per API key or access token. Otherwise, requests are counted per IP address, as they are when you send no credentials.
* **Mismatched client credentials:** If the endpoint accepts client credentials and you send a client ID and secret that don't match, requests are counted per IP address, even if you also send a bearer token.

## Deprecated & Maintenance for existing users only

> [!WARNING]
>
> Managed users and Platform OAuth clients (which use `x-cal-client-id` and `x-cal-secret-key`) belong to the deprecated Platform product, now [coss.com Scheduling](https://coss.com/products/scheduling). Use coss.com Scheduling to build scheduling into your own product for your own users. The Cal.com App Store integration uses a separate [“Continue with Cal.com” OAuth client](#1-create-an-oauth-client-and-%E2%80%9Ccontinue-with-cal-com%E2%80%9D) to connect a user’s Cal.com account and is still supported.

As of 15th December 2025, we're currently undergoing a restructuring of our "Platform"-offering. Until further we continue to provide enterprise support for existing customers but no longer offer new signups for any "Platform" plan.

### 2. Platform OAuth client credentials

You need to use OAuth credentials when:

1. Managing managed users [API reference](https://cal.com/docs/api-reference/v2/deprecated:-platform-managed-users/create-a-managed-user.md)
2. Creating OAuth client webhooks [API reference](https://cal.com/docs/api-reference/v2/deprecated:-platform-webhooks/create-a-webhook.md)
3. Refreshing tokens of a managed user [API reference](https://cal.com/docs/api-reference/v2/deprecated:-platform-managed-users/refresh-managed-user-tokens.md)
4. Teams related endpoints: Managing organization teams [API reference](https://cal.com/docs/api-reference/v2/orgs-teams/create-a-team.md), adding managed users as members to teams [API reference](https://cal.com/docs/api-reference/v2/orgs-teams-memberships/create-a-membership.md), creating team event types [API reference](https://cal.com/docs/api-reference/v2/organization-event-types/create-an-organization-team-event-type.md).

OAuth credentials can be accessed in the platform dashboard [https://app.cal.com/settings/platform](https://app.cal.com/settings/platform) after you have created an OAuth client. Each one has an ID and secret. You then need to pass them as request headers:

1. `x-cal-client-id` - ID of the OAuth client.
2. `x-cal-secret-key` - secret of the OAuth client.

### 3. Platform Managed user access token

After you create a managed user you will receive its access and refresh tokens. The response also includes managed user's id, so we recommend you to add new properties to your users table calAccessToken, calRefreshToken and calManagedUserId to store this information.

You need to use access token when managing managed user's:

1. Schedules [API reference](https://cal.com/docs/api-reference/v2/schedules/create-a-schedule.md)
2. Event types [API reference](https://cal.com/docs/api-reference/v2/event-types/create-an-event-type.md)
3. Bookings - some endpoints like creating a booking is public, but some like getting all managed user's bookings require managed user's access token [API reference](https://cal.com/docs/api-reference/v2/bookings/get-all-bookings.md)

It is passed as an authorization bearer request header Authorization: Bearer \<access-token>.

Validity period: access tokens are valid for 60 minutes and refresh tokens for 1 year, and tokens can be refreshed using the refresh endpoint [API reference](https://cal.com/docs/api-reference/v2/oauth2/exchange-authorization-code-or-refresh-token-for-tokens.md). After refreshing you will receive the new access and refresh tokens that you have to store in your database.

Recovering tokens: if you ever lose managed user's access or refresh tokens, you can force refresh them using the OAuth client credentials and store them in your database [API reference](https://cal.com/docs/api-reference/v2/deprecated:-platform-managed-users/force-refresh-tokens.md).

## Platform endpoints

Platform customers have the following endpoints available:

1. Endpoints prefixed with "Platform".
2. Endpoints with no prefix e.g "Bookings", "Event Types".
3. If you are at least on the ESSENTIALS plan, then all endpoints prefixed with "Orgs" except "Orgs / Attributes", "Orgs / Attributes / Options" and "Orgs / Teams / Routing forms / Responses".
