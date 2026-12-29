---
title: Better Auth - Polar
source_url: https://polar.sh/docs/integrate/sdk/adapters/better-auth
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:19.148186Z'
content_hash: 32b8ff095b866634012cf031ef66d620b0e7b0e45b9770525707def34ac2ce53
breadcrumbs: []
parent: null
order: 140
license: null
---

Framework Adapters

# Better Auth <a id="page-title"></a>

Add Polar to a Better Auth app: create customers on signup, and add checkout, Customer Portal, usage billing and webhook plugins.
## @polar-sh/better-auth <a id="@polar-sh/better-auth"></a>
A [Better Auth](https://github.com/better-auth/better-auth) plugin for integrating [Polar](https://polar.sh) payments and subscriptions into your authentication flow.

### Features <a id="features"></a>

- [Automatic customer creation on signup](#automatic-customer-creation-on-signup)
- [Sync customer deletion](#sync-customer-deletion)
- [Organization billing](#organization-billing)
- [Checkout](#checkout-plugin)
- [Customer meters for usage-based billing](#4-customer-meters)
- [Webhooks with signature verification](#webhooks-plugin)
- [Customer Portal](#portal-plugin)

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
Install Better Auth and the Polar packages:

<!-- tab: npm -->

```bash
npm install better-auth zod @polar-sh/better-auth @polar-sh/sdk
```
<!-- tab: yarn -->

```bash
yarn add better-auth zod @polar-sh/better-auth @polar-sh/sdk
```
<!-- tab: pnpm -->

```bash
pnpm add better-auth zod @polar-sh/better-auth @polar-sh/sdk
```
<!-- tab: bun -->

```bash
bun add better-auth zod @polar-sh/better-auth @polar-sh/sdk
```
The plugin requires Better Auth 1.7 or later and Node.js 24 or later.

## Integrate Polar with Better Auth <a id="integrate-polar-with-better-auth"></a>
1

Configure the access token
Create an [organization access token](/docs/integrate/oat) in **Settings → Access Tokens**, or run `polar auth token`, and add it to your application’s environment variables.
.env
```text
POLAR_ACCESS_TOKEN=...
```
2

Configure the Better Auth server
The Polar plugin has its own plugins, one per feature:
- **checkout**: send users to Polar checkout
- **portal**: let customers manage their orders, subscriptions and benefits, and see their usage meters
- **webhooks**: receive Polar webhooks
auth.ts

```javascript
import { betterAuth } from "better-auth";
import { polar, checkout, portal, webhooks } from "@polar-sh/better-auth";
import { createPolarCore } from "@polar-sh/sdk/2026-10";

export const polarClient = createPolarCore({
    accessToken: process.env.POLAR_ACCESS_TOKEN!,
    // Use 'sandbox' if you're using the Polar Sandbox environment
    // Remember that access tokens, products, etc. are completely separated between environments.
    // Access tokens obtained in Production are for instance not usable in the Sandbox environment.
    environment: 'sandbox'
});

export const auth = betterAuth({
    // ... Better Auth config
    plugins: [
        polar({
            client: polarClient,
            createCustomerOnSignUp: true,
            use: [
                checkout({
                    products: [
                        {
                            productId: "123-456-789", // ID of Product from Polar Dashboard
                            slug: "pro" // Custom slug used in the checkout URL, e.g. /checkout/pro
                        }
                    ],
                    successUrl: "/success?checkout_id={CHECKOUT_ID}",
                    authenticatedUsersOnly: true
                }),
                portal(),
                webhooks({
                    secret: process.env.POLAR_WEBHOOK_SECRET!,
                    // Triggered when anything regarding a customer changes
                    onCustomerStateChanged: async (payload) => {},
                    // Triggered when an order was paid (purchase, subscription renewal, etc.)
                    onOrderPaid: async (payload) => {},
                    // ... Over 40 granular webhook handlers
                    // Called for every event
                    onPayload: async (payload) => {},
                })
            ],
        })
    ]
});
```

#### Polar Plugin Configuration Options <a id="polar-plugin-configuration-options"></a>

```text
// ...

const auth = betterAuth({
  // ... Better Auth config
  plugins: [
    polar({
      client: polarClient,
      createCustomerOnSignUp: true,
      getCustomerCreateParams: async ({ user }) => ({
        metadata: {
          myCustomProperty: 123,
        },
      }),
      use: [
        // This is where you add Polar plugins
      ],
    }),
  ],
});
```

- `client` (required): Polar core client, created with `createPolarCore` from `@polar-sh/sdk/2026-10`
- `use` (required): Array of Polar plugins to enable specific functionality (checkout, portal, and webhooks). Pass at least one plugin.
- `createCustomerOnSignUp` (optional): Automatically create a Polar customer when a user signs up
- `getCustomerCreateParams` (optional): Async function that returns additional metadata for new customers
- `experimental_organizationSync` (optional): Mirror Better Auth organizations to Polar team customers. See [Organization billing](#organization-billing).
- `authorizeReference` (optional): Decide who can list the subscriptions of a `reference_id`. See [Who can list a reference’s subscriptions](#who-can-list-a-references-subscriptions).
The core client has no service properties such as `customers` or `events`. To call the Polar API yourself, import the operation you need and pass the client to it:

```javascript
import { getStateExternalCustomers } from "@polar-sh/sdk/2026-10/services/customers";

const customerState = await getStateExternalCustomers(polarClient)(userId);
```
Responses and webhook payloads use the SDK’s snake\_case field names.
3

Configure BetterAuth Client
You will be using the BetterAuth Client to interact with the Polar functionalities.
auth-client.ts
```javascript
import { createAuthClient } from "better-auth/react";
import { polarClient } from "@polar-sh/better-auth/client";
import { organizationClient } from "better-auth/client/plugins";

// All Polar plugins, etc. should be attached to BetterAuth server
export const authClient = createAuthClient({
  plugins: [organizationClient(), polarClient()],
});
```
`organizationClient()` is only needed if you use Better Auth’s organization plugin.

## Automatic customer creation on signup <a id="automatic-customer-creation-on-signup"></a>
Enable the `createCustomerOnSignUp` [Polar plugin configuration option](#polar-plugin-configuration-options) to create a Polar customer when a user is added to the Better Auth database.
Customer creation runs after Better Auth inserts the user, so the initial Polar creation request includes `external_id: user.id`. Applications that reject user creation in a `before` database hook do not create a Polar customer.
`getCustomerCreateParams` runs only when a new customer is needed and receives the persisted user. It can add metadata; the user ID, email, and name remain authoritative. An existing customer with the same email and no external ID is linked once. An existing customer linked to the same user is reused; a different external ID produces a conflict without reassigning the customer.
When a user’s email or name changes in Better Auth, the plugin updates the Polar customer. Anonymous users are skipped.

## Sync customer deletion <a id="sync-customer-deletion"></a>
With `createCustomerOnSignUp` enabled, the plugin also deletes the Polar customer whose external ID matches the user when that user is deleted in Better Auth. You don’t need your own `afterDelete` hook.

## Organization billing <a id="organization-billing"></a>
The plugin supports two ways to bill Better Auth organizations.

### Metadata-based billing with `reference_id` <a id="metadata-based-billing-with-reference_id"></a>
Pass the organization ID as `reference_id` when creating a checkout. The checkout stays attached to the user’s personal Polar customer, and the ID is saved as `metadata.referenceId` on the checkout, order and subscription.
Checkout for an organization

```javascript
const organizationId = (await authClient.organization.list()).data?.[0]?.id;

await authClient.checkout({
  slug: "pro",
  reference_id: organizationId,
});
```
List the subscriptions for that organization with the same `reference_id`:
List Organization Subscriptions Example

```javascript
const { data: subscriptions } = await authClient.customer.subscriptions.list({
  query: {
    reference_id: organizationId,
    active: true,
  },
});

const userShouldHaveAccess = subscriptions?.items.some(
  (subscription) => subscription.product_id === "123-456-789",
);
```

#### Who can list a reference’s subscriptions <a id="who-can-list-a-reference’s-subscriptions"></a>
The plugin checks the signed-in user against the `reference_id` and decides what to return:

| The `reference_id` is | The user gets |
|---|---|
| A Better Auth organization where the user is an owner or admin, or has a role mapped to `billing_manager` | Every subscription, with customer billing details |
| A Better Auth organization where the user has another role | Every subscription, without customer billing details |
| The user’s own ID | Every subscription, without customer billing details |
| A Better Auth organization or user the user has no relation to | Only the subscriptions the user purchased |
| Any other ID, such as a workspace or project from your own tables | Every subscription, without customer billing details (deprecated); anonymous users get only the subscriptions they purchased |
Subscriptions the user purchased always include their billing details.
Without customer billing details, a subscription has the same fields as the [customer portal subscription](/docs/api-reference/current/customer_portal/list-subscriptions), such as `product_id`, `status`, `current_period_end`, `seats`, `prices` and `product`. The `customer`, `discount`, `custom_field_data` and cancellation reason fields are omitted, and `metadata` only contains `referenceId`. Check that `customer` is present before reading it:

```javascript
const billingEmail = subscriptions?.items
  .map((subscription) => ("customer" in subscription ? subscription.customer?.email : undefined))
  .find(Boolean);
```
The plugin can’t verify IDs that are neither a Better Auth organization nor a user. To keep existing integrations working, it still lists their subscriptions without billing details to signed-in users and logs a warning. Anonymous users only get the subscriptions they purchased. The next major version will only return the subscriptions the user purchased. Set `authorizeReference` to authorize these IDs yourself:
auth.ts

```text
polar({
  client: polarClient,
  authorizeReference: async ({ user, referenceId, referenceType, defaultAccess }) => {
    if (referenceType !== "unknown") {
      return defaultAccess;
    }

    const member = await db.workspaceMember.findFirst({
      where: { workspaceId: referenceId, userId: user.id },
    });
    if (!member) {
      return false;
    }

    return member.role === "admin" ? "full" : "redacted";
  },
  use: [checkout(), portal()],
});
```
`authorizeReference` runs for every non-empty `reference_id` and its result is final. An empty `reference_id` is treated as omitted and lists the user’s own subscriptions. It receives `user`, `session`, `referenceId`, `action`, `referenceType` (`self`, `organization`, `user` or `unknown`) and `defaultAccess`, the access the plugin grants on its own. Return one of:

- `"full"`: every subscription, with customer billing details
- `"redacted"` or `true`: every subscription, without customer billing details
- `"purchased"`: only the subscriptions the user purchased
- `"none"` or `false`: reject the request with a `403`

### Team customers with `experimental_organizationSync` <a id="team-customers-with-experimental_organizationsync"></a>

> [!NOTE]
> This integration is experimental. If your application already bills
organizations another way, for example with `reference_id`, don’t enable it:
existing subscriptions, orders, benefits and seats aren’t migrated, so Better
Auth and Polar can end up inconsistent.
With Better Auth’s `organization()` plugin and `experimental_organizationSync: { enabled: true }`, each Better Auth organization is mirrored to a Polar team customer. The organization ID becomes the team customer’s external ID, and members are mirrored as Polar members with their user ID as external ID.
auth.ts

```javascript
import { organization } from "better-auth/plugins";

const auth = betterAuth({
  plugins: [
    organization(),
    polar({
      client: polarClient,
      createCustomerOnSignUp: true,
      experimental_organizationSync: {
        enabled: true,
        getTeamCustomerCreateParams: async ({ organization, owner }) => ({
          metadata: { createdBy: owner.id },
        }),
      },
      use: [checkout(), portal(), webhooks({ secret: process.env.POLAR_WEBHOOK_SECRET! })],
    }),
  ],
});
```
`experimental_organizationSync` accepts:

- `enabled` (required): Turn synchronization on
- `getTeamCustomerCreateParams` (optional): Add metadata, billing details or other fields to new team customers
- `mapBetterAuthRoleToPolarRole` (optional): Map non-owner Better Auth roles to `member` or `billing_manager`
- `syncSeats` (optional): Size and assign seat-based subscriptions from the Better Auth roster. Requires the `webhooks` plugin and the `subscription.created` and `subscription.active` events.
- `selectSeatProductsForMember` (optional): Choose which seat products each member receives when `syncSeats` is enabled
Organization billing is always explicit. Pass `organization_id` to `authClient.checkout()` and `query: { organizationId }` to the portal, state, benefits, subscriptions, orders and meters methods. The plugin verifies the user’s membership before calling Polar, and checkout also requires a billing-capable role.
The access token needs the `customers:read`, `customers:write`, `members:read` and `members:write` scopes. See the [package README](https://github.com/polarsource/polar/tree/main/clients/adapters/better-auth#experimental-organization-synchronization) for the full role mapping and seat management behaviour.

## Checkout plugin <a id="checkout-plugin"></a>
[Source code](https://github.com/polarsource/polar/blob/main/clients/adapters/better-auth/src/plugins/checkout.ts)
To support [checkouts](/docs/features/checkout/links) in your app, you would pass the `checkout` plugin in the `use` property.
The checkout plugin accepts the following configuration options:

- **`products`** (optional): An array of product mappings or a function that returns them asynchronously. Each mapping contains a `productId` and a `slug` that allows you to reference products by a friendly slug instead of their full ID.
- **`successUrl`** (optional): The relative path or absolute URL where customers will be redirected after a successful checkout completion. Relative paths resolve against your auth server URL. You can use the `{CHECKOUT_ID}` placeholder in the URL to include the checkout session ID in the redirect.
- **`returnUrl`** (optional): An optional relative path or absolute URL which renders a back-button in the Checkout.
- **`authenticatedUsersOnly`** (optional): When `true`, checkouts are rejected for signed-out and anonymous users. When `false`, anonymous checkouts are allowed. Either way, a signed-in user is attached to the checkout as the customer.
- **`theme`** (optional): A string that can be used to enforce the theme of the checkout page. Can be either `light` or `dark`.
- **`customerIpAddress`** (optional): A function `(headers) => ip` to resolve the customer IP address yourself, or `false` to not send it. By default the IP is resolved with Better Auth’s `getIP` (see `advanced.ipAddress`) and sent to Polar to show the customer’s local currency.
1

Use Checkout Plugin
Update the `use` property of the Polar plugin on your BetterAuth server to include the `checkout` plugin.
Checkout Plugin Example
```javascript
import {
  polar,
  checkout
} from "@polar-sh/better-auth";

const auth = betterAuth({
    // ... Better Auth config
    plugins: [
        polar({
            ...
            use: [
                checkout({
                    // Optional field - will make it possible to pass a slug to checkout instead of Product ID
                    products: [ { productId: "123-456-789", slug: "pro" } ],
                    // Relative path or absolute URL to redirect to when checkout is successfully completed
                    successUrl: "/success?checkout_id={CHECKOUT_ID}",
                    // Whether you want to allow unauthenticated checkout sessions or not
                    authenticatedUsersOnly: true,
                    // An optional URL which renders a back-button in the Checkout
                    returnUrl: "https://myapp.com"
                })
            ],
        })
    ]
});
```
2

Create checkouts using BetterAuth client
When the `checkout` plugin is passed, you are then able to initialize Checkout Sessions using the `checkout` method on the BetterAuth client. This will redirect the user to the product’s checkout link.
BetterAuth Checkout with Polar Example
```text
await authClient.checkout({
  // Polar Product IDs
  products: ["e651f46d-ac20-4f26-b769-ad088b123df2"],
  // OR
  // if "products" in passed in the checkout plugin's config, you may pass the slug
  // slug: "pro",
});
```
The `checkout` method accepts the following snake\_case properties:

- **`products`** (optional): A Polar Product ID or an array of them
- **`slug`** (optional): A string that can be used as a reference to the `products` defined in the Checkout config
- **`reference_id`** (optional): An identifier saved as `referenceId` in the metadata of the checkout, order & subscription object. See [Organization billing](#organization-billing).
- **`organization_id`** (optional): Bill a synchronized team customer. See [Organization billing](#organization-billing).
- **`metadata`**, **`custom_field_data`** (optional): Metadata and custom field values for the checkout
- **`allow_discount_codes`** (optional, defaults to `true`), **`discount_id`**, **`discount_code`** (optional): Discount settings. `discount_id` takes precedence when both are supplied.
- **`seats`**, **`min_seats`**, **`max_seats`** (optional): Seat-based pricing settings
- **`allow_trial`**, **`trial_interval`**, **`trial_interval_count`** (optional): Trial settings
- **`success_url`**, **`return_url`** (optional): Override the plugin’s `successUrl` and `returnUrl`
- **`redirect`** (optional, defaults to `true`): Set to `false` to get the checkout `url` back without redirecting
3

Embed the checkout (optional)
Use `checkoutEmbed` to open the checkout as an embed on your site instead of redirecting. It accepts the same properties as `checkout`.
BetterAuth Checkout Embed Example
```javascript
const embed = await authClient.checkoutEmbed({
  products: ["e651f46d-ac20-4f26-b769-ad088b123df2"],
});

embed.addEventListener("success", (event) => {
  console.log("Purchase successful!", event.detail);
});
```

## Webhooks plugin <a id="webhooks-plugin"></a>
[Source code](https://github.com/polarsource/polar/blob/main/clients/adapters/better-auth/src/plugins/webhooks.ts)
The `webhooks` plugin can be used to capture incoming events from your Polar organization.
To set up the Polar `webhooks` plugin on your BetterAuth server, follow the steps below:
1

Configure Webhook Endpoints in Polar
Configure a Webhook endpoint in your Polar Organization Settings page by following [this guide](/docs/integrate/webhooks/endpoints). The endpoint is served at `/polar/webhooks` under your Better Auth base path, which is `/api/auth/polar/webhooks` by default.
2
Add the Webhook Secret
Add the obtained webhook secret to your application environment as an environment variable (to be used as `process.env.POLAR_WEBHOOK_SECRET`):
.env
```text
POLAR_WEBHOOK_SECRET="..."
```
3

Use Webhooks Plugin in BetterAuth server
Pass the `webhooks` plugin in the `use` property.
Webhooks Plugin Example
```javascript
import {
  polar,
  webhooks
} from "@polar-sh/better-auth";

const auth = betterAuth({
    // ... Better Auth config
    plugins: [
        polar({
            ...
            use: [
                webhooks({
                    secret: process.env.POLAR_WEBHOOK_SECRET!,
                    // Triggered when anything regarding a customer changes
                    onCustomerStateChanged: async (payload) => {},
                    // Triggered when an order was paid (purchase, subscription renewal, etc.)
                    onOrderPaid: async (payload) => {},
                    // ... Over 40 granular webhook handlers
                    // Called for every event
                    onPayload: async (payload) => {},
                })
            ],
        })
    ]
});
```
The `webhooks` plugin allows you to invoke handlers for all Polar webhook events:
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

## Portal plugin <a id="portal-plugin"></a>
[Source code](https://github.com/polarsource/polar/blob/main/clients/adapters/better-auth/src/plugins/portal.ts)
A plugin which enables customer management of their purchases, orders and subscriptions.
Portal Plugin Example

```javascript
import {
  polar, checkout,
  portal
} from "@polar-sh/better-auth";

const auth = betterAuth({
    // ... Better Auth config
    plugins: [
        polar({
            ...
            use: [
                checkout(...),
                portal({
                  returnUrl: "https://myapp.com", // An optional absolute URL which renders a back-button in the Customer Portal
                  theme: "dark", // Enforces the theme - System-preferred theme will be set if left omitted
                })
            ],
        })
    ]
});
```
The `portal` plugin gives the BetterAuth Client a set of customer management methods, scoped under `authClient.customer` object. To act on a [synchronized team customer](#organization-billing) instead of the user, pass `query: { organizationId }` to the list and state methods, or `fetchOptions: { query: { organizationId } }` to `portal()`.

### 1. Customer Portal management <a id="1-customer-portal-management"></a>
The following method will redirect the user to the Polar Customer Portal, where they can see their orders, purchases, subscriptions, benefits, etc.
Open Customer Portal Example

```text
await authClient.customer.portal();
```
Pass `{ redirect: false }` to get the portal `url` back without redirecting. Anonymous users are rejected.

### 2. Customer state <a id="2-customer-state"></a>
The portal plugin also adds a convenient method to retrieve the Customer State.
Retrieve Customer State Example

```javascript
const { data: customerState } = await authClient.customer.state();
```
The customer state object contains:

- All the data about the customer.
- The list of their active subscriptions.
- The list of their granted benefits.
- The list of their active meters, with their current balance.
Using the customer state object, you can determine whether to provision access for the user to your service. The user needs a Polar customer, so enable `createCustomerOnSignUp` or the request fails.
Learn more about the Polar Customer State [in the Polar Docs](/docs/integrate/customer-state).

### 3. Benefits, orders and subscriptions <a id="3-benefits-orders-and-subscriptions"></a>
The portal plugin adds the following 3 convenient methods for listing benefits, orders & subscriptions relevant to the authenticated user/customer. Each returns a paginated list with `items` and `pagination`.

#### 3.1 Benefits <a id="3-1-benefits"></a>
This method only lists granted benefits for the authenticated user/customer.
List User Benefits Example

```javascript
const { data: benefits } = await authClient.customer.benefits.list({
  query: {
    page: 1,
    limit: 10,
  },
});
```

#### 3.2 Orders <a id="3-2-orders"></a>
This method lists orders like purchases and subscription renewals for the authenticated user/customer.
List User Orders Example

```javascript
const { data: orders } = await authClient.customer.orders.list({
  query: {
    page: 1,
    limit: 10,
    productBillingType: "one_time", // or 'recurring'
  },
});
```

#### 3.3 Subscriptions <a id="3-3-subscriptions"></a>
This method lists the subscriptions associated with authenticated user/customer.
List User Subscriptions Example

```javascript
const { data: subscriptions } = await authClient.customer.subscriptions.list({
  query: {
    page: 1,
    limit: 10,
    active: true,
  },
});
```
To list the subscriptions of an organization, pass `reference_id` or `organizationId`. See [Organization billing](#organization-billing). You can’t combine the two.

### 4. Customer meters <a id="4-customer-meters"></a>
A method to list the authenticated user’s Usage Meters (aka Customer Meters). A Customer Meter contains all the information about their consumption on your defined meters.
The `meters` method accepts the following parameters:

- 
`page` (number): The page number for pagination (starts from 1).

- 
`limit` (number): The maximum number of meters to return per page.

List Customer Meters Example

```javascript
const { data: customerMeters } = await authClient.customer.meters.list({
  query: {
    page: 1,
    limit: 10,
  },
});
```
The `meters` method returns the following fields in the response object:

- **Customer Information**: Details about the authenticated customer
- **Meter Information**: Configuration and settings of the usage meter
- **Customer Meter Information**:

  - **Consumed Units**: Total units consumed by the customer
  - **Credited Units**: Total units credited to the customer
  - **Balance**: The balance of the meter, i.e. the difference between credited and consumed units.

## Usage-based billing <a id="usage-based-billing"></a>
[Usage](/docs/concepts/usage) in Polar builds entirely on event ingestion. Ingest events from your application and create meters to aggregate that usage. Add metered prices to products when you want to charge for it.

> [!NOTE]
> **Ingest events from your server, not from the browser.** Events can drive billing, so the client must never be trusted to decide what is consumed. Always ingest from the same server-side handler that performs the metered action (e.g. the route that generated the AI video, processed the upload, etc.) so that the recorded usage cannot be forged or bypassed.
Because `createCustomerOnSignUp: true` sets the Polar customer’s external ID to the Better Auth user ID, you can pass `external_customer_id: session.user.id` when ingesting. No extra lookup is needed.
The example below calls the Polar SDK directly from a server route handler, reusing the `auth` and `polarClient` you exported from `auth.ts`:
app/api/ai/video/route.ts (Next.js App Router)

```javascript
import { auth, polarClient } from "@/lib/auth";
import { ingestEvents } from "@polar-sh/sdk/2026-10/services/events";
import { headers } from "next/headers";

export async function POST(request: Request) {
  const session = await auth.api.getSession({ headers: await headers() });

  if (!session) {
    return new Response("Unauthorized", { status: 401 });
  }

  // Run the metered work on the server
  const { video, tokensConsumed } = await makeNewVideo(request);

  // Ingest the resulting usage against the authenticated user
  await ingestEvents(polarClient)({
    events: [
      {
        name: "ai-video",
        external_customer_id: session.user.id,
        metadata: {
          tokensConsumed,
        },
      },
    ],
  });

  return Response.json({ video });
}
```
Each event accepts:

- `name` (string): The name of the event to ingest. For example, `ai_usage`, `video_streamed` or `file_uploaded`.
- `external_customer_id` (string): The Better Auth user ID. Pass `session.user.id` from the server-side session.
- `metadata` (object): A record of key-value pairs that describe the event. Values can be strings, numbers, or booleans. Use this to store information that can be filtered on or used to compute usage, such as duration, token count or file size.
For a [synchronized team customer](#organization-billing), set `external_customer_id` to the Better Auth organization ID and `external_member_id` to the user ID, after checking that the user is a member of the organization.
