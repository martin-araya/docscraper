---
title: subscription.migrated - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/subscription_migrated
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:10.911540Z'
content_hash: e25b74a026e774a2fa3ca6088d49e904789f14c535ee4370081db91c4d92ab8c
breadcrumbs: []
parent: null
order: 780
license: null
---

Subscriptions

# subscription.migrated <a id="page-title"></a>

Sent when Polar takes over billing of a subscription migrated from another provider.
This fires at cutover, once the subscription is live on Polar. `provider`
and `provider_subscription_id` identify the subscription on the billing
provider so you can correlate the two.
**Discord & Slack support:** Basic
WEBHOOK
subscription.migrated
Example
```json
{
  "type": "subscription.migrated",
  "timestamp": "2026-01-01T00:00:00.000000Z",
  "api_version": "<string>",
  "data": {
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
    "metadata": {},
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
      "trial_payment_setup_required": true,
      "catalog_id": "<string>",
      "is_current": true,
      "external_id": "ext_1337",
      "metadata": {},
      "is_deletable": true,
      "prices": [
        {
          "created_at": "2026-01-01T00:00:00.000000Z",
          "modified_at": "2026-01-01T00:00:00.000000Z",
          "id": "<string>",
          "amount_type": "fixed",
          "price_currency": "<string>",
          "is_archived": true,
          "product_id": "<string>",
          "price_amount": 123
        }
      ],
      "benefits": [
        {
          "id": "<string>",
          "created_at": "2026-01-01T00:00:00.000000Z",
          "modified_at": "2026-01-01T00:00:00.000000Z",
          "type": "custom",
          "description": "<string>",
          "selectable": true,
          "deletable": true,
          "is_deleted": true,
          "organization_id": "<string>",
          "external_id": "ext_1337",
          "metadata": {},
          "catalog_id": "<string>",
          "is_current": true,
          "properties": {
            "note": "<string>"
          }
        }
      ],
      "medias": [
        {
          "id": "<string>",
          "organization_id": "<string>",
          "name": "<string>",
          "path": "<string>",
          "mime_type": "<string>",
          "size": 123,
          "storage_version": "<string>",
          "checksum_etag": "<string>",
          "checksum_sha256_base64": "<string>",
          "checksum_sha256_hex": "<string>",
          "last_modified_at": "2026-01-01T00:00:00.000000Z",
          "version": "<string>",
          "service": "product_media",
          "is_uploaded": true,
          "created_at": "2026-01-01T00:00:00.000000Z"
        }
      ],
      "attached_custom_fields": [
        {
          "custom_field_id": "<string>",
          "custom_field": {
            "created_at": "2026-01-01T00:00:00.000000Z",
            "modified_at": "2026-01-01T00:00:00.000000Z",
            "id": "<string>",
            "metadata": {},
            "type": "text",
            "slug": "<string>",
            "name": "<string>",
            "organization_id": "1dbfc517-0bbf-4301-9ba8-555ca42b9737",
            "catalog_id": "<string>",
            "is_current": true,
            "properties": {
              "form_label": "<string>",
              "form_help_text": "<string>",
              "form_placeholder": "<string>",
              "textarea": true,
              "min_length": 1073741823,
              "max_length": 1073741823
            }
          },
          "order": 123,
          "required": true
        }
      ]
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
    "prices": [
      {
        "created_at": "2026-01-01T00:00:00.000000Z",
        "modified_at": "2026-01-01T00:00:00.000000Z",
        "id": "<string>",
        "amount_type": "fixed",
        "price_currency": "<string>",
        "is_archived": true,
        "product_id": "<string>",
        "price_amount": 123
      }
    ],
    "meters": [
      {
        "created_at": "2026-01-01T00:00:00.000000Z",
        "modified_at": "2026-01-01T00:00:00.000000Z",
        "id": "<string>",
        "consumed_units": 25,
        "credited_units": 100,
        "amount": 0,
        "meter_id": "d498a884-e2cd-4d3e-8002-f536468a8b22",
        "meter": {
          "external_id": "ext_1337",
          "metadata": {},
          "created_at": "2026-01-01T00:00:00.000000Z",
          "modified_at": "2026-01-01T00:00:00.000000Z",
          "id": "<string>",
          "name": "<string>",
          "filter": {
            "clauses": [
              {
                "property": "<string>",
                "value": "<string>"
              }
            ]
          },
          "aggregation": {
            "func": "count"
          },
          "organization_id": "<string>",
          "catalog_id": "<string>",
          "is_current": true,
          "custom_label": "<string>",
          "custom_multiplier": 123,
          "archived_at": "2026-01-01T00:00:00.000000Z"
        }
      }
    ],
    "pending_update": {
      "created_at": "2026-01-01T00:00:00.000000Z",
      "modified_at": "2026-01-01T00:00:00.000000Z",
      "id": "<string>",
      "applies_at": "2026-01-01T00:00:00.000000Z",
      "product_id": "<string>",
      "seats": 123,
      "units": 123,
      "discount_id": "<string>",
      "discount_unset": true
    },
    "past_due_at": "2026-01-01T00:00:00.000000Z",
    "seats": 123,
    "custom_field_data": {}
  },
  "provider": "stripe",
  "provider_subscription_id": "sub_1Sabc2Def3Ghi",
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

Sent when Polar takes over billing of a subscription migrated from another provider.
This fires at cutover, once the subscription is live on Polar. `provider`
and `provider_subscription_id` identify the subscription on the billing
provider so you can correlate the two.
Discord & Slack support: Basic
type
string
required
Allowed value: 
`"subscription.migrated"`
Example:
`"subscription.migrated"`
timestamp
string\<date-time\>
required
Example:
`"2026-01-01T00:00:00.000000Z"`
api_version
string
required
data
Subscription · object
required
> **Show child attributes**
provider
string
required

The billing provider the subscription was migrated from.
Example:
`"stripe"`
provider_subscription_id
string
required
The identifier of the subscription on the billing provider.
Example:
`"sub_1Sabc2Def3Ghi"`
event_id
string\<uuid\>
The ID of the event. Use it to discard duplicate deliveries.
#### Response
200
application/json

Successful Response
