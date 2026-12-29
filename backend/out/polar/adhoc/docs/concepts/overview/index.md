---
title: How Polar works - Polar
source_url: https://polar.sh/docs/concepts/overview
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:14.162756Z'
content_hash: 4b877622dd8f4eb5ceab42593c2d50850418410fe4cab58d990431b8f5736fba
breadcrumbs: []
parent: null
order: 8
license: null
---

Core concepts

# How Polar works <a id="page-title"></a>

Start here: the objects Polar is built from, and how products, checkout, orders, benefits and usage connect.
Polar is the seller of record for your software. You define what you sell, Polar runs checkout, billing and tax compliance, and your application reads back what each customer has access to.
Everything in Polar is built from a small set of objects. Understanding how they relate makes every other part of the docs easier to follow.
## Usage <a id="usage"></a>
To track [usage](/docs/concepts/usage), send **events** from your application. **Meters** aggregate those events into usage per customer. Use them to see what customers do and what they cost you, and optionally to charge with a metered price or draw down prepaid credits.

## Benefits <a id="benefits"></a>
[Benefits](/docs/concepts/benefits) are what a customer receives from you: usage credits, a feature flag, a shared Slack channel, a license key, and more. Polar grants them automatically when a purchase succeeds and revokes them when access ends. Benefits aren’t tied to orders, though: you can also grant one to any customer directly, for a trial, a goodwill gesture or a deal agreed outside checkout.

## Products <a id="products"></a>
A [product](/docs/concepts/products) is anything you sell: a one-time purchase or a recurring plan. Each product has **prices**, which define how much the customer pays, and **benefits**, which define what they get.

## Customers <a id="customers"></a>
A [customer](/docs/concepts/customers) is the person or team that buys from you. You link each customer to the user in your own application with an **external ID**, and read everything they have access to from a single **customer state** object.

## Checkout <a id="checkout"></a>
[Checkout](/docs/concepts/checkout) is how a customer buys a product. Share a no-code Checkout Link, or create a Checkout Session from your backend. A completed checkout creates the customer, the order, and the subscription if the product is recurring.

## Orders & subscriptions <a id="orders-&-subscriptions"></a>
Every charge is an [order](/docs/concepts/orders-and-subscriptions). A **subscription** is the recurring relationship behind a recurring product: it renews on each billing cycle and creates a new order every time.

## Money flow <a id="money-flow"></a>
Polar is the [Merchant of Record](/docs/merchant-of-record/introduction). Customers pay Polar, Polar remits sales tax and VAT, and the rest goes to your balance, ready to be paid out. See [Money flow](/docs/concepts/money-flow).

## Putting it together <a id="putting-it-together"></a>
The [quickstart](/docs/quickstart/overview) builds a complete integration in this order: track usage, set up your catalog, integrate checkout and customers, then sync customer state.

## Organizations and environments <a id="organizations-and-environments"></a>
All of these objects belong to an **organization**, the account you sell under. Your team works with it from the dashboard, the [CLI](/docs/integrate/cli/introduction) or an agent connected to the [MCP server](/docs/integrate/mcp). Your backend uses an [organization access token](/docs/integrate/oat).
In the dashboard, products, Checkout Links, discounts, benefits and meters are under **Catalog**. Orders, subscriptions and checkouts are under **Sales**. **Customers**, **Analytics** and **Finance** have their own sections.
Polar has two separate environments. **Production** handles real money. The [sandbox](/docs/integrate/sandbox) is a full copy of Polar for testing, with its own organizations, tokens and data.
