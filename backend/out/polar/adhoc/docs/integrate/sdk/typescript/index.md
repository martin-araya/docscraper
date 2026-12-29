---
title: TypeScript SDK - Polar
source_url: https://polar.sh/docs/integrate/sdk/typescript
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:02.269934Z'
content_hash: 4a87452e6463e6d1cb51881756313234aa0e02f0cd454fc03be0f96e9e14571c
breadcrumbs: []
parent: null
order: 137
license: null
---

SDKs & Frameworks

# TypeScript SDK <a id="page-title"></a>

Install and configure @polar-sh/sdk: create a versioned client, switch between sandbox and production, page through lists, handle errors and batch usage events.
`@polar-sh/sdk` is the official TypeScript client for the Polar API. It requires Node.js 24 or later.
## Install <a id="install"></a>

<!-- tab: npm -->

```bash
npm install @polar-sh/sdk
```
<!-- tab: yarn -->

```bash
yarn add @polar-sh/sdk
```
<!-- tab: pnpm -->

```bash
pnpm add @polar-sh/sdk
```

## Create a client <a id="create-a-client"></a>
Create an [organization access token](/docs/integrate/oat) in **Settings → Access Tokens**, or run `polar auth token`, and store it in `POLAR_ACCESS_TOKEN`. Then make your first request:
index.ts

```javascript
import { createPolar } from "@polar-sh/sdk/2026-10";

const polar = createPolar({
  accessToken: process.env.POLAR_ACCESS_TOKEN!,
  environment: "sandbox",
});

const state = await polar.customers.getStateExternal("user_123");
console.log(state.active_subscriptions);
```
The import path pins the client to API version `2026-10`: its types and the `Polar-Version` header it sends. See [SDKs](/docs/integrate/sdk/introduction#api-versions).
Use the token on your server only. Never bundle it into browser code.

### Options <a id="options"></a>

| Option | Default | Description |
|---|---|---|
| `accessToken` | Required | An organization access token, or a user’s [OAuth 2.0](/docs/integrate/oauth2/introduction) access token |
| `environment` | `"production"` | `"sandbox"` calls `https://sandbox-api.polar.sh`. A token only works in the environment it was created in. |
| `timeout` | `5` | Request timeout in seconds. Override it per request with `{ timeout }` as the last argument. |
| `organizationId` | None | The organization to act on, for tokens that can access more than one |

## List resources <a id="list-resources"></a>
List methods return one page. `iterList` yields every item across pages:

```javascript
for await (const product of polar.products.iterList({ is_archived: false })) {
  console.log(product.name);
}
```

## Handle errors <a id="handle-errors"></a>
Every SDK error extends `PolarError`, exported from `@polar-sh/sdk`. Errors the API documents, such as `ResourceNotFound`, have their own classes under `errors`:

```javascript
import { PolarRateLimitError } from "@polar-sh/sdk";
import { errors } from "@polar-sh/sdk/2026-10";

try {
  await polar.customers.getStateExternal("user_123");
} catch (error) {
  if (error instanceof errors.ResourceNotFound) {
    // No customer with this external ID
  } else if (error instanceof PolarRateLimitError) {
    // Retry after error.retryAfter seconds
  } else {
    throw error;
  }
}
```

## Verify webhooks <a id="verify-webhooks"></a>
`webhooks.validateEvent` checks the signature and returns a typed event:

```javascript
import { webhooks } from "@polar-sh/sdk/2026-10";

const event = await webhooks.validateEvent(body, headers, process.env.POLAR_WEBHOOK_SECRET!);
```
See [Handle deliveries](/docs/integrate/webhooks/delivery) for a full handler.

## Send usage events <a id="send-usage-events"></a>
`polar.track` adds an event to the SDK’s queue and returns. The SDK sends queued events in batches in the background:

```javascript
await polar.track({
  name: "ai_usage",
  external_customer_id: "user_123",
  metadata: { total_tokens: 77 },
});
```
Call `await polar.flush()` before a serverless function returns, and `await polar.close()` when a server shuts down, so no queued events are lost. See [Send events](/docs/features/usage-based-billing/event-ingestion) for configuring the queue, duplicates and limits.

## Framework adapters <a id="framework-adapters"></a>
Adapters add checkout, Customer Portal and webhook routes in a few lines:

- [Better Auth](/docs/integrate/sdk/adapters/better-auth)
- [Next.js](/docs/integrate/sdk/adapters/nextjs)
- [Nuxt](/docs/integrate/sdk/adapters/nuxt)
- [TanStack Start](/docs/integrate/sdk/adapters/tanstack-start)
Adapters for other frameworks are deprecated. Use the SDK directly instead. The [`polar-integration` skill](https://github.com/polarsource/agent-toolkit/tree/main/skills/polar-integration) helps your coding agent integrate or migrate:

```bash
npx skills add https://github.com/polarsource/agent-toolkit --skill polar-integration
```

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Source on GitHub](https://github.com/polarsource/polar/tree/main/sdk/typescript) | The SDK’s code |
| [API reference](/docs/api-reference/current) | Every operation, with TypeScript samples |
| [Authentication](/docs/integrate/authentication) | Which token to use |
