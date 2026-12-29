---
title: customer.created - Polar
source_url: https://polar.sh/docs/api-reference/2026-04/customer_created
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:35:48.329742Z'
content_hash: b47d5d0caeccc80750eaada5fe87ca83576397c75a3e3099d0d713b71c5d0758
breadcrumbs: []
parent: null
order: 310
license: null
---

Customer Events

# customer.created <a id="page-title"></a>

Sent when a new customer is created.
A customer can be created:
- After a successful checkout.
- Programmatically via the API.

**Discord & Slack support:** Basic
WEBHOOK
customer.created
Example
```json
{
  "type": "customer.created",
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

Sent when a new customer is created.
A customer can be created:
- After a successful checkout.
- Programmatically via the API.

Discord & Slack support: Basic
type
string
required
Allowed value: 
`"customer.created"`
Example:
`"customer.created"`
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
