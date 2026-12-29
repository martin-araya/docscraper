---
title: organization.updated - Polar
source_url: https://polar.sh/docs/api-reference/2026-04/organization_updated
tech: polar
version: adhoc
scraped_at: '2026-12-14T14:36:16.469556Z'
content_hash: 9ae914e3436ef229e22b0d620f51ca50282aa06a8f68b00f3458d9a686649738
breadcrumbs: []
parent: null
order: 349
license: null
---

Organization

# organization.updated <a id="page-title"></a>

Sent when a organization is updated.
**Discord & Slack support:** Basic
WEBHOOK
organization.updated
Example
```json
{
  "type": "organization.updated",
  "timestamp": "2026-01-01T00:00:00.000000Z",
  "api_version": "<string>",
  "data": {
    "created_at": "2026-01-01T00:00:00.000000Z",
    "modified_at": "2026-01-01T00:00:00.000000Z",
    "id": "<string>",
    "name": "<string>",
    "slug": "<string>",
    "avatar_url": "<string>",
    "allow_customer_updates": true,
    "email": "<string>",
    "website": "<string>",
    "socials": [
      {
        "url": "<string>"
      }
    ],
    "details_submitted_at": "2026-01-01T00:00:00.000000Z",
    "onboarding_resubmission_requested_at": "2026-01-01T00:00:00.000000Z",
    "sso_enforced": true,
    "default_presentment_currency": "<string>",
    "feature_settings": {
      "issue_funding_enabled": false,
      "wallets_enabled": false,
      "member_model_enabled": false,
      "checkout_localization_enabled": false,
      "overview_metrics": [
        "<string>"
      ],
      "reset_proration_behavior_enabled": false,
      "off_session_charges_enabled": false,
      "meter_cycling_enabled": false,
      "slack_benefit_enabled": false,
      "preview_access_enabled": false,
      "disputes_enabled": false,
      "sso_enabled": false,
      "dispute_auto_accept_enabled": false,
      "compass_enabled": false,
      "merchant_migration_enabled": false
    },
    "subscription_settings": {
      "allow_multiple_subscriptions": true,
      "benefit_revocation_grace_period": 123,
      "prevent_trial_abuse": true,
      "allow_customer_updates": true
    },
    "customer_email_settings": {
      "order_confirmation": true,
      "payment_method_expiration_reminder": true,
      "subscription_cancellation": true,
      "subscription_confirmation": true,
      "subscription_cycled": true,
      "subscription_cycled_after_trial": true,
      "subscription_past_due": true,
      "subscription_paused": true,
      "subscription_resumed": true,
      "subscription_renewal_reminder": true,
      "subscription_revoked": true,
      "subscription_trial_conversion_reminder": true,
      "subscription_uncanceled": true,
      "subscription_updated": true
    },
    "customer_portal_settings": {
      "usage": {
        "show": true
      },
      "subscription": {
        "update_seats": true,
        "update_plan": true,
        "update_units": true,
        "pause": true
      },
      "customer": {
        "allow_email_change": true
      }
    },
    "dispute_settings": {
      "auto_accept_below_amount": 123
    },
    "embed_hosts": [
      "<string>"
    ],
    "account_id": "<string>",
    "payout_account_id": "<string>",
    "capabilities": {
      "checkout_payments": true,
      "subscription_renewals": true,
      "payouts": true,
      "refunds": true,
      "api_access": true,
      "dashboard_access": true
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

Sent when a organization is updated.
Discord & Slack support: Basic
type
string
required
Allowed value: 
`"organization.updated"`
Example:
`"organization.updated"`
timestamp
string\<date-time\>
required
Example:
`"2026-01-01T00:00:00.000000Z"`
api_version
string
required
data
Organization · object
required
> **Show child attributes**

#### Response
200
application/json

Successful Response
