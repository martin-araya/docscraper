---
title: Integrate checkout & customers - Polar
source_url: https://polar.sh/docs/quickstart/checkout
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:35:54.999989Z'
content_hash: 2f5a05138d1127da6bbf2a0328c6a30d7625c71afb111f9c7319c95729a5535d
breadcrumbs: []
parent: null
order: 5
license: null
---

Quickstart

# Integrate checkout & customers <a id="page-title"></a>

Link Polar customers to your users and send them to checkout.
> [!NOTE]
> **Why this matters:** Every order, subscription, benefit and usage event belongs to a customer. Linking customers to your own users by external ID means you never have to store Polar’s IDs. See [Customers](/docs/concepts/customers).
In this step you’ll create a customer for one of your users, then send them to a checkout for **Pro**.
The examples use the sandbox client from the [quickstart overview](/docs/quickstart/overview#prerequisites), on API version `2026-10`.

## Create the customer when a user signs up <a id="create-the-customer-when-a-user-signs-up"></a>
Create a Polar customer when a user signs up in your application, with your user ID as `external_id`:
TypeScript
Python
cURL

```javascript
await polar.customers.create({
  email: "jane@example.com",
  external_id: "user_123",
});
```

```python
polar.customers.create(
    email="jane@example.com",
    external_id="user_123",
)
```

```bash
curl -X POST https://sandbox-api.polar.sh/v1/customers/ \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{ "email": "jane@example.com", "external_id": "user_123" }'
```
To add a test customer by hand, open **Customers**, click **+**, fill in **Email** and **External ID**, and click **Create Customer**. From the CLI: `polar customers create --email jane@example.com --external-id user_123`.
The events you sent in [step 1](/docs/quickstart/track-usage) with `external_customer_id: "user_123"` now belong to this customer.
Creating customers up front is optional, since checkout creates the customer if it doesn’t exist. Doing it at sign-up means usage, free plans and the [customer portal](/docs/features/customer-portal/introduction) work from the first moment.

## Send the user to checkout <a id="send-the-user-to-checkout"></a>
When the user clicks **Upgrade**, create a checkout session from your backend and redirect them to the `url` in the response:
TypeScript
Python
cURL

```javascript
const checkout = await polar.checkouts.create({
  products: [process.env.POLAR_PRODUCT_ID!],
  external_customer_id: "user_123",
  success_url: "https://example.com/billing?checkout_id={CHECKOUT_ID}",
});

redirect(checkout.url);
```

```python
import os

checkout = polar.checkouts.create(
    products=[os.environ["POLAR_PRODUCT_ID"]],
    external_customer_id="user_123",
    success_url="https://example.com/billing?checkout_id={CHECKOUT_ID}",
)

return redirect(checkout.url)
```

```bash
curl -X POST https://sandbox-api.polar.sh/v1/checkouts/ \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{
    "products": ["'"$POLAR_PRODUCT_ID"'"],
    "external_customer_id": "user_123",
    "success_url": "https://example.com/billing?checkout_id={CHECKOUT_ID}"
  }'
```
Passing `external_customer_id` ties the purchase to your user and locks the email field to theirs. After paying, the customer returns to your `success_url`, with `{CHECKOUT_ID}` replaced by the session ID.

### With Pricing as Code Beta <a id="with-pricing-as-code-beta"></a>

> [!NOTE]
> Available from API version 2027-01.
If you manage your catalog with [Pricing as Code](/docs/features/pricing-as-code/overview), skip `POLAR_PRODUCT_ID` and refer to the product by its external ID. A Polar ID changes when a new [catalog version](/docs/features/pricing-as-code/versioning) changes the product, but the external ID matches across versions. Pass `external_products` instead of `products`, on API version `2027-01`:
TypeScript
Python
cURL

```javascript
import { createPolar } from "@polar-sh/sdk/2027-01";

const polar = createPolar({
  accessToken: process.env.POLAR_ACCESS_TOKEN!,
  environment: "sandbox",
});

const checkout = await polar.checkouts.create({
  external_products: ["pro"],
  external_customer_id: "user_123",
  success_url: "https://example.com/billing?checkout_id={CHECKOUT_ID}",
});
```

```python
import os

from polar.v2027_01 import Polar

polar = Polar(os.environ["POLAR_ACCESS_TOKEN"], environment="sandbox")

checkout = polar.checkouts.create(
    external_products=["pro"],
    external_customer_id="user_123",
    success_url="https://example.com/billing?checkout_id={CHECKOUT_ID}",
)
```

```bash
curl -X POST https://sandbox-api.polar.sh/v1/checkouts/ \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2027-01" \
  -H "Content-Type: application/json" \
  -d '{
    "external_products": ["pro"],
    "external_customer_id": "user_123",
    "success_url": "https://example.com/billing?checkout_id={CHECKOUT_ID}"
  }'
```
See [Use external IDs in your app](/docs/features/pricing-as-code/versioning#use-external-ids-in-your-code).

> [!NOTE]
> Don’t need per-user sessions? Create a [Checkout Link](/docs/features/checkout/links) under **Catalog → Checkout Links**, or with `polar checkout_links create`, and link to it from your pricing page. To keep customers on your site, use [embedded checkout](/docs/features/checkout/embed).

## Verify it works <a id="verify-it-works"></a>
Open the checkout URL and pay with Stripe’s test card `4242 4242 4242 4242`, any future expiry date and any CVC. Then check Jane’s customer: she has an active **Pro** subscription and 100,000 credited tokens on the **AI tokens** meter. In the customer state, these are `active_subscriptions` and `active_meters`.

<!-- tab: CLI -->

```bash
polar customers get_state_external user_123
```
<!-- tab: Prompt -->

```text
Show the customer state for user_123 in my Polar sandbox.
```

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Checkout API](/docs/features/checkout/session) | Multiple products, ad-hoc prices and prefilled fields |
| [Customer management](/docs/features/customer-management) | External IDs and metadata |
| [Customer portal](/docs/features/customer-portal/introduction) | Let customers manage their own billing |
| [Framework adapters](/docs/integrate/sdk/adapters/introduction) | Checkout routes for Next.js, Nuxt, Better Auth and more |

## Next: Sync customer state <a id="_R_6d5dfehld74t9_"></a>
Grant access in your application when the subscription starts or changes.
