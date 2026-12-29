---
title: Managing subscriptions - Polar
source_url: https://polar.sh/docs/features/subscriptions/manage
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:24.820943Z'
content_hash: 3013dedbb9cd9ad904f0fb60d18887193170ddf9f85a32ce7f2aea45eba7e6a5
breadcrumbs: []
parent: null
order: 109
license: null
---

Subscriptions

# Managing subscriptions <a id="page-title"></a>

Change a subscription’s plan, seats, units, discount, trial or renewal date, or pause, cancel or revoke it, from the dashboard, CLI, an agent or the API.
After a subscription starts, you can change what the customer pays for and when, or end it. Every change on this page is one call to [Update Subscription](/docs/api-reference/current/subscriptions/update-subscription) (`PATCH /v1/subscriptions/{id}`), except revoking, which has its own endpoint.
Customers can make some of these changes themselves from the [Customer Portal](/docs/features/customer-portal/introduction). See [What customers can do](#what-customers-can-do).
The code examples use the sandbox client from the [quickstart overview](/docs/quickstart/overview#prerequisites), on API version `2026-10`. The cURL examples read the subscription ID from `$SUBSCRIPTION_ID`.
## Where to find each action in the dashboard <a id="where-to-find-each-action-in-the-dashboard"></a>
Open **Sales → Subscriptions** and select a subscription. Changes live in two places:

| Where | Action | Shown when |
|---|---|---|
| **Update Subscription** → **Plan** | **New product**, **Proration behavior** and **Discount** | Always. **Proration behavior** shows when you pick a new product outside a trial |
| **Update Subscription** → **Trial** | **Trial End Date**, **Update trial end date**, **End trial now** | The subscription is **Trialing** |
| **Update Subscription** → **Billing Period** | **Billing Period End Date** | The subscription is **Active** |
| **Update Subscription** → **Seats** | **Total seats** and **Proration behavior** | The subscription is seat-based and **Active** or **Trialing** |
| Actions menu | **Cancel Subscription** or **Uncancel** | The subscription hasn’t ended |
| Actions menu | **Pause Subscription**, **Cancel Scheduled Pause** or **Resume Now** | Active and not canceling, or paused |
| **Scheduled update** | **Cancel scheduled change** | A change is scheduled for the next cycle |
The **Plan** tab previews the charge or credit before you confirm. The subscription page also lists its orders, **Metadata** and **Activity**. Unit changes and metadata edits aren’t in the dashboard. Use the CLI, an agent or the API.

## Change the plan <a id="change-the-plan"></a>
Move a subscription to another recurring product to upgrade or downgrade it.

<!-- tab: CLI -->

```bash
polar subscriptions update $SUBSCRIPTION_ID \
  --product-id $PRODUCT_ID --proration-behavior prorate
```
<!-- tab: Prompt -->

```text
Move Jane's (jane@example.com) subscription to the Pro Yearly product in my Polar sandbox organization and prorate the difference on the next invoice.
```
TypeScript
Python
cURL

```javascript
const subscription = await polar.subscriptions.update(subscriptionId, {
  product_id: productId,
  proration_behavior: "prorate",
});
```

```python
subscription = polar.subscriptions.update(
    subscription_id,
    product_id=product_id,
    proration_behavior="prorate",
)
```

```bash
curl -X PATCH https://sandbox-api.polar.sh/v1/subscriptions/$SUBSCRIPTION_ID \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{ "product_id": "'"$PRODUCT_ID"'", "proration_behavior": "prorate" }'
```
The [proration behavior](/docs/features/subscriptions/proration) decides when the change applies and how the difference is billed. **Prorate & charge now** (`invoice`) and **Prorate on next invoice** (`prorate`) apply it now. **Charge full amount & reset cycle** (`reset`) also applies it now, but isn’t available to every organization. **Schedule for next cycle** (`next_period`) schedules it for the next cycle. Leave it out to use your organization’s default.

> [!NOTE]
> `auto` (prorate upgrades, schedule downgrades) is available from API version 2027-01. See [Update Subscription](/docs/api-reference/next/subscriptions/update-subscription). The CLI and the `2026-10` SDKs don’t accept it. Agents using the MCP server can, because it calls `2027-01`.
The new product must:

- Exist in your organization and not be archived.
- Be recurring, with a price in the subscription’s currency.
- Not use a pay-what-you-want (custom) price.
And the subscription must not be canceled, scheduled to cancel or `trial_ended`. Uncancel it first.
**Seat-based products.** You can move a non-seat subscription to a seat-based product: the customer becomes a `team` customer and takes a seat. That change must apply now, so `next_period` isn’t allowed. You can’t move a seat-based subscription back to a non-seat product.
**Unit-based products.** You can move a subscription between unit-based and other products in both directions. Moving to a unit-based product starts at its minimum quantity and must apply now, so `next_period` isn’t allowed. Moving away from one drops the quantity, and the unused time on the old units is prorated like any other product change.
**During a trial.** The trial carries over, with its end recalculated from the new product’s trial length and the original `trial_start`. If the new product has no trial, or it would already be over, the trial ends and a paid cycle starts on the new product.
**Discounts carry over.** The current discount stays on the new product unless you also send `discount_id: null`.

## Change seats <a id="change-seats"></a>
Change how many seats a [seat-based subscription](/docs/features/seat-based-pricing) pays for. Proration works like a plan change: `next_period` schedules the new count for the next cycle.

<!-- tab: CLI -->

```bash
polar subscriptions update $SUBSCRIPTION_ID --seats 25 --proration-behavior invoice
```
<!-- tab: Prompt -->

```text
Set Jane's (jane@example.com) team subscription to 25 seats and charge the difference now.
```
TypeScript
Python
cURL

```javascript
await polar.subscriptions.update(subscriptionId, {
  seats: 25,
  proration_behavior: "invoice",
});
```

```python
polar.subscriptions.update(subscription_id, seats=25, proration_behavior="invoice")
```

```bash
curl -X PATCH https://sandbox-api.polar.sh/v1/subscriptions/$SUBSCRIPTION_ID \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{ "seats": 25, "proration_behavior": "invoice" }'
```
The count can’t go below the price’s minimum seats. Seat changes aren’t allowed on a canceled, canceling or `trial_ended` subscription.

## Change units <a id="change-units"></a>
Change the quantity on a [unit-based subscription](/docs/features/unit-based-pricing). It takes `proration_behavior` like seats.

> [!NOTE]
> Not available in the dashboard. Use the CLI, an agent or the API.

<!-- tab: CLI -->

```bash
polar subscriptions update $SUBSCRIPTION_ID --units 10
```
<!-- tab: Prompt -->

```text
Change Jane's (jane@example.com) subscription to 10 units.
```
TypeScript
Python
cURL

```javascript
await polar.subscriptions.update(subscriptionId, { units: 10 });
```

```python
polar.subscriptions.update(subscription_id, units=10)
```

```bash
curl -X PATCH https://sandbox-api.polar.sh/v1/subscriptions/$SUBSCRIPTION_ID \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{ "units": 10 }'
```

## Apply or remove a discount <a id="apply-or-remove-a-discount"></a>
Set `discount_id` to attach a [discount](/docs/features/discounts), or to `null` to remove the current one. The change applies from the next billing cycle and doesn’t re-bill the current period.

<!-- tab: CLI -->

```bash
polar subscriptions update $SUBSCRIPTION_ID --discount-id $DISCOUNT_ID

# Remove the discount
polar subscriptions update $SUBSCRIPTION_ID --discount-id null
```
<!-- tab: Prompt -->

```text
Apply the LAUNCH20 discount to Jane's (jane@example.com) subscription.
```
TypeScript
Python
cURL

```javascript
await polar.subscriptions.update(subscriptionId, { discount_id: discountId });
```

```python
polar.subscriptions.update(subscription_id, discount_id=discount_id)
```

```bash
curl -X PATCH https://sandbox-api.polar.sh/v1/subscriptions/$SUBSCRIPTION_ID \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{ "discount_id": "'"$DISCOUNT_ID"'" }'
```
Leaving `discount_id` out keeps the current discount, even when the same request changes the product.

> [!NOTE]
> From API version 2027-01, a discount removal scheduled with a `next_period` plan change shows as `pending_update.discount_unset: true`. There, `discount_id: null` on the pending update means the current discount stays.

## Extend or end a trial <a id="extend-or-end-a-trial"></a>
Set `trial_end` to a new date to extend a [trial](/docs/features/subscriptions/trials), or to `"now"` to end it and charge the first cycle right away. If that charge fails, the subscription stays `trialing` with its original end date.
You can also start a trial on an `active` subscription through the CLI, an agent or the API. The new `trial_end` must be after the current period end. The subscription moves to `trialing` and the next charge moves to that date.

<!-- tab: CLI -->

```bash
polar subscriptions update $SUBSCRIPTION_ID --trial-end 2026-12-15T00:00:00Z

# End the trial and charge now
polar subscriptions update $SUBSCRIPTION_ID --trial-end now
```
<!-- tab: Prompt -->

```text
Extend Jane's (jane@example.com) trial until December 15, 2026.
```
TypeScript
Python
cURL

```javascript
await polar.subscriptions.update(subscriptionId, {
  trial_end: "2026-12-15T00:00:00Z",
});
```

```python
polar.subscriptions.update(subscription_id, trial_end="2026-12-15T00:00:00Z")
```

```bash
curl -X PATCH https://sandbox-api.polar.sh/v1/subscriptions/$SUBSCRIPTION_ID \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{ "trial_end": "2026-12-15T00:00:00Z" }'
```

## Reschedule the next renewal <a id="reschedule-the-next-renewal"></a>
Set `current_billing_period_end` to move the renewal date, for example to line several subscriptions up on the same day or to give a customer extra time. The new date can be earlier or later than the current period end, as long as it’s in the future. The subscription must be `active`.
If the subscription is set to cancel at period end, it ends on the new date instead.

<!-- tab: CLI -->

```bash
polar subscriptions update $SUBSCRIPTION_ID \
  --current-billing-period-end 2027-01-15T00:00:00Z
```
<!-- tab: Prompt -->

```text
Move the next renewal of Jane's (jane@example.com) subscription to January 15, 2027.
```
TypeScript
Python
cURL

```javascript
await polar.subscriptions.update(subscriptionId, {
  current_billing_period_end: "2027-01-15T00:00:00Z",
});
```

```python
polar.subscriptions.update(
    subscription_id,
    current_billing_period_end="2027-01-15T00:00:00Z",
)
```

```bash
curl -X PATCH https://sandbox-api.polar.sh/v1/subscriptions/$SUBSCRIPTION_ID \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{ "current_billing_period_end": "2027-01-15T00:00:00Z" }'
```

## Clear a scheduled change <a id="clear-a-scheduled-change"></a>
A `next_period` change waits in the subscription’s `pending_update` until the next cycle. Any new update replaces it. To drop it without making another change, set `pending_update` to `null`.

<!-- tab: CLI -->

```bash
polar subscriptions update $SUBSCRIPTION_ID --pending-update null
```
<!-- tab: Prompt -->

```text
Cancel the scheduled plan change on Jane's (jane@example.com) subscription.
```
TypeScript
Python
cURL

```javascript
await polar.subscriptions.update(subscriptionId, { pending_update: null });
```

```python
polar.subscriptions.update(subscription_id, pending_update=None)
```

```bash
curl -X PATCH https://sandbox-api.polar.sh/v1/subscriptions/$SUBSCRIPTION_ID \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{ "pending_update": null }'
```

## Update metadata <a id="update-metadata"></a>
Store your own key-value data on a subscription with `metadata`. It doesn’t change billing. The dashboard shows it under **Metadata** on the subscription page, but can’t edit it.
TypeScript
Python
cURL

```javascript
await polar.subscriptions.update(subscriptionId, {
  metadata: { workspace_id: "ws_123" },
});
```

```python
polar.subscriptions.update(subscription_id, metadata={"workspace_id": "ws_123"})
```

```bash
curl -X PATCH https://sandbox-api.polar.sh/v1/subscriptions/$SUBSCRIPTION_ID \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{ "metadata": { "workspace_id": "ws_123" } }'
```
From the CLI: `polar subscriptions update $SUBSCRIPTION_ID --metadata '{"workspace_id": "ws_123"}'`.

## Pause and resume <a id="pause-and-resume"></a>
Pausing stops billing without ending the subscription. The customer keeps the same subscription and payment method for when they come back.

### Pause at period end <a id="pause-at-period-end"></a>
Setting `pause_at_period_end` keeps the subscription `active`, with its benefits, until `current_period_end`. Then it moves to `paused`: benefits are revoked and no orders are created. Pausing never charges the customer and never takes effect mid-period.
Pass `resumes_at` to resume automatically on that date. It must be after the current period end. Leave it out to pause until you resume by hand.
You can only pause an `active` subscription that isn’t set to cancel or already set to pause.

<!-- tab: CLI -->

```bash
polar subscriptions update $SUBSCRIPTION_ID \
  --pause-at-period-end --resumes-at 2027-03-01T00:00:00Z
```
<!-- tab: Prompt -->

```text
Pause Jane's (jane@example.com) subscription at the end of this period and resume it on March 1, 2027.
```
TypeScript
Python
cURL

```javascript
await polar.subscriptions.update(subscriptionId, {
  pause_at_period_end: true,
  resumes_at: "2027-03-01T00:00:00Z",
});
```

```python
polar.subscriptions.update(
    subscription_id,
    pause_at_period_end=True,
    resumes_at="2027-03-01T00:00:00Z",
)
```

```bash
curl -X PATCH https://sandbox-api.polar.sh/v1/subscriptions/$SUBSCRIPTION_ID \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{ "pause_at_period_end": true, "resumes_at": "2027-03-01T00:00:00Z" }'
```
To cancel a scheduled pause before it takes effect, set `pause_at_period_end` to `false`. In the dashboard, click **Cancel Scheduled Pause** in the actions menu. From the CLI, pass `--data '{"pause_at_period_end": false}'`.

### Resume <a id="resume"></a>
Resuming takes effect now: the subscription moves back to `active`, a new billing period starts today and the customer is charged right away with the saved payment method. An automatic resume on `resumes_at` does the same.

<!-- tab: CLI -->

```bash
polar subscriptions update $SUBSCRIPTION_ID --resume true
```
<!-- tab: Prompt -->

```text
Resume Jane's (jane@example.com) paused subscription now.
```
TypeScript
Python
cURL

```javascript
await polar.subscriptions.update(subscriptionId, { resume: true });
```

```python
polar.subscriptions.update(subscription_id, resume=True)
```

```bash
curl -X PATCH https://sandbox-api.polar.sh/v1/subscriptions/$SUBSCRIPTION_ID \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{ "resume": true }'
```

## Cancel, uncancel or revoke <a id="cancel-uncancel-or-revoke"></a>
Both end the subscription. The difference is when.

- **Cancel at period end** keeps the subscription `active`, with its benefits, until `current_period_end`. No more renewals are created. You or the customer can uncancel until then.
- **Revoke** ends it now: the status moves to `canceled`, `ended_at` is set and benefits are revoked. It can’t be undone.

### Cancel at period end <a id="cancel-at-period-end"></a>
This is the option customers use from the [Customer Portal](/docs/features/customer-portal/introduction).

<!-- tab: CLI -->

```bash
polar subscriptions update $SUBSCRIPTION_ID \
  --cancel-at-period-end --customer-cancellation-reason too_expensive
```
<!-- tab: Prompt -->

```text
Cancel Jane's (jane@example.com) subscription at the end of the current period. She said it's too expensive.
```
TypeScript
Python
cURL

```javascript
await polar.subscriptions.update(subscriptionId, {
  cancel_at_period_end: true,
  customer_cancellation_reason: "too_expensive",
});
```

```python
polar.subscriptions.update(
    subscription_id,
    cancel_at_period_end=True,
    customer_cancellation_reason="too_expensive",
)
```

```bash
curl -X PATCH https://sandbox-api.polar.sh/v1/subscriptions/$SUBSCRIPTION_ID \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{ "cancel_at_period_end": true, "customer_cancellation_reason": "too_expensive" }'
```
`customer_cancellation_reason` is the **Customer Feedback** option in the dashboard. Add free text with `customer_cancellation_comment`, the **Comment** field.

| Dashboard | API `customer_cancellation_reason` |
|---|---|
| **Too Expensive** | `too_expensive` |
| **Missing Features** | `missing_features` |
| **Switched Service** | `switched_service` |
| **Unused** | `unused` |
| **Customer Service** | `customer_service` |
| **Low Quality** | `low_quality` |
| **Too Complicated** | `too_complex` |
| **Other** | `other` |
The same reasons make up the **Cancellations** charts under **Analytics → Metrics**.

> [!NOTE]
> Only set the reason and comment when they come from the customer, for example from a cancellation survey or a support conversation. Customers can see `customer_cancellation_comment` in their purchase history, so don’t put internal notes there.

### Uncancel <a id="uncancel"></a>
Reverse a cancellation at period end before the subscription ends. `cancel_at_period_end` is cleared, `ends_at` and `canceled_at` are unset, and the subscription renews as before. You can’t uncancel a subscription that has ended.

<!-- tab: CLI -->

```bash
polar subscriptions update $SUBSCRIPTION_ID --data '{"cancel_at_period_end": false}'
```
<!-- tab: Prompt -->

```text
Undo the scheduled cancellation on Jane's (jane@example.com) subscription.
```
TypeScript
Python
cURL

```javascript
await polar.subscriptions.update(subscriptionId, { cancel_at_period_end: false });
```

```python
polar.subscriptions.update(subscription_id, cancel_at_period_end=False)
```

```bash
curl -X PATCH https://sandbox-api.polar.sh/v1/subscriptions/$SUBSCRIPTION_ID \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10" \
  -H "Content-Type: application/json" \
  -d '{ "cancel_at_period_end": false }'
```

### Revoke now <a id="revoke-now"></a>
Use this when access must stop now: a terms-of-service violation, a chargeback, or a customer asking to stop immediately. Revoking doesn’t refund anything. Issue a [refund](/docs/features/refunds) separately if you need one.

> [!NOTE]
> Revoking can’t be undone. Cancel at period end if you might want to reverse it.

<!-- tab: CLI -->

```bash
polar subscriptions revoke $SUBSCRIPTION_ID
```
<!-- tab: Prompt -->

```text
Revoke Jane's (jane@example.com) subscription now.
```
TypeScript
Python
cURL

```javascript
await polar.subscriptions.revoke(subscriptionId);
```

```python
polar.subscriptions.revoke(subscription_id)
```

```bash
curl -X DELETE https://sandbox-api.polar.sh/v1/subscriptions/$SUBSCRIPTION_ID \
  -H "Authorization: Bearer $POLAR_ACCESS_TOKEN" \
  -H "Polar-Version: 2026-10"
```
To record a cancellation reason when revoking, use `PATCH` with `{ "revoke": true, "customer_cancellation_reason": "..." }` instead.

## What customers can do <a id="what-customers-can-do"></a>
The [Customer Portal](/docs/features/customer-portal/introduction) offers part of this page to customers. Some actions depend on your [portal settings](/docs/features/customer-portal/settings) under **Settings → Customer Portal**:

| Action | Available |
|---|---|
| Cancel at period end and uncancel | Always |
| Update the payment method | Always |
| Change plan | With **Enable subscription plan changes**. Only to products with `public` visibility |
| Change seats | With **Enable subscription seat management** |
| Change units | With **Enable subscription unit changes** |
| Pause and resume | With **Enable subscription pausing** |
| Add billing details to a **Trial ended** subscription and restart it | Always. See [Trials](/docs/features/subscriptions/trials#card-up-front-or-card-less) |
Revoking, discounts, trial changes, rescheduling the renewal and metadata are for you only.

## Learn more <a id="learn-more"></a>

| Resource | Description |
|---|---|
| [Orders & subscriptions](/docs/concepts/orders-and-subscriptions) | Statuses and when benefits are revoked |
| [Proration](/docs/features/subscriptions/proration) | How plan, seat and unit changes are billed |
| [Trials](/docs/features/subscriptions/trials) | Trial setup, reminders and `trial_ended` |
| [Failed payments](/docs/features/subscriptions/failed-payments) | Retries and recovery for `past_due` subscriptions |
| [`polar subscriptions`](/docs/integrate/cli/reference/subscriptions) | CLI reference |
| [Update Subscription](/docs/api-reference/current/subscriptions/update-subscription) · [Revoke Subscription](/docs/api-reference/current/subscriptions/revoke-subscription) | API reference |
