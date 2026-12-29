---
title: customer.updated - Polar
source_url: https://polar.sh/docs/api-reference/2026-04/customer_updated
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:37:00.875505Z'
content_hash: 8659a5637405dd4ff2253edde5463a8cfa37a9a273ece748186386bc5aa982fd
breadcrumbs: []
parent: null
order: 311
license: null
---

Customer Events

# customer.updated <a id="page-title"></a>

Sent when a customer is updated.
This event is fired when the customer details are updated.
If you want to be notified when a customer subscription or benefit state changes, you should listen to the `customer_state_changed` event.
**Discord & Slack support:** Basic
WEBHOOK
customer.updated
Example
```json
{
  "type": "customer.updated",
  "timestamp": "2026-01-01T00:00:00.000000Z",
  "api_version": "<string>",
  "data": {
    "id": "992fae2a-2a17-4b7a-8d9e-e287cf90131b",
    "created_at": "2026-01-01T00:00:00.000000Z",
    "modified_at": "2026-01-01T00:00:00.000000Z",
    "metadata": {},
    "email": "customer@example.com",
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
    "locale": "<string>",
    "default_payment_method_id": "<string>"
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

Sent when a customer is updated.
This event is fired when the customer details are updated.
If you want to be notified when a customer subscription or benefit state changes, you should listen to the `customer_state_changed` event.
Discord & Slack support: Basic
type
string
required
Allowed value: 
`"customer.updated"`
Example:
`"customer.updated"`
timestamp
string\<date-time\>
required
Example:
`"2026-01-01T00:00:00.000000Z"`
api_version
string
required
data
CustomerIndividual · object
required
A customer in an organization.
> **Show child attributes**

#### Response
200
application/json

Successful Response
