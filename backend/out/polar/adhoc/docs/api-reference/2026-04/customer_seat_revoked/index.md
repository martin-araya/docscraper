---
title: customer_seat.revoked - Polar
source_url: https://polar.sh/docs/api-reference/2026-04/customer_seat_revoked
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:18.367983Z'
content_hash: efa648ec574089f98eb49cf789f11cc2f58e585d8cc6fb37fa9a1685d346983a
breadcrumbs: []
parent: null
order: 333
license: null
---

Customer Seats

# customer\_seat.revoked <a id="page-title"></a>

Sent when a customer seat is revoked.
This event is triggered when access to a seat is revoked, either manually by the organization or automatically when a subscription is canceled.
WEBHOOK
customer_seat.revoked
Example
```json
{
  "type": "customer_seat.revoked",
  "timestamp": "2026-01-01T00:00:00.000000Z",
  "api_version": "<string>",
  "data": {
    "created_at": "2026-01-01T00:00:00.000000Z",
    "modified_at": "2026-01-01T00:00:00.000000Z",
    "id": "3c90c3cc-0d44-4b50-8888-8dd25736052a",
    "subscription_id": "3c90c3cc-0d44-4b50-8888-8dd25736052a",
    "order_id": "3c90c3cc-0d44-4b50-8888-8dd25736052a",
    "customer_id": "3c90c3cc-0d44-4b50-8888-8dd25736052a",
    "member_id": "3c90c3cc-0d44-4b50-8888-8dd25736052a",
    "member": {
      "id": "<string>",
      "created_at": "2026-01-01T00:00:00.000000Z",
      "modified_at": "2026-01-01T00:00:00.000000Z",
      "customer_id": "<string>",
      "email": "member@example.com",
      "name": "Jane Doe",
      "external_id": "usr_1337",
      "role": "owner"
    },
    "email": "<string>",
    "customer_email": "<string>",
    "invitation_token_expires_at": "2026-01-01T00:00:00.000000Z",
    "claimed_at": "2026-01-01T00:00:00.000000Z",
    "revoked_at": "2026-01-01T00:00:00.000000Z",
    "seat_metadata": {}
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

Sent when a customer seat is revoked.
This event is triggered when access to a seat is revoked, either manually by the organization or automatically when a subscription is canceled.
type
string
required
Allowed value: 
`"customer_seat.revoked"`
Example:
`"customer_seat.revoked"`
timestamp
string\<date-time\>
required
Example:
`"2026-01-01T00:00:00.000000Z"`
api_version
string
required
data
CustomerSeat · object
required
> **Show child attributes**

#### Response
200
application/json

Successful Response
