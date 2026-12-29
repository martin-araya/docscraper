---
title: Checkout - Polar
source_url: https://polar.sh/docs/concepts/checkout
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:25.216080Z'
content_hash: ae872122f4232b216199b7a7251c8b1b8c4a745390e3c14d4b8cd3406923d98f
breadcrumbs: []
parent: null
order: 13
license: null
---

Core concepts

# Checkout <a id="page-title"></a>

Checkout Links vs. Checkout Sessions, and what a completed checkout creates.
**Checkout** is where a customer picks a product, enters their payment and billing details, and pays. Polar hosts the checkout page, calculates tax for the customer’s location, and handles the payment.
Every purchase goes through a **checkout session**: a short-lived object holding one purchase attempt. There are two ways to create one.
## Checkout Links and Checkout Sessions <a id="checkout-links-and-checkout-sessions"></a>

|   | Checkout Link | Checkout Session |
|---|---|---|
| **Created** | Once, in the dashboard or API | Per purchase, from your backend |
| **Lifetime** | Permanent URL you can share anywhere | Expires if not completed |
| **Code needed** | None | An API call |
| **Best for** | Websites, emails, social posts | Signed-in users, per-customer data |
A Checkout Link is a reusable URL that creates a fresh checkout session each time someone opens it. Always share the link, never the session URL behind it.
Create a Checkout Session yourself when you know who the customer is. Pass their `external_customer_id`, prefill their email, or attach metadata, then redirect them to the session’s `url`.
You can offer several products in one checkout. The customer picks one of them; products aren’t bundled into a single order.

## What a checkout creates <a id="what-a-checkout-creates"></a>
When the checkout succeeds, Polar:

1. Finds or creates the [customer](/docs/concepts/customers).
2. Creates an [order](/docs/concepts/orders-and-subscriptions) for the payment.
3. Creates a subscription, if the product is recurring.
4. Grants the product’s [benefits](/docs/concepts/benefits).
A session moves through the statuses `open`, `confirmed`, and then `succeeded` or `failed`. Sessions that are never completed become `expired`. The dashboard lists every session with its status (**Open**, **Confirmed**, **Succeeded**, **Failed**, **Expired**) under **Sales → Checkouts**.

## Customizing checkout <a id="customizing-checkout"></a>

- **Discounts** can be preset on a link or session, or entered by the customer as a code. See [Discounts](/docs/features/discounts).
- **Custom fields** collect extra information, like a company name or a terms checkbox. See [Custom fields](/docs/features/custom-fields).
- **Ad-hoc prices** set a price for a single session without changing your catalog. See [Ad-hoc prices](/docs/features/checkout/session#ad-hoc-prices).
- **Embedded checkout** opens the checkout on your own site instead of redirecting. See [Embedded checkout](/docs/features/checkout/embed).

## In the dashboard, CLI or your agent <a id="in-the-dashboard-cli-or-your-agent"></a>
Checkout Sessions are created from your backend with the SDK or API. Checkout Links and the list of sessions also work from the dashboard, the CLI or your agent:

| Task | Dashboard | CLI | MCP operation |
|---|---|---|---|
| Create a Checkout Link | **Catalog → Checkout Links** | `polar checkout_links create` | `checkout_links_create` |
| List checkout sessions | **Sales → Checkouts** | `polar checkouts list` | `checkouts_list` |

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Checkout Links](/docs/features/checkout/links) | Create and share no-code checkout URLs |
| [Checkout API](/docs/features/checkout/session) | Create checkout sessions from your backend |
| [Payment methods](/docs/features/checkout/payment-methods) | Payment methods available at checkout |
| [Create Checkout Session API](/docs/api-reference/current/checkouts/create-checkout-session) | API reference |
