---
title: refund.updated - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/refund_updated
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:08.629703Z'
content_hash: 08e8d583d82ab04a6a01f430df74f1113ef08439b14892c1952f31398e889f27
breadcrumbs: []
parent: null
order: 789
license: null
---

Refunds

# refund.updated <a id="page-title"></a>

Sent when a refund is updated.
**Discord & Slack support:** Full
WEBHOOK
refund.updated
Example
```json
{
  "type": "refund.updated",
  "timestamp": "2026-01-01T00:00:00.000000Z",
  "api_version": "<string>",
  "data": {
    "created_at": "2026-01-01T00:00:00.000000Z",
    "modified_at": "2026-01-01T00:00:00.000000Z",
    "id": "<string>",
    "metadata": {},
    "amount": 123,
    "tax_amount": 123,
    "currency": "<string>",
    "organization_id": "<string>",
    "order_id": "<string>",
    "subscription_id": "<string>",
    "customer_id": "<string>",
    "revoke_benefits": true,
    "dispute": {
      "created_at": "2026-01-01T00:00:00.000000Z",
      "modified_at": "2026-01-01T00:00:00.000000Z",
      "id": "<string>",
      "status": "needs_response",
      "resolved": false,
      "closed": false,
      "amount": 1000,
      "tax_amount": 200,
      "currency": "usd",
      "reason": "fraudulent",
      "evidence_due_by": "2026-01-01T00:00:00.000000Z",
      "past_due": false,
      "order_id": "57107b74-8400-4d80-a2fc-54c2b4239cb3",
      "payment_id": "42b94870-36b9-4573-96b6-b90b1c99a353"
    }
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

Sent when a refund is updated.
Discord & Slack support: Full
type
string
required
Allowed value: 
`"refund.updated"`
Example:
`"refund.updated"`
timestamp
string\<date-time\>
required
Example:
`"2026-01-01T00:00:00.000000Z"`
api_version
string
required
data
Refund · object
required
> **Show child attributes**
event_id
string\<uuid\>

The ID of the event. Use it to discard duplicate deliveries.
#### Response
200
application/json

Successful Response
