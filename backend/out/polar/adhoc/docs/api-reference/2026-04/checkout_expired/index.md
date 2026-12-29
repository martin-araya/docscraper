---
title: checkout.expired - Polar
source_url: https://polar.sh/docs/api-reference/2026-04/checkout_expired
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:36.324650Z'
content_hash: f14e523dcc8e28585af6395ec9fd529deeadcd164a079a65f5c4be6482e90b62
breadcrumbs: []
parent: null
order: 315
license: null
---

Checkout

# checkout.expired <a id="page-title"></a>

Sent when a checkout expires.
This event fires when a checkout reaches its expiration time without being completed.
Developers can use this to send reminder emails or track checkout abandonment.
**Discord & Slack support:** Basic
WEBHOOK
checkout.expired
Example
```json
{
  "type": "checkout.expired",
  "timestamp": "2026-01-01T00:00:00.000000Z",
  "api_version": "<string>",
  "data": {
    "id": "<string>",
    "created_at": "2026-01-01T00:00:00.000000Z",
    "modified_at": "2026-01-01T00:00:00.000000Z",
    "payment_processor": "stripe",
    "client_secret": "<string>",
    "url": "<string>",
    "expires_at": "2026-01-01T00:00:00.000000Z",
    "success_url": "<string>",
    "return_url": "<string>",
    "embed_origin": "<string>",
    "amount": 123,
    "units": 123,
    "min_units": 123,
    "max_units": 123,
    "discount_amount": 123,
    "net_amount": 123,
    "tax_amount": 123,
    "total_amount": 123,
    "currency": "<string>",
    "allow_trial": true,
    "active_trial_interval_count": 123,
    "trial_end": "2026-01-01T00:00:00.000000Z",
    "organization_id": "<string>",
    "product_id": "<string>",
    "product_price_id": "<string>",
    "discount_id": "<string>",
    "allow_discount_codes": true,
    "require_billing_address": true,
    "is_discount_applicable": true,
    "is_free_product_price": true,
    "is_payment_required": true,
    "is_payment_setup_required": true,
    "is_payment_form_required": true,
    "customer_id": "<string>",
    "is_business_customer": true,
    "customer_name": "<string>",
    "customer_email": "<string>",
    "customer_ip_address": "<string>",
    "customer_billing_name": "<string>",
    "customer_billing_address": {
      "country": "US",
      "line1": "<string>",
      "line2": "<string>",
      "postal_code": "<string>",
      "city": "<string>",
      "state": "<string>"
    },
    "customer_tax_id": "<string>",
    "payment_method_type": "<string>",
    "payment_processor_metadata": {},
    "billing_address_fields": {},
    "trial_interval_count": 123,
    "metadata": {},
    "external_customer_id": "<string>",
    "products": [
      {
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
        "prices": [
          {
            "created_at": "2026-01-01T00:00:00.000000Z",
            "modified_at": "2026-01-01T00:00:00.000000Z",
            "id": "<string>",
            "amount_type": "fixed",
            "price_currency": "<string>",
            "is_archived": true,
            "product_id": "<string>",
            "type": "recurring",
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
            "organization_id": "<string>"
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
        ]
      }
    ],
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
      "prices": [
        {
          "created_at": "2026-01-01T00:00:00.000000Z",
          "modified_at": "2026-01-01T00:00:00.000000Z",
          "id": "<string>",
          "amount_type": "fixed",
          "price_currency": "<string>",
          "is_archived": true,
          "product_id": "<string>",
          "type": "recurring",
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
          "organization_id": "<string>"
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
      ]
    },
    "product_price": {
      "created_at": "2026-01-01T00:00:00.000000Z",
      "modified_at": "2026-01-01T00:00:00.000000Z",
      "id": "<string>",
      "amount_type": "fixed",
      "price_currency": "<string>",
      "is_archived": true,
      "product_id": "<string>",
      "type": "recurring",
      "price_amount": 123
    },
    "prices": {},
    "discount": {
      "amount": 1000,
      "currency": "usd",
      "amounts": {
        "eur": 900,
        "usd": 1000
      },
      "id": "<string>",
      "name": "<string>",
      "code": "<string>"
    },
    "subscription_id": "<string>",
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
    ],
    "customer_metadata": {},
    "custom_field_data": {},
    "seats": 123,
    "min_seats": 123,
    "max_seats": 123,
    "locale": "<string>"
  }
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

Sent when a checkout expires.
This event fires when a checkout reaches its expiration time without being completed.
Developers can use this to send reminder emails or track checkout abandonment.
Discord & Slack support: Basic
type
string
required
Allowed value: 
`"checkout.expired"`
Example:
`"checkout.expired"`
timestamp
string\<date-time\>
required
Example:
`"2026-01-01T00:00:00.000000Z"`
api_version
string
required
data
Checkout · object
required
Checkout session data retrieved using an access token.
> **Show child attributes**

#### Response
200
application/json

Successful Response
