---
title: Recovering failed payments - Polar
source_url: https://polar.sh/docs/features/subscriptions/failed-payments
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:27.241946Z'
content_hash: d1eee87a9dfac713b42b8133153fd204186781e3ea8c6cf58480340ad912fd8c
breadcrumbs: []
parent: null
order: 112
license: null
---

Subscriptions

# Recovering failed payments <a id="page-title"></a>

What happens when a renewal payment fails: the past\_due status, Polar’s retry schedule, the benefit grace period, and how you and your customers recover.
When a subscription renews, Polar starts the next billing cycle, creates the order and charges the customer’s saved payment method. If the charge fails, the subscription moves to **Past due** (`past_due`) and Polar retries it on a schedule, a process called **dunning**, instead of ending it right away.
## What happens when a renewal fails <a id="what-happens-when-a-renewal-fails"></a>

1. The subscription moves from **Active** (`active`) to **Past due** (`past_due`), and `past_due_at` records when.
2. Polar emails the customer with a link to the [Customer Portal](/docs/features/customer-portal/introduction), where they can update their payment method or retry the payment.
3. The renewal order stays open, with `next_payment_attempt_at` set to the next retry.
Polar then retries on a fixed schedule, counted from the first failure:

| Retry | Delay from previous | Time since first failure |
|---|---|---|
| 1st | 2 days | 2 days |
| 2nd | 5 days | 7 days |
| 3rd | 7 days | 14 days |
| 4th | 7 days | 21 days |
If a retry succeeds, the order is paid. The subscription returns to `active` once all its open orders are paid. A `past_due` subscription keeps renewing, so there can be more than one.
If every retry fails, Polar **revokes** the subscription: it moves to **Canceled** (`canceled`) and benefits are revoked.
When the card is declined in a way that won’t recover, such as `lost_card`, Polar skips the retries in between and makes one last attempt at the 21-day mark. The customer can still add a new card before then.
The `subscription.past_due` webhook fires when the subscription enters `past_due`, and `subscription.updated` on every status change. See [Webhook events](/docs/integrate/webhooks/events).

## Benefit revocation grace period <a id="benefit-revocation-grace-period"></a>
By default, benefits are revoked as soon as the subscription becomes `past_due`. A grace period keeps them granted for a while, so one expired card doesn’t lock a paying customer out while they fix it.
Set it under **Settings → Subscriptions → Grace period for benefit revocation**. The API field is `subscription_settings.benefit_revocation_grace_period` on the organization, in days.

| Option | `benefit_revocation_grace_period` |
|---|---|
| **Immediately** (default) | `0` |
| **After 2 Days** | `2` |
| **After 7 Days** | `7` |
| **After 14 Days** | `14` |
| **After 21 Days** | `21`, the whole retry schedule |
The grace period counts from `past_due_at`. During it, the subscription is still `past_due`, so your app can tell the difference, but the customer keeps their benefits. When it runs out, or the subscription is revoked, benefits are revoked.

> [!NOTE]
> The grace period only delays benefit revocation. It doesn’t change the retry schedule or keep the subscription `active`. To treat past-due customers differently in your app, for example with a banner, check for `status === "past_due"` in [customer state](/docs/integrate/customer-state) or the `subscription.updated` webhook.

## How customers recover <a id="how-customers-recover"></a>
From the [Customer Portal](/docs/features/customer-portal/introduction), a customer can:

- **Update their payment method.** Polar retries the open orders with the new card right away instead of waiting for the next scheduled attempt.
- **Retry the payment** on the failed order, up to 5 times per order.
Link to the Customer Portal from your app when a customer is `past_due`. See [Customer Portal](/docs/features/customer-portal/introduction) for how to create a portal link.

## What you can do <a id="what-you-can-do"></a>
In the dashboard, open the subscription from **Sales → Subscriptions**. Its **Activity** shows **Payment failed**, each **Retry failed** and the next **Payment retry**.

- **Find past-due subscriptions** and inspect the failed attempts and their decline reasons.
- **[Reschedule the renewal](/docs/features/subscriptions/manage#reschedule-the-next-renewal)** once the subscription is `active` again. A `past_due` subscription can’t be rescheduled.
- **[Revoke the subscription](/docs/features/subscriptions/manage#revoke-now)** if you don’t want to keep trying.

<!-- tab: CLI -->

```bash
polar subscriptions list --status past_due

# Failed payment attempts for one customer
polar payments list --customer-id $CUSTOMER_ID --status failed
```
<!-- tab: Prompt -->

```text
List my past-due subscriptions in my Polar sandbox organization, with each customer's email and the decline reason of their last failed payment.
```
TypeScript
Python
cURL

```javascript
const pastDue = await polar.subscriptions.list({ status: "past_due" });

const failedPayments = await polar.payments.list({
  customer_id: customerId,
  status: "failed",
});
```

```python
past_due = polar.subscriptions.list(status="past_due")

failed_payments = polar.payments.list(customer_id=customer_id, status="failed")
```

```bash
curl -G https://sandbox-api.polar.sh/v1/subscriptions/ \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -d status=past_due

curl -G https://sandbox-api.polar.sh/v1/payments/ \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -d customer_id=$CUSTOMER_ID \
  -d status=failed
```
The examples use the sandbox client from the [quickstart overview](/docs/quickstart/overview#prerequisites), on API version `2026-10`.

## Usage billed on its own order <a id="usage-billed-on-its-own-order"></a>
When a subscription bills metered usage on a separate order at the end of a meter period, a failed payment on that order follows the same retry schedule but doesn’t move the subscription to `past_due`. If the retries run out, the order is voided. See [Billing](/docs/features/usage-based-billing/billing).

## Customer emails <a id="customer-emails"></a>
Two [customer notification emails](/docs/features/subscriptions/introduction#customer-notification-emails) help prevent and recover failed payments. Both are under **Settings → Customer Notifications → Renewals**:

- **Subscription past due**, sent when a renewal payment fails.
- **Card expiring**, sent before the card backing an active subscription expires.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Orders & subscriptions](/docs/concepts/orders-and-subscriptions) | Subscription statuses and when benefits are revoked |
| [Managing subscriptions](/docs/features/subscriptions/manage) | Reschedule, cancel or revoke |
| [Customer Portal](/docs/features/customer-portal/introduction) | Where customers update their payment method |
| [Payments API](/docs/api-reference/current/payments/list-payments) | Payment attempts and decline reasons |
