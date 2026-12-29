---
title: discount.created - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/discount_created
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:15.154895Z'
content_hash: c38fa5a7e1ff62ef19f807b56776e550d5738d92ae4e15fe3f091a895605932e
breadcrumbs: []
parent: null
order: 800
license: null
---

Discounts

# discount.created <a id="page-title"></a>

Sent when a new discount is created.
**Discord & Slack support:** Basic
WEBHOOK
discount.created
Example
```json
{
  "type": "discount.created",
  "timestamp": "2026-01-01T00:00:00.000000Z",
  "api_version": "<string>",
  "data": {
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

Sent when a new discount is created.
Discord & Slack support: Basic
type
string
required
Allowed value: 
`"discount.created"`
Example:
`"discount.created"`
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
event_id
string\<uuid\>

The ID of the event. Use it to discard duplicate deliveries.
#### Response
200
application/json

Successful Response
