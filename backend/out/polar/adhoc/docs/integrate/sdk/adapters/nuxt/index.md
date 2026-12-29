---
title: Nuxt - Polar
source_url: https://polar.sh/docs/integrate/sdk/adapters/nuxt
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:08.795915Z'
content_hash: d245266e39ac80929e2a651a40a188338515ca715b73250f5e612967a2f20331
breadcrumbs: []
parent: null
order: 143
license: null
---

Framework Adapters

# Nuxt <a id="page-title"></a>

Add checkout, Customer Portal and verified webhook routes to a Nuxt app with the @polar-sh/nuxt module, including every checkout query parameter.
## Prerequisites <a id="prerequisites"></a>

- **A Polar account and organization.** Sign up at [polar.sh](https://polar.sh/signup), or test first in the [sandbox](/docs/integrate/sandbox). A coding agent can sign up on its own by following [`polar.sh/auth.md`](https://polar.sh/auth.md) and hand the organization to you with a claim code. See [Agent signup](/docs/agents/signup).
- **An Organization Access Token** that the adapter uses to call the Polar API. Create one under **Settings → Access Tokens**, or run `polar auth token` to create one for the active organization and print it. See [Organization Access Tokens](/docs/integrate/oat) and [CLI authentication](/docs/integrate/cli/authentication#create-an-access-token-for-your-app).
Install the [Polar CLI](/docs/integrate/cli/introduction) and connect your coding agent. It’s optional but recommended: `polar agent setup` installs the Polar plugin, MCP server and skills for Claude Code, Codex and Cursor. See [Skills and plugins](/docs/agents/skills-and-plugins).
Terminal

```bash
curl -fsSL https://polar.sh/install.sh | bash
polar agent setup
```

## Installation <a id="installation"></a>
Install the adapter:

<!-- tab: npm -->

```bash
npm install zod @polar-sh/nuxt
```
<!-- tab: yarn -->

```bash
yarn add zod @polar-sh/nuxt
```
<!-- tab: pnpm -->

```bash
pnpm add zod @polar-sh/nuxt
```
<!-- tab: bun -->

```bash
bun add zod @polar-sh/nuxt
```
The module requires Nuxt 4 and Node.js 24 or later.

### Register the module <a id="register-the-module"></a>
Add the module to your `nuxt.config.ts`, along with the runtime config the handlers below read from:

```bash
export default defineNuxtConfig({
  modules: ["@polar-sh/nuxt"],
  runtimeConfig: {
    private: {
      polarAccessToken: "", // NUXT_PRIVATE_POLAR_ACCESS_TOKEN
      polarServer: "", // NUXT_PRIVATE_POLAR_SERVER - "sandbox" or "production"
      polarCheckoutSuccessUrl: "", // NUXT_PRIVATE_POLAR_CHECKOUT_SUCCESS_URL
      polarWebhookSecret: "", // NUXT_PRIVATE_POLAR_WEBHOOK_SECRET
    },
  },
});
```
The module auto-imports `Checkout`, `CustomerPortal` and `Webhooks` in your `server/` code.

## Checkout <a id="checkout"></a>
Create a checkout route. It creates a Checkout Session from the query parameters and redirects the customer to it.
server/routes/api/checkout.get.ts

```bash
export default defineEventHandler((event) => {
  const {
    private: { polarAccessToken, polarCheckoutSuccessUrl, polarServer },
  } = useRuntimeConfig();

  const checkoutHandler = Checkout({
    accessToken: polarAccessToken,
    successUrl: polarCheckoutSuccessUrl,
    returnUrl: "https://myapp.com", // An optional URL which renders a back-button in the Checkout
    environment: polarServer as "sandbox" | "production",
    theme: "dark", // Enforces the theme - System-preferred theme will be set if left omitted
  });

  return checkoutHandler(event);
});
```
`successUrl` and `returnUrl` must be absolute URLs. The handler appends `checkout_id={CHECKOUT_ID}` to `successUrl`; pass `includeCheckoutId: false` to turn this off.

### Query parameters <a id="query-parameters"></a>
The route accepts these query parameters:

- products `?products=123` - Separate multiple products with commas: `?products=123,456`
- customer\_id (optional) `?products=123&customer_id=xxx`
- external\_customer\_id (optional) `?products=123&external_customer_id=xxx`
- customer\_email (optional) `?products=123&customer_email=janedoe@gmail.com`
- customer\_name (optional) `?products=123&customer_name=Jane`
- customer\_billing\_address (optional) `URL-Encoded JSON string`
- customer\_tax\_id (optional) `?products=123&customer_tax_id=xxx`
- customer\_ip\_address (optional) `?products=123&customer_ip_address=xxx`
- customer\_metadata (optional) `URL-Encoded JSON string`
- allow\_discount\_codes (optional) `?products=123&allow_discount_codes=false`
- discount\_id (optional) `?products=123&discount_id=xxx`
- discount\_code (optional) `?products=123&discount_code=SAVE20` - Applied before redirecting. `discount_id` takes precedence when both are supplied.
- seats (optional) `?products=123&seats=5` - Number of seats for seat-based products
- metadata (optional) `URL-Encoded JSON string`
The handler returns `400` when the query params are invalid, for example when `products` is missing, and `500` when the checkout can’t be created.

## Customer Portal <a id="customer-portal"></a>
Create a route that signs the customer in to the Customer Portal, where they can view orders and manage subscriptions.
server/routes/api/portal.get.ts

```bash
export default defineEventHandler((event) => {
  const {
    private: { polarAccessToken, polarServer },
  } = useRuntimeConfig();

  const customerPortalHandler = CustomerPortal({
    accessToken: polarAccessToken,
    returnUrl: "https://myapp.com", // An optional URL which renders a back-button in the Customer Portal
    environment: polarServer as "sandbox" | "production",
    getCustomerId: (event) => {
      // Use your own logic to get the Polar customer ID - from a database, session, etc.
      return Promise.resolve("9d89909b-216d-475e-8005-053dba7cff07");
    },
  });

  return customerPortalHandler(event);
});
```
`getCustomerId` must resolve to a Polar customer ID. The handler returns `400` when it resolves to an empty value.

## Webhooks <a id="webhooks"></a>
The webhook handler verifies the signature of each request with your webhook secret, then calls your handlers. Copy the secret from the endpoint in **Settings → Webhooks**. It acknowledges the request for you. Test it locally with `polar webhook listen`. See [Webhooks on your machine](/docs/integrate/cli/webhooks).
server/routes/webhook/polar.post.ts

```bash
export default defineEventHandler((event) => {
  const {
    private: { polarWebhookSecret },
  } = useRuntimeConfig();

  const webhooksHandler = Webhooks({
    webhookSecret: polarWebhookSecret,
    onPayload: async (payload) => {
      // Handle the payload
      // No need to return an acknowledge response
    },
  });

  return webhooksHandler(event);
});
```

### Payload handlers <a id="payload-handlers"></a>
The webhook handler also takes one handler per event type.
Every handler is an `async` function that receives the full webhook payload (`{ type, timestamp, data }`). Fields use the SDK’s snake\_case names, for example `payload.data.customer_id`.

- `onPayload` - Called for every incoming webhook event, in addition to the matching handler below
- `onCheckoutCreated` - Triggered when a checkout is created
- `onCheckoutExpired` - Triggered when a checkout expires
- `onCheckoutUpdated` - Triggered when a checkout is updated
- `onOrderCreated` - Triggered when an order is created
- `onOrderUpdated` - Triggered when an order is updated
- `onOrderPaid` - Triggered when an order is paid
- `onOrderRefunded` - Triggered when an order is refunded
- `onRefundCreated` - Triggered when a refund is created
- `onRefundUpdated` - Triggered when a refund is updated
- `onSubscriptionCreated` - Triggered when a subscription is created
- `onSubscriptionUpdated` - Triggered when a subscription is updated
- `onSubscriptionActive` - Triggered when a subscription becomes active
- `onSubscriptionCanceled` - Triggered when a subscription is canceled
- `onSubscriptionCycled` - Triggered when a subscription enters a new billing period
- `onSubscriptionPastDue` - Triggered when a subscription payment fails and it becomes past due
- `onSubscriptionPaused` - Triggered when a subscription is paused
- `onSubscriptionResumed` - Triggered when a paused subscription is resumed
- `onSubscriptionRevoked` - Triggered when a subscription is revoked
- `onSubscriptionUncanceled` - Triggered when a subscription cancellation is reversed
- `onProductCreated` - Triggered when a product is created
- `onProductUpdated` - Triggered when a product is updated
- `onOrganizationUpdated` - Triggered when an organization is updated
- `onBenefitCreated` - Triggered when a benefit is created
- `onBenefitUpdated` - Triggered when a benefit is updated
- `onBenefitGrantCreated` - Triggered when a benefit grant is created
- `onBenefitGrantCycled` - Triggered when a benefit grant renews with its subscription
- `onBenefitGrantUpdated` - Triggered when a benefit grant is updated
- `onBenefitGrantRevoked` - Triggered when a benefit grant is revoked
- `onCustomerCreated` - Triggered when a customer is created
- `onCustomerUpdated` - Triggered when a customer is updated
- `onCustomerDeleted` - Triggered when a customer is deleted
- `onCustomerStateChanged` - Triggered when a customer state changes
- `onCustomerSeatAssigned` - Triggered when a seat is assigned to a customer
- `onCustomerSeatClaimed` - Triggered when a customer claims an assigned seat
- `onCustomerSeatRevoked` - Triggered when a seat is revoked from a customer
- `onDiscountCreated` - Triggered when a discount is created
- `onDiscountUpdated` - Triggered when a discount is updated
- `onDiscountDeleted` - Triggered when a discount is deleted
- `onMemberCreated` - Triggered when a member is added to a team customer
- `onMemberUpdated` - Triggered when a member of a team customer is updated
- `onMemberDeleted` - Triggered when a member is removed from a team customer
The handler verifies the `webhook-id`, `webhook-timestamp` and `webhook-signature` headers against your webhook secret before calling any handler:

- A missing or invalid signature returns `403`.
- A malformed payload returns `400`.
- A signed event type that the installed SDK doesn’t know yet returns `200` and is ignored, so new event types don’t cause retries.
- If a handler throws, the error propagates and the request fails, so Polar retries the delivery.
