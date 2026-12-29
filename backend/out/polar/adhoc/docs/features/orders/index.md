---
title: Orders - Polar
source_url: https://polar.sh/docs/features/orders
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:10.938644Z'
content_hash: b16749a4a23a7b65db9738bafa61734d13f29aa2834ff77ecc19e2711e3c30fc
breadcrumbs: []
parent: null
order: 103
license: null
---

Billing

# Orders <a id="page-title"></a>

Find orders, edit billing details, get invoices and receipts, export orders and inspect payment attempts.
An **order** is the record of a single charge: the amounts, the tax, the invoice and the product and customer it belongs to. Polar creates one for every purchase, subscription start, renewal, charged plan change and [meter cycle](/docs/features/usage-based-billing/billing#meter-cycle). See [Orders & subscriptions](/docs/concepts/orders-and-subscriptions) for billing reasons and statuses.
The code examples use API version `2026-10` and the sandbox.
## Find an order <a id="find-an-order"></a>
Orders are listed under **Sales → Orders** in the dashboard. Filter by customer, product, subscription, status or date.

<!-- tab: CLI -->

```bash
polar orders list --external-customer-id user_123 --status paid
```
<!-- tab: Prompt -->

```text
List the paid orders for customer user_123 in my Polar sandbox.
```
TypeScript
Python
cURL

```javascript
const orders = await polar.orders.list({
  external_customer_id: "user_123",
  status: "paid",
});
```

```python
orders = polar.orders.list(external_customer_id="user_123", status="paid")
```

```bash
curl -G https://sandbox-api.polar.sh/v1/orders/ \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  --data-urlencode "external_customer_id=user_123" \
  --data-urlencode "status=paid"
```

| Dashboard | API `status` |
|---|---|
| **Draft** | `draft` |
| **Pending** | `pending` |
| **Paid** | `paid` |
| **Refunded** | `refunded` |
| **Partially refunded** | `partially_refunded` |
| **Void** | `void` |
Free orders, with a total of 0, are `paid` right away with no payment step.

## What’s on an order <a id="what’s-on-an-order"></a>

- **Amounts**: `subtotal_amount`, `discount_amount`, `net_amount`, `tax_amount` and `total_amount` in cents, with the `currency`.
- **Billing details**: `billing_name` and `billing_address`.
- **Tax**: the rate and amount collected. Polar handles the tax as your [Merchant of Record](/docs/merchant-of-record/introduction).
- **Links** to the product, customer, discount and, for renewals, the subscription.
- **`billing_reason`**: why the order was created.
- **`custom_field_data`**: values from your [checkout fields](/docs/features/custom-fields).
- **`metadata`**: your own key-value data.

## Edit billing details <a id="edit-billing-details"></a>
You can change the billing name and address on an order. Address fields used to calculate tax can only change on draft orders. Generating the invoice again picks up the new details.

<!-- tab: CLI -->

```bash
polar orders update <order_id> --billing-name "Acme Inc."
```
<!-- tab: Prompt -->

```text
Set the billing name on order <order_id> to Acme Inc. in my Polar sandbox.
```
Over the API, send `billing_name` or `billing_address` to [Update Order](/docs/api-reference/current/orders/update-order).

## Invoices <a id="invoices"></a>
Polar can produce a PDF invoice for every paid order. In the dashboard, open the order, then click **Download Invoice** in its actions menu. The first time, Polar asks for the billing details and generates it. **Edit Invoice** in the same menu changes them later.
Over the API, generate it, then fetch its URL:
TypeScript
Python
cURL

```javascript
await polar.orders.generateInvoice(orderId);
const invoice = await polar.orders.invoice(orderId);
console.log(invoice.url);
```

```python
polar.orders.generate_invoice(order_id)
invoice = polar.orders.invoice(order_id)
print(invoice.url)
```

```bash
curl -X POST "https://sandbox-api.polar.sh/v1/orders/$ORDER_ID/invoice" \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10"

curl "https://sandbox-api.polar.sh/v1/orders/$ORDER_ID/invoice" \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10"
```
From the CLI: `polar orders generate_invoice <order_id>`, then `polar orders invoice <order_id>`.
Generation returns `202 Accepted` and runs in the background. If the invoice isn’t ready yet, retry the fetch shortly after. Check `is_invoice_generated` on the order.

> [!NOTE]
> Customers can correct their name, company, tax ID or address from the [Customer Portal](/docs/features/customer-portal/introduction), which regenerates the invoice.

## Receipts <a id="receipts"></a>
A **receipt** is the proof of payment for an order. Polar issues one for every paid order, numbered per customer as `RCPT-{customer-id}-{NNNN}`. It shows:

- The payment method (for example `Visa 4242`), the date paid and the amount.
- Any customer balance applied to the order.
- Any refunds, with dates and amounts.
- The same line items, taxes, totals and invoice number as the invoice.
In the dashboard, open the order and click **Download Receipt** in its actions menu. From the CLI, run `polar orders receipt <order_id>`. Over the API, use [Get Order Receipt](/docs/api-reference/current/orders/get-order-receipt). Customers get a **Download receipt** button on each paid order in the Customer Portal.
The order and subscription emails link to the receipt in the Customer Portal. If you turn one of those emails off in [Customer notifications](/docs/features/notifications#customer-notifications), the receipt still exists, but the customer isn’t emailed about it.
The first request may return `202 Accepted` while the PDF renders. Retry shortly after to get a download URL.

## Export orders <a id="export-orders"></a>
Download orders as CSV from **Sales → Orders**: open the actions menu in the toolbar, click **Export CSV** and pick the columns to include. Over the API, call [Export Orders](/docs/api-reference/current/orders/export-orders) with optional `product_id`, `status`, `created_after`, `created_before`, `timezone` and `columns` filters.

> [!NOTE]
> Export is dashboard or API only. Not available from the CLI or MCP server.

## Payment attempts <a id="payment-attempts"></a>
Each attempt to charge an order is a **payment**, with a `status` of `pending`, `succeeded` or `failed`. A failed payment carries `decline_reason` and `decline_message`. Use it to see why a renewal failed.
In the dashboard, open the order. Its **Payment attempts** section lists each attempt with its method and status. From the CLI:

```bash
polar payments list --order-id <order_id> --status failed
```
With an agent, use the `payments_list` and `payments_get` operations. See [List Payments](/docs/api-reference/current/payments/list-payments).
When a renewal payment fails, Polar retries it on a schedule. Customers can also retry it themselves from the Customer Portal, up to 5 times. See [Failed payments](/docs/features/subscriptions/failed-payments).

## Charge outside checkout <a id="charge-outside-checkout"></a>
To charge a customer’s saved payment method for a one-off amount, create a draft order and finalize it. See [Off-session charges](/docs/features/off-session-charges).

## Refunds and disputes <a id="refunds-and-disputes"></a>
Refund an order in full or in part with **Refund order** on its page, or over the API. See [Refunds](/docs/features/refunds). If a customer disputes the charge with their bank, see [Disputes](/docs/features/disputes).

## Webhooks <a id="webhooks"></a>

| Event | When |
|---|---|
| `order.created` | An order is created. It may not be paid yet |
| `order.paid` | The order is paid. Most integrations act on this one |
| `order.updated` | The order changed, for example its status or billing details |
| `order.refunded` | A refund was issued on the order |
Check `billing_reason` to tell a purchase from a renewal. See [Webhook events](/docs/integrate/webhooks/events).

## From the CLI or your agent <a id="from-the-cli-or-your-agent"></a>

| Task | CLI | MCP operation |
|---|---|---|
| List orders | `polar orders list` | `orders_list` |
| Get an order | `polar orders get <id>` | `orders_get` |
| Edit billing details | `polar orders update <id>` | `orders_update` |
| Generate an invoice | `polar orders generate_invoice <id>` | `orders_generate_invoice` |
| Get the invoice | `polar orders invoice <id>` | `orders_invoice` |
| Get the receipt | `polar orders receipt <id>` | `orders_receipt` |
| List payment attempts | `polar payments list --order-id <id>` | `payments_list` |
Creating, finalizing and exporting orders are API only.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Orders & subscriptions](/docs/concepts/orders-and-subscriptions) | Billing reasons and order statuses |
| [Off-session charges](/docs/features/off-session-charges) | Charge a saved payment method outside checkout |
| [Refunds](/docs/features/refunds) | Full and partial refunds |
| [Orders API](/docs/api-reference/current/orders/list-orders) | List, update and export orders, and get invoices and receipts |
