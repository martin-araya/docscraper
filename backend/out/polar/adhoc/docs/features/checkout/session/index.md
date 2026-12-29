---
title: Checkout Sessions - Polar
source_url: https://polar.sh/docs/features/checkout/session
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:40.381292Z'
content_hash: da9c6f4745aef15d384073dbbf99dfb6cd3fd68376d926ea85e76716165725ad
breadcrumbs: []
parent: null
order: 88
license: null
---

Checkout

# Checkout Sessions <a id="page-title"></a>

Create checkout sessions from your backend: link the customer, prefill fields, and set discounts, trials, seats, currency and ad-hoc prices.
A **Checkout Session** is one purchase attempt. Create it from your backend when you know who’s buying, then redirect the customer to its `url`. Sessions expire after 24 hours. For a permanent URL that needs no code, use a [Checkout Link](/docs/features/checkout/links). See [Checkout](/docs/concepts/checkout) for how the two compare.
> [!NOTE]
> API only. Not available from the CLI or MCP server. You can list and inspect sessions from both, see 
> [Inspect sessions](#inspect-sessions)
> .
The examples use the sandbox client from the [quickstart overview](/docs/quickstart/overview#prerequisites), on API version `2026-10`.

## Create a session <a id="create-a-session"></a>
Pass the products to offer and your user’s ID, then redirect to `url`:
TypeScript
Python
cURL

```javascript
const checkout = await polar.checkouts.create({
  products: [product.id],
  external_customer_id: "user_123",
  success_url: "https://example.com/billing?checkout_id={CHECKOUT_ID}",
});

redirect(checkout.url);
```

```python
checkout = polar.checkouts.create(
    products=[product.id],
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
    "products": ["'"$PRODUCT_ID"'"],
    "external_customer_id": "user_123",
    "success_url": "https://example.com/billing?checkout_id={CHECKOUT_ID}"
  }'
```
With several IDs in `products`, the checkout shows each product as an option, in that order, with the first one preselected. The customer buys one of them. Products aren’t bundled into a single order.

## Redirect and return <a id="redirect-and-return"></a>

| Field | What it does |
|---|---|
| `success_url` | Where the customer goes after paying. `{CHECKOUT_ID}` is replaced with the session ID, so you can fetch it with [`GET /v1/checkouts/{id}`](/docs/api-reference/current/checkouts/get-checkout-session). Without it, the customer stays on Polar’s confirmation page. |
| `return_url` | Shows a back button on the checkout that returns to this URL. |
The redirect to `success_url` isn’t proof of payment. Grant access from [webhooks](/docs/integrate/webhooks/events) or the [customer state](/docs/integrate/customer-state).

## External customer ID <a id="external-customer-id"></a>
Set `external_customer_id` to your user’s ID. If a customer with that external ID exists, the order is linked to them. Otherwise Polar creates the customer with that external ID when the checkout succeeds. To use Polar’s ID instead, pass `customer_id`.
When the session resolves to an existing customer, their email is prefilled and the email field is locked. An `external_customer_id` that matches no customer leaves the email editable. See [External ID](/docs/concepts/customers#external-id).

## Prefill customer details <a id="prefill-customer-details"></a>

| Field | Notes |
|---|---|
| `customer_email`, `customer_name` | Prefilled and editable. |
| `customer_billing_name`, `customer_billing_address`, `customer_tax_id` | Prefill invoice details. Prefilling an address turns on `require_billing_address`. |
| `require_billing_address` | Ask for the full address instead of only the country. Customers in the US always enter their full address. |
| `is_business_customer` | Ask for a billing name and full address, for B2B purchases. |
| `custom_field_data` | Prefill [custom fields](/docs/features/custom-fields), keyed by slug. |

## Discounts <a id="discounts"></a>
Set `discount_id` to apply a discount automatically. `allow_discount_codes` controls whether the customer can enter a code. With a preset discount and codes turned off, the customer can’t change the discount. See [Discounts](/docs/features/discounts).

## Trials <a id="trials"></a>
A product’s trial applies by default. Set `allow_trial: false` to remove it for this session, or set `trial_interval` and `trial_interval_count` to override its length. See [Trials](/docs/features/subscriptions/trials).

## Seats, units and amounts <a id="seats-units-and-amounts"></a>

| Field | Applies to |
|---|---|
| `seats`, `min_seats`, `max_seats` | [Seat-based](/docs/features/seat-based-pricing) prices |
| `units`, `min_units`, `max_units` | [Unit-based](/docs/features/unit-based-pricing) prices |
| `amount` | Pay-what-you-want prices: the prefilled amount, in cents |

## Ad-hoc prices <a id="ad-hoc-prices"></a>
**Ad-hoc prices** exist only for one session. Use them for per-customer pricing without changing your catalog. Pass `prices`, keyed by product ID:
TypeScript
Python
cURL

```javascript
const checkout = await polar.checkouts.create({
  products: [product.id],
  prices: {
    [product.id]: [
      { amount_type: "fixed", price_amount: 10000, price_currency: "usd" },
    ],
  },
});
```

```python
checkout = polar.checkouts.create(
    products=[product.id],
    prices={
        product.id: [
            {"amount_type": "fixed", "price_amount": 10000, "price_currency": "usd"},
        ],
    },
)
```

```bash
curl -X POST https://sandbox-api.polar.sh/v1/checkouts/ \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{
    "products": ["'"$PRODUCT_ID"'"],
    "prices": {
      "'"$PRODUCT_ID"'": [
        { "amount_type": "fixed", "price_amount": 10000, "price_currency": "usd" }
      ]
    }
  }'
```
The `amount_type` is one of `fixed`, `custom` (pay what you want), `seat_based`, `unit_based`, `metered_unit` or `metered_tiers`. A free price is `fixed` with `price_amount: 0`. Combine at most one `fixed` and one `seat_based` price, or use one `custom` price alone, plus any number of metered prices.
Ad-hoc prices have `source: "ad_hoc"` in responses. Catalog prices have `source: "catalog"`.

## Currency and customer IP address <a id="currency-and-customer-ip-address"></a>
Without `currency`, Polar picks it from the customer’s country, based on their IP, and falls back to your organization’s default currency. The IP also prefills the billing country, which drives tax. See [Products](/docs/features/products) for multi-currency prices.
When you create sessions from a backend, proxy or edge function, Polar sees your server’s IP. Forward the customer’s IP as `customer_ip_address`:
TypeScript
Python
cURL

```javascript
const checkout = await polar.checkouts.create({
  products: [product.id],
  customer_ip_address: request.headers.get("CF-Connecting-IP") ?? undefined,
});
```

```python
checkout = polar.checkouts.create(
    products=[product.id],
    customer_ip_address=request.headers.get("X-Forwarded-For", "").split(",")[0].strip() or None,
)
```

```bash
curl -X POST https://sandbox-api.polar.sh/v1/checkouts/ \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{ "products": ["'"$PRODUCT_ID"'"], "customer_ip_address": "203.0.113.7" }'
```
The header depends on your runtime: `CF-Connecting-IP` on Cloudflare Workers, `X-Forwarded-For` behind most proxies. With `customer_ip_address` set, you don’t need to set the billing country yourself.

## Metadata <a id="metadata"></a>

| Field | Copied to |
|---|---|
| `metadata` | The order and subscription created by the checkout |
| `customer_metadata` | The customer created by the checkout |

## Upgrade a free subscription <a id="upgrade-a-free-subscription"></a>
Set `subscription_id` to the ID of a subscription on a free price. When the checkout succeeds, Polar upgrades that subscription instead of creating a new one.

## Embedding and language <a id="embedding-and-language"></a>

- `embed_origin`: the origin of the page that embeds the checkout, like `https://example.com`. Required to embed a session. See [Embedded checkout](/docs/features/checkout/embed#embed-a-checkout-session).
- `locale`: the checkout language, when [localization](/docs/features/checkout/localization) is enabled.
- Append `?theme=dark` or `?theme=light` to the session `url` to force a theme.

## Update a session <a id="update-a-session"></a>
Change an open session from your backend with [`PATCH /v1/checkouts/{id}`](/docs/api-reference/current/checkouts/update-checkout-session), for example to switch the product or apply a discount:
TypeScript
Python
cURL

```javascript
await polar.checkouts.update(checkout.id, { discount_id: discount.id });
```

```python
polar.checkouts.update(checkout.id, discount_id=discount.id)
```

```bash
curl -X PATCH https://sandbox-api.polar.sh/v1/checkouts/$CHECKOUT_ID \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{ "discount_id": "'"$DISCOUNT_ID"'" }'
```
The `/v1/checkouts/client/{client_secret}` endpoints are what Polar’s checkout page calls. They take the session’s `client_secret` instead of an access token. Use them only to build your own checkout UI.

## Session lifecycle <a id="session-lifecycle"></a>
A session starts `open` and expires 24 hours after creation (`expires_at`). Paying moves it to `confirmed`, then `succeeded` or `failed`. A session never completed becomes `expired`.

| Dashboard | API `status` |
|---|---|
| **Open** | `open` |
| **Confirmed** | `confirmed` |
| **Succeeded** | `succeeded` |
| **Expired** | `expired` |
| **Failed** | `failed` |

## Inspect sessions <a id="inspect-sessions"></a>
Find sessions in the dashboard, from the CLI or with your agent:

<!-- tab: CLI -->

```bash
polar checkouts list --external-customer-id user_123 --status open
polar checkouts get <checkout_id>
```
<!-- tab: Prompt -->

```text
List the open checkout sessions for user_123 in my Polar sandbox.
```

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Checkout](/docs/concepts/checkout) | Checkout Links vs. Checkout Sessions, and what a checkout creates |
| [Checkout Links](/docs/features/checkout/links) | Reusable checkout URLs with no code |
| [Embedded checkout](/docs/features/checkout/embed) | Open the checkout on your own site |
| [Checkout for AI agents](/docs/features/checkout/agents) | How agents create and complete checkouts |
| [Create Checkout Session API](/docs/api-reference/current/checkouts/create-checkout-session) | Every field, with its schema |
