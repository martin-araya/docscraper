---
title: discount.deleted - Polar
source_url: https://polar.sh/docs/api-reference/2026-04/discount_deleted
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:51.456249Z'
content_hash: 86613b338beb346a85605acea9409b9af6691ac78c0f845fb3f1321b5ddb414a
breadcrumbs: []
parent: null
order: 348
license: null
---

Discounts

# discount.deleted <a id="page-title"></a>

Sent when a discount is deleted.
**Discord & Slack support:** Basic
WEBHOOK
discount.deleted
Example
```json
{
  "type": "discount.deleted",
  "timestamp": "2026-01-01T00:00:00.000000Z",
  "api_version": "<string>",
  "data": {
    "amount": 1000,
    "currency": "usd",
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
    "organization_id": "1dbfc517-0bbf-4301-9ba8-555ca42b9737",
    "products": [
      {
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
        "organization_id": "<string>"
      }
    ]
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

Sent when a discount is deleted.
Discord & Slack support: Basic
type
string
required
Allowed value: 
`"discount.deleted"`
Example:
`"discount.deleted"`
timestamp
string\<date-time\>
required
Example:
`"2026-01-01T00:00:00.000000Z"`
api_version
string
required
data
DiscountFixedOnceForeverDuration · object
required
Schema for a fixed amount discount that is applied once or forever.
> **Show child attributes**

#### Response
200
application/json

Successful Response
