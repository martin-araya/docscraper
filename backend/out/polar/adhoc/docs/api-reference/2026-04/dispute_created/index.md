---
title: dispute.created - Polar
source_url: https://polar.sh/docs/api-reference/2026-04/dispute_created
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:48.325789Z'
content_hash: 573f6e4031ab97f42c094c955c9cb0f467f8914b6d8bab40714e46589be260b0
breadcrumbs: []
parent: null
order: 336
license: null
---

Disputes

# dispute.created <a id="page-title"></a>

Sent when a dispute is opened on a payment.
**Discord & Slack support:** Basic
WEBHOOK
dispute.created
Example
```json
{
  "type": "dispute.created",
  "timestamp": "2026-01-01T00:00:00.000000Z",
  "api_version": "<string>",
  "data": {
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
    "payment_id": "42b94870-36b9-4573-96b6-b90b1c99a353",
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
    "case_id": "<string>"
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

Sent when a dispute is opened on a payment.
Discord & Slack support: Basic
type
string
required
Allowed value: 
`"dispute.created"`
Example:
`"dispute.created"`
timestamp
string\<date-time\>
required
Example:
`"2026-01-01T00:00:00.000000Z"`
api_version
string
required
data
Dispute · object
required
Schema representing a dispute.
A dispute is a challenge raised by a customer or their bank regarding a payment.
> **Show child attributes**

#### Response
200
application/json

Successful Response
