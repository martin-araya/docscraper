---
title: customer.deleted - Polar
source_url: https://polar.sh/docs/api-reference/2026-04/customer_deleted
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:04.352254Z'
content_hash: 76bbc694ed69868966639d7bd6aa3b3ed4f7ee5b86b02ff59315ff0ed0c457c4
breadcrumbs: []
parent: null
order: 312
license: null
---

Customer Events

# customer.deleted <a id="page-title"></a>

Sent when a customer is deleted.
**Discord & Slack support:** Basic
WEBHOOK
customer.deleted
Example
```json
{
  "type": "customer.deleted",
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

Sent when a customer is deleted.
Discord & Slack support: Basic
type
string
required
Allowed value: 
`"customer.deleted"`
Example:
`"customer.deleted"`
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
