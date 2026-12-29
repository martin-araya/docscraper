---
title: refund.created - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/refund_created
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:05.572942Z'
content_hash: 4e90a4b8041c257f91dcda85f39897a8b08923bae70ab5c15a02ce78548e45ec
breadcrumbs: []
parent: null
order: 788
license: null
---

Refunds

# refund.created <a id="page-title"></a>

Sent when a refund is created regardless of status.
**Discord & Slack support:** Full
WEBHOOK
refund.created
Example
```json
{
  "type": "refund.created",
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

Sent when a refund is created regardless of status.
Discord & Slack support: Full
type
string
required
Allowed value: 
`"refund.created"`
Example:
`"refund.created"`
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
