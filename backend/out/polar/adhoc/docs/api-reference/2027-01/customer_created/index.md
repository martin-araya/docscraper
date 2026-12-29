---
title: customer.created - Polar
source_url: https://polar.sh/docs/api-reference/2027-01/customer_created
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:35:55.572783Z'
content_hash: 68acb43da2b483452cceee62a4d6316d885f1a8be8d4b25b2309b57dbf0c0a27
breadcrumbs: []
parent: null
order: 764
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
event_id
string\<uuid\>

The ID of the event. Use it to discard duplicate deliveries.
#### Response
200
application/json

Successful Response
