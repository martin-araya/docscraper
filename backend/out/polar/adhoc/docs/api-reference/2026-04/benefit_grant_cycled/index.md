---
title: benefit_grant.cycled - Polar
source_url: https://polar.sh/docs/api-reference/2026-04/benefit_grant_cycled
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:25.246912Z'
content_hash: fd368a3e22e4ddfd932814ce53927914e5aae4937482ef0532107b4abe9cec40
breadcrumbs: []
parent: null
order: 339
license: null
---

Benefit Grants

# benefit\_grant.cycled <a id="page-title"></a>

Sent when a benefit grant is cycled,
meaning the related subscription has been renewed for another period.
**Discord & Slack support:** Basic
WEBHOOK
benefit_grant.cycled
Example
```json
{
  "type": "benefit_grant.cycled",
  "timestamp": "2026-01-01T00:00:00.000000Z",
  "api_version": "<string>",
  "data": {
    "created_at": "2026-01-01T00:00:00.000000Z",
    "modified_at": "2026-01-01T00:00:00.000000Z",
    "id": "<string>",
    "is_granted": true,
    "is_revoked": true,
    "subscription_id": "<string>",
    "order_id": "<string>",
    "customer_id": "<string>",
    "benefit_id": "<string>",
    "customer": {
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
    "benefit": {
      "id": "<string>",
      "created_at": "2026-01-01T00:00:00.000000Z",
      "modified_at": "2026-01-01T00:00:00.000000Z",
      "type": "discord",
      "description": "<string>",
      "selectable": true,
      "deletable": true,
      "is_deleted": true,
      "organization_id": "<string>",
      "metadata": {},
      "properties": {
        "guild_id": "<string>",
        "role_id": "<string>",
        "kick_member": true
      }
    },
    "properties": {
      "account_id": "<string>",
      "guild_id": "<string>",
      "role_id": "<string>",
      "granted_account_id": "<string>"
    },
    "granted_at": "2026-01-01T00:00:00.000000Z",
    "revoked_at": "2026-01-01T00:00:00.000000Z",
    "member_id": "<string>",
    "error": {
      "message": "<string>",
      "type": "<string>",
      "timestamp": "<string>"
    },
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
    "previous_properties": {
      "account_id": "<string>",
      "guild_id": "<string>",
      "role_id": "<string>",
      "granted_account_id": "<string>"
    }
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

Sent when a benefit grant is cycled,
meaning the related subscription has been renewed for another period.
Discord & Slack support: Basic
type
string
required
Allowed value: 
`"benefit_grant.cycled"`
Example:
`"benefit_grant.cycled"`
timestamp
string\<date-time\>
required
Example:
`"2026-01-01T00:00:00.000000Z"`
api_version
string
required
data
BenefitGrantDiscordWebhook · object
required
> **Show child attributes**

#### Response
200
application/json

Successful Response
