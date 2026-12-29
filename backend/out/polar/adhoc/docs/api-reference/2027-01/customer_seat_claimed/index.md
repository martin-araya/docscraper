---
title: customer_seat.claimed - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/customer_seat_claimed
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:01.992619Z'
content_hash: 0a5b06ed230202fdd841cf5f229abe2aeec3ecaad8659c784164f2a6ffb79457
breadcrumbs: []
parent: null
order: 786
license: null
---

Customer Seats

# customer\_seat.claimed <a id="page-title"></a>

Sent when a customer seat is claimed.
This event is triggered when a customer accepts the seat invitation and claims their access.
WEBHOOK
customer_seat.claimed
Example
```json
{
  "type": "customer_seat.claimed",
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

Sent when a customer seat is claimed.
This event is triggered when a customer accepts the seat invitation and claims their access.
type
string
required
Allowed value: 
`"customer_seat.claimed"`
Example:
`"customer_seat.claimed"`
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
event_id
string\<uuid\>

The ID of the event. Use it to discard duplicate deliveries.
#### Response
200
application/json

Successful Response
