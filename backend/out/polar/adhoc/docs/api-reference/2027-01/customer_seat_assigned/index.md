---
title: customer_seat.assigned - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/customer_seat_assigned
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:44.199036Z'
content_hash: 93a89f938a3340aaad8d9dbdfebde750cad436f3b9250d2e986ded1ef54cef77
breadcrumbs: []
parent: null
order: 785
license: null
---

Customer Seats

# customer\_seat.assigned <a id="page-title"></a>

Sent when a new customer seat is assigned.
This event is triggered when a seat is assigned to a customer by the organization.
The customer will receive an invitation email to claim the seat.
WEBHOOK
customer_seat.assigned
Example
```json
{
  "type": "customer_seat.assigned",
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

Sent when a new customer seat is assigned.
This event is triggered when a seat is assigned to a customer by the organization.
The customer will receive an invitation email to claim the seat.
type
string
required
Allowed value: 
`"customer_seat.assigned"`
Example:
`"customer_seat.assigned"`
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
