---
title: order.created - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/order_created
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:31.087008Z'
content_hash: 635ea554c61c8ed1cc969c225bddca13e532e3505c3031eb3d2604d1f2fd5ee4
breadcrumbs: []
parent: null
order: 781
license: null
---

Orders

# order.created <a id="page-title"></a>

Sent when a new order is created.
A new order is created when:
- A customer purchases a one-time product. In this case, `billing_reason` is set to `purchase`.
- A customer starts a subscription. In this case, `billing_reason` is set to `subscription_create`.
- A subscription is renewed. In this case, `billing_reason` is set to `subscription_cycle`.
- A subscription is upgraded or downgraded with an immediate proration invoice. In this case, `billing_reason` is set to `subscription_update`.

>
> \[!WARNING\]
The order might not be paid yet, so the `status` field might be `pending`.

**Discord & Slack support:** Full
WEBHOOK
order.created
Example
```json
{
  "type": "order.created",
  "timestamp": "2026-01-01T00:00:00.000000Z",
  "api_version": "<string>",
  "data": {
    "id": "<string>",
    "created_at": "2026-01-01T00:00:00.000000Z",
    "modified_at": "2026-01-01T00:00:00.000000Z",
    "status": "paid",
    "paid": true,
    "subtotal_amount": 10000,
    "discount_amount": 1000,
    "net_amount": 9000,
    "tax_amount": 720,
    "total_amount": 9720,
    "applied_balance_amount": 0,
    "due_amount": 0,
    "refunded_amount": 0,
    "refunded_tax_amount": 0,
    "currency": "usd",
    "billing_name": "<string>",
    "billing_address": {
      "country": "US",
      "line1": "<string>",
      "line2": "<string>",
      "postal_code": "<string>",
      "city": "<string>",
      "state": "<string>"
    },
    "tax_id": {
      "[0]": "<string>"
    },
    "invoice_number": "<string>",
    "is_invoice_generated": true,
    "receipt_number": "<string>",
    "units": 123,
    "customer_id": "<string>",
    "product_id": "<string>",
    "discount_id": "<string>",
    "subscription_id": "<string>",
    "checkout_id": "<string>",
    "metadata": {},
    "platform_fee_amount": 500,
    "platform_fee_currency": "usd",
    "customer": {
      "id": "992fae2a-2a17-4b7a-8d9e-e287cf90131b",
      "created_at": "2026-01-01T00:00:00.000000Z",
      "modified_at": "2026-01-01T00:00:00.000000Z",
      "metadata": {},
      "email_verified": true,
      "type": "individual",
      "name": "John Doe",
      "billing_name": "John Doe",
      "billing_address": {
        "country": "US",
        "line1": "<string>",
        "line2": "<string>",
        "postal_code": "<string>",
        "city": "<string>",
        "state": "<string>"
      },
      "tax_id": {
        "[0]": "<string>"
      },
      "organization_id": "1dbfc517-0bbf-4301-9ba8-555ca42b9737",
      "deleted_at": "2026-01-01T00:00:00.000000Z",
      "first_user_event_at": "2026-01-01T00:00:00.000000Z",
      "avatar_url": "https://www.gravatar.com/avatar/xxx?d=404",
      "external_id": "usr_1337",
      "email": "customer@example.com",
      "locale": "<string>",
      "default_payment_method_id": "<string>"
    },
    "product": {
      "metadata": {},
      "id": "<string>",
      "created_at": "2026-01-01T00:00:00.000000Z",
      "modified_at": "2026-01-01T00:00:00.000000Z",
      "trial_interval_count": 123,
      "name": "<string>",
      "description": "<string>",
      "recurring_interval_count": 123,
      "meter_interval_count": 123,
      "is_recurring": true,
      "is_archived": true,
      "organization_id": "<string>",
      "catalog_id": "<string>",
      "is_current": true
    },
    "discount": {
      "amounts": {
        "eur": 900,
        "usd": 1000
      },
      "created_at": "2026-01-01T00:00:00.000000Z",
      "modified_at": "2026-01-01T00:00:00.000000Z",
      "id": "<string>",
      "metadata": {},
      "name": "<string>",
      "code": "<string>",
      "starts_at": "2026-01-01T00:00:00.000000Z",
      "ends_at": "2026-01-01T00:00:00.000000Z",
      "max_redemptions": 123,
      "max_redemptions_per_customer": 123,
      "redemptions_count": 123,
      "organization_id": "1dbfc517-0bbf-4301-9ba8-555ca42b9737"
    },
    "subscription": {
      "metadata": {},
      "created_at": "2026-01-01T00:00:00.000000Z",
      "modified_at": "2026-01-01T00:00:00.000000Z",
      "id": "<string>",
      "amount": 10000,
      "currency": "usd",
      "recurring_interval": "month",
      "recurring_interval_count": 123,
      "status": "active",
      "current_period_start": "2026-01-01T00:00:00.000000Z",
      "current_period_end": "2026-01-01T00:00:00.000000Z",
      "current_meter_period_start": "2026-01-01T00:00:00.000000Z",
      "current_meter_period_end": "2026-01-01T00:00:00.000000Z",
      "trial_start": "2026-01-01T00:00:00.000000Z",
      "trial_end": "2026-01-01T00:00:00.000000Z",
      "cancel_at_period_end": true,
      "canceled_at": "2026-01-01T00:00:00.000000Z",
      "started_at": "2026-01-01T00:00:00.000000Z",
      "ends_at": "2026-01-01T00:00:00.000000Z",
      "ended_at": "2026-01-01T00:00:00.000000Z",
      "pause_at_period_end": true,
      "paused_at": "2026-01-01T00:00:00.000000Z",
      "resumes_at": "2026-01-01T00:00:00.000000Z",
      "customer_id": "<string>",
      "product_id": "<string>",
      "discount_id": "<string>",
      "checkout_id": "<string>",
      "units": 123,
      "customer_cancellation_comment": "<string>",
      "past_due_at": "2026-01-01T00:00:00.000000Z",
      "seats": 123
    },
    "items": [
      {
        "created_at": "2026-01-01T00:00:00.000000Z",
        "modified_at": "2026-01-01T00:00:00.000000Z",
        "id": "<string>",
        "label": "Pro Plan",
        "amount": 10000,
        "tax_amount": 720,
        "proration": false,
        "product_price_id": "<string>",
        "start_timestamp": "2026-01-01T00:00:00.000000Z",
        "end_timestamp": "2026-01-01T00:00:00.000000Z"
      }
    ],
    "description": "Pro Plan",
    "seats": 123,
    "next_payment_attempt_at": "2026-01-01T00:00:00.000000Z",
    "custom_field_data": {}
  },
  "event_id": "3c90c3cc-0d44-4b50-8888-8dd25736052a"
}
```
422

```json
{
  "detail": [
    {
      "loc": [
        "<string>"
      ],
      "msg": "<string>",
      "type": "<string>",
      "input": "<unknown>",
      "ctx": {}
    }
  ]
}
```

#### Body
application/json

Sent when a new order is created.
A new order is created when:
- A customer purchases a one-time product. In this case, `billing_reason` is set to `purchase`.
- A customer starts a subscription. In this case, `billing_reason` is set to `subscription_create`.
- A subscription is renewed. In this case, `billing_reason` is set to `subscription_cycle`.
- A subscription is upgraded or downgraded with an immediate proration invoice. In this case, `billing_reason` is set to `subscription_update`.

>
> \[!WARNING\]
The order might not be paid yet, so the `status` field might be `pending`.

Discord & Slack support: Full
type
string
required
Allowed value: 
`"order.created"`
Example:
`"order.created"`
timestamp
string\<date-time\>
required
Example:
`"2026-01-01T00:00:00.000000Z"`
api_version
string
required
data
Order · object
required
> **Show child attributes**
event_id
string\<uuid\>

The ID of the event. Use it to discard duplicate deliveries.
#### Response
200
application/json

Successful Response
