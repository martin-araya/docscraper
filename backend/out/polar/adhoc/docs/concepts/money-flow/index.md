---
title: Money flow - Polar
source_url: https://polar.sh/docs/concepts/money-flow
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:33.817588Z'
content_hash: c88b16e32cf12dee17315dd69f5158e9516d8d0e97922b1faa227fd596c0b1e0
breadcrumbs: []
parent: null
order: 15
license: null
---

Core concepts

# Money flow <a id="page-title"></a>

How a payment becomes your balance and payout, including tax, fees, refunds and disputes.
As your [Merchant of Record](/docs/merchant-of-record/introduction), Polar collects every payment, pays the tax, and passes the rest on to you:
## Payments <a id="payments"></a>
A **payment** is one attempt to charge a customer for an [order](/docs/concepts/orders-and-subscriptions). An order can have several payments, for example when a renewal fails and Polar retries it.
Polar calculates the tax for each customer’s location at checkout, collects it, and remits it to the tax authorities.

## Balance <a id="balance"></a>
Your **balance** is what you’ve earned, after:

1. Tax collected for remittance
2. Polar’s [fees](/docs/merchant-of-record/fees), which depend on your plan
Balances are kept in USD. Payments in other currencies are converted at the time of the transaction. See [Balance and payouts](/docs/features/finance/payouts).

## Payouts <a id="payouts"></a>
A **payout** moves your balance to your **payout account**, a Stripe Connect Express account linked to your bank. You need a payout account before Polar can accept payments on your behalf.
New transactions are held for a settlement delay before they can be paid out, and each payout currency has a minimum amount. See [Payouts](/docs/features/finance/payouts).

## Refunds and disputes <a id="refunds-and-disputes"></a>
A **refund** returns all or part of an order’s amount to the customer, along with the matching tax. Payment processing fees aren’t returned. Polar may also refund an order itself to head off a likely chargeback. See [Refunds](/docs/features/refunds).
A **dispute**, or chargeback, is when a customer asks their bank to reverse a payment. Each dispute has a fee, deducted from your balance whatever the outcome. See [Fees](/docs/merchant-of-record/fees).

## In the dashboard, CLI or your agent <a id="in-the-dashboard-cli-or-your-agent"></a>
Your balance and payouts are under **Finance → Payouts**, and your payout account under **Finance → Account**. These are dashboard only. Payments and refunds also work from your terminal and your agent. See the [CLI reference](/docs/integrate/cli/reference) and the [MCP server](/docs/integrate/mcp).

| Task | Dashboard | CLI | MCP operation |
|---|---|---|---|
| List payments | The order’s page under **Sales → Orders** | `polar payments list` | `payments_list` |
| Refund an order | **Refund Order** on the order | `polar refunds create` | `refunds_create` |

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Merchant of Record](/docs/merchant-of-record/introduction) | What being the seller of record means |
| [Fees](/docs/merchant-of-record/fees) | Plans, transaction fees and additional fees |
| [Balance and payouts](/docs/features/finance/payouts) · [Payout accounts](/docs/features/finance/accounts) | Your earnings and how to withdraw them |
| [Refunds](/docs/features/refunds) | Full and partial refunds |
