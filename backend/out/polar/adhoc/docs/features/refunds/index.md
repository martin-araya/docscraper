---
title: Refunds - Polar
source_url: https://polar.sh/docs/features/refunds
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:48.625716Z'
content_hash: c7cde704d5cc5730aebc3092bd26fe38da06fea609a6c34e361d7fb103837a55
breadcrumbs: []
parent: null
order: 105
license: null
---

Billing

# Refunds <a id="page-title"></a>

Refund an order in full or in part, choose a reason, decide whether to revoke benefits, and know when a refund is blocked.
A **refund** returns money from a paid order to the customer. You can refund the full amount or part of it, from the dashboard, the CLI, your agent or the API. Each refund is its own object linked to the order.
The code examples use API version `2026-10` and the sandbox.
## What you can refund <a id="what-you-can-refund"></a>
You refund the **net amount**, excluding tax. The maximum is the order’s net amount minus earlier refunds, taking any customer balance applied to the order into account (`refundable_amount` on the order). Polar refunds the matching tax automatically: all of it on a full refund, a proportional share on a partial one.

> [!NOTE]
> **Payment fees aren’t returned.** Card networks and payment processors charge for the transaction whether or not it’s refunded later. You can refund the customer the full amount, but the fees stay deducted from your balance. See [Fees](/docs/merchant-of-record/fees).

## Issue a refund <a id="issue-a-refund"></a>

<!-- tab: CLI -->

```bash
polar refunds create --order-id <order_id> --reason customer_request \
  --amount 1500
```
<!-- tab: Prompt -->

```text
Refund $15 of order <order_id> in my Polar sandbox because the customer asked.
```
TypeScript
Python
cURL

```javascript
const refund = await polar.refunds.create({
  order_id: orderId,
  reason: "customer_request",
  amount: 1500,
  comment: "Customer asked within the trial week",
});
```

```python
refund = polar.refunds.create(
    order_id=order_id,
    reason="customer_request",
    amount=1500,
    comment="Customer asked within the trial week",
)
```

```bash
curl -X POST https://sandbox-api.polar.sh/v1/refunds/ \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{
    "order_id": "'"$ORDER_ID"'",
    "reason": "customer_request",
    "amount": 1500,
    "comment": "Customer asked within the trial week"
  }'
```

| Dashboard | API field | Description |
|---|---|---|
|   | `order_id` | The order to refund |
| **Amount (excl. tax)** | `amount` | Net amount in cents, excluding tax. At least 1 |
| **Reason** | `reason` | See [Reasons](#reasons) |
|   | `comment` | An internal note. The customer doesn’t see it |
| **Revoke Benefits** | `revoke_benefits` | Revoke the order’s benefits. Defaults to `false` in the API. The dashboard preselects it for one-time purchases |
|   | `metadata` | Your own key-value data |
Refunds on an order are listed in its **Refunds** section, with amount, status and reason.

## Reasons <a id="reasons"></a>

| Dashboard | API `reason` |
|---|---|
| **Duplicate** | `duplicate` |
| **Fraudulent** | `fraudulent` |
| **Customer Request** | `customer_request` |
| **Service Disruption** | `service_disruption` |
| **Satisfaction Guarantee** | `satisfaction_guarantee` |
| **Other** | `other` |
Refunds Polar issues itself use other reasons, such as `dispute_prevention`. You can’t pick those.

## Revoking benefits <a id="revoking-benefits"></a>
**One-time purchases.** Set `revoke_benefits` to remove the customer’s access, such as license keys, file downloads or Discord and GitHub access.
**Subscriptions.** A refund can’t revoke subscription benefits. The API returns an error if you try. Refunding returns money but doesn’t end the subscription. To end access, [cancel or revoke the subscription](/docs/features/subscriptions/manage). Polar revokes the benefits when it ends.

## Customer balance <a id="customer-balance"></a>
A refund also reduces any positive balance the customer holds, by up to the refunded amount including tax. This is how you return a subscription [downgrade credit](/docs/features/subscriptions/proration) to the card: downgrade credits go to the customer’s balance, so refund the order they paid before the downgrade. That order can still be refunded after the downgrade.
Credit that isn’t on the balance, such as a `prorate` credit waiting for the next invoice or balance already used by a later order, isn’t taken back. Lower the refund by that amount so you don’t pay it twice.

## When a refund is blocked <a id="when-a-refund-is-blocked"></a>
The API rejects a refund when:

- The order is already fully refunded.
- The order’s payment is [disputed](/docs/features/disputes). Handle the dispute instead.
- Refunds are blocked on the order or for your organization.
- You ask to revoke benefits on a subscription order.
- The payment processor already refunded the payment.

## Refunds issued by Polar <a id="refunds-issued-by-polar"></a>
As your [Merchant of Record](/docs/merchant-of-record/introduction), Polar can refund an order on your behalf to prevent a chargeback, even if your policy is “no refunds”. Polar receives early warnings from the card networks before a dispute is filed and refunds some lower-value orders to stop it. The related subscription is canceled and the customer’s benefits are revoked.
These refunds use the reason `dispute_prevention`. The matching [dispute](/docs/features/disputes) shows as `prevented`. Keeping chargebacks low protects your account. See [Account reviews](/docs/merchant-of-record/account-reviews).

## Webhooks <a id="webhooks"></a>

| Event | When |
|---|---|
| `refund.created` | A refund is created |
| `refund.updated` | A refund’s status changes, for example to `succeeded` or `failed` |
| `order.refunded` | An order is refunded, fully or partially |
See [Webhook events](/docs/integrate/webhooks/events).

## From the CLI or your agent <a id="from-the-cli-or-your-agent"></a>

| Task | CLI | MCP operation |
|---|---|---|
| Refund an order | `polar refunds create --order-id <id> --reason <reason> --amount <cents>` | `refunds_create` |
| List refunds | `polar refunds list --order-id <id>` | `refunds_list` |

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Orders](/docs/features/orders) | Invoices, receipts and payment attempts |
| [Disputes](/docs/features/disputes) | Chargebacks and how to respond |
| [Fees](/docs/merchant-of-record/fees) | What Polar and the processor charge |
| [Refunds API](/docs/api-reference/current/refunds/create-refund) | Create and list refunds |
