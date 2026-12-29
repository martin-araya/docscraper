---
title: Checkout for AI agents - Polar
source_url: https://polar.sh/docs/features/checkout/agents
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:23.208729Z'
content_hash: 042c1e7c0074b3c8df8ec60fae5222348e4f0e84807eda4e85842368137d6f1f
breadcrumbs: []
parent: null
order: 93
license: null
---

Checkout

# Checkout for AI agents <a id="page-title"></a>

How AI agents create Checkout Links and Sessions, and the WebMCP tools they use to fill in and submit Polar’s hosted checkout in the browser.
AI agents work with checkout on two sides. A developer’s agent **creates** checkouts for you, from the CLI, the MCP server or the API. A buyer’s agent **completes** a checkout in the browser, using the WebMCP tools on Polar’s hosted checkout page.
## Create checkouts with an agent <a id="create-checkouts-with-an-agent"></a>

| What | How |
|---|---|
| A [Checkout Link](/docs/features/checkout/links) | `polar checkout_links create`, or the `checkout_links_create` operation of the [MCP server](/docs/integrate/mcp) |
| A [Checkout Session](/docs/features/checkout/session) | API only: `POST /v1/checkouts/` from your backend. There’s no CLI command or MCP operation |
| Inspect sessions | `polar checkouts list` and `get`, or `checkouts_list` and `checkouts_get` |
Prompt

```text
Create a Checkout Link for my Pro product in my Polar sandbox and give me the URL.
```

## Complete a checkout in the browser <a id="complete-a-checkout-in-the-browser"></a>
Polar’s hosted checkout registers **WebMCP** tools: functions a browser exposes to an AI agent through `navigator.modelContext`. An agent in a WebMCP-capable browser calls them to read the order, fill in the buyer’s details and pay, instead of clicking through the form.
The tools are on the hosted checkout page only. They’re not available in [embedded checkout](/docs/features/checkout/embed), and you don’t need to turn anything on.

| Tool | What it does |
|---|---|
| `get_checkout_state` | Returns the order (product, price, seats or amount, discount code, other products on offer), amounts, customer details, the billing address fields required for the selected country, missing required fields, validation errors and the payment form status. Read-only. |
| `set_customer_details` | Sets the email, cardholder name and billing address in one call. Only the given fields change. The country is an ISO 3166-1 alpha-2 code, like `US`. |
| `update_order` | Switches to another product on offer (by name or ID), sets the seats of a per-seat product, sets the amount of a pay-what-you-want product, or applies a discount code. An empty code removes it. |
| `focus_card_number` | Puts the keyboard focus in the card number field. Pass `clear: true` to empty the card fields first. |
| `submit_checkout` | Submits and pays. Returns `confirmed` once the payment succeeds, or the errors to fix. |
Amounts are integers in the smallest unit of the checkout currency, as everywhere in the API: `1500` is $15.00 in USD.

### Card details are typed, not set <a id="card-details-are-typed-not-set"></a>
The card form is a Stripe iframe on another origin, so no tool can fill it. The agent calls `focus_card_number`, then types the card number, Tab, the expiry as `MMYY`, Tab, and the CVC. It checks `payment.card_complete` with `get_checkout_state` before calling `submit_checkout`.
If the card issuer asks for authentication, `submit_checkout` can end with a navigation instead of a result. The purchase is complete once the page URL ends in `/confirmation`.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Checkout Sessions](/docs/features/checkout/session) | Create sessions from your backend |
| [Checkout Links](/docs/features/checkout/links) | Reusable checkout URLs |
| [MCP server](/docs/integrate/mcp) | Connect your agent to Polar |
| [Build with agents](/docs/agents/overview) | Every way agents work with Polar |
