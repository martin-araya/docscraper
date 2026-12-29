---
title: Orders & subscriptions - Polar
source_url: https://polar.sh/docs/concepts/orders-and-subscriptions
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:29.449094Z'
content_hash: cf116ddfd3632abf6ae4eb98257059b1677ed66d69af5842626915e6d9ab2eaf
breadcrumbs: []
parent: null
order: 14
license: null
---

Core concepts

# Orders & subscriptions <a id="page-title"></a>

Order billing reasons and statuses, subscription statuses, and when benefits are revoked.
An **order** is the record of a single charge: the amount, the tax, the invoice, and the product and customer it belongs to.
A **subscription** is the ongoing relationship created when a customer buys a recurring product. It renews on every billing cycle, and each renewal creates a new order.
## Orders <a id="orders"></a>
Polar creates an order whenever it charges a customer. The order’s `billing_reason` tells you why. The dashboard shows it as **Billing reason** on the order:

| `billing_reason` | Dashboard | When |
|---|---|---|
| `purchase` | **Purchase** | A one-time product is bought |
| `subscription_create` | **Subscription Create** | A subscription starts |
| `subscription_cycle` | **Subscription Cycle** | A subscription renews |
| `subscription_update` | **Subscription Update** | A plan or seat change is charged right away |
| `subscription_meter_cycle` | **Subscription Meter Cycle** | Usage is billed at the end of a meter period |

| Status | Dashboard | Meaning |
|---|---|---|
| `draft` | **Draft** | Created for an [off-session charge](/docs/features/off-session-charges) and not charged yet |
| `pending` | **Pending** | Polar is collecting the payment |
| `paid` | **Paid** | The payment succeeded |
| `refunded` | **Refunded** | Fully refunded |
| `partially_refunded` | **Partially refunded** | Part of the amount was refunded |
| `void` | **Void** | Won’t be collected, for example after every payment retry failed |
Every paid order with a successful payment has a receipt, so free orders don’t. You or the customer can generate an invoice for a paid order.
You can also charge an existing customer outside of checkout by creating a draft order and finalizing it. See [Off-session charges](/docs/features/off-session-charges).

## Subscriptions <a id="subscriptions"></a>
A subscription follows the billing interval of its product. At the end of each period, Polar starts a new one, creates an order, and charges the customer’s saved payment method. By default, metered usage from the period that just ended is billed on the same order.

| Status | Dashboard | Meaning | Benefits |
|---|---|---|---|
| `trialing` | **Trialing** | In a free [trial](/docs/features/subscriptions/trials) | Granted |
| `active` | **Active** | Paid and renewing | Granted |
| `past_due` | **Past due** | A renewal payment failed and Polar is [retrying it](/docs/features/subscriptions/failed-payments) | Revoked, unless you set a grace period |
| `paused` | **Paused** | [Paused](/docs/features/subscriptions/manage#pause-and-resume), no orders are created | Revoked |
| `trial_ended` | **Trial ended** | The trial ended without a payment method on file | Revoked |
| `canceled` | **Canceled** | Ended, including after payment retries run out | Revoked |
| `incomplete` | **Incomplete** | Being created, the first payment isn’t confirmed yet | Not granted |
Treat the less common `incomplete_expired` and `unpaid` statuses as ended subscriptions.
A subscription that’s canceled **at period end** stays `active` until `current_period_end`, and can be uncanceled until then. The dashboard labels it **Canceling** in the meantime. A **revoked** subscription ends immediately.

## Changing a subscription <a id="changing-a-subscription"></a>
You and your customers can switch a subscription to another product, change its seats or units, apply a discount or move its billing date. Charges for a change mid-period are [prorated](/docs/features/subscriptions/proration): either added to the next order or invoiced right away.

## In the dashboard, CLI or your agent <a id="in-the-dashboard-cli-or-your-agent"></a>
Orders are under **Sales → Orders** and subscriptions under **Sales → Subscriptions**. Each customer’s page lists theirs too. The same tasks work from your terminal and your agent. See the [CLI reference](/docs/integrate/cli/reference) and the [MCP server](/docs/integrate/mcp).

| Task | Dashboard | CLI | MCP operation |
|---|---|---|---|
| List orders | **Sales → Orders** | `polar orders list` | `orders_list` |
| Get an order’s invoice | Open the order | `polar orders invoice <id>` | `orders_invoice` |
| Change a subscription | Open the subscription | `polar subscriptions update <id>` | `subscriptions_update` |
| End a subscription now | **Cancel Subscription** with **Cancellation Date** set to **Immediately** | `polar subscriptions revoke <id>` | `subscriptions_revoke` |

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Orders](/docs/features/orders) | Invoices, receipts and billing details |
| [Subscriptions](/docs/features/subscriptions/introduction) | How subscriptions renew and end |
| [Managing subscriptions](/docs/features/subscriptions/manage) | Change, pause, cancel and revoke |
| [Refunds](/docs/features/refunds) | Full and partial refunds |
| [Orders API](/docs/api-reference/current/orders/list-orders) · [Subscriptions API](/docs/api-reference/current/subscriptions/list-subscriptions) | API reference |
